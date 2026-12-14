# ABOUTME: Typer CLI for Bitwarden Secrets Manager.
# ABOUTME: Commands for listing, getting, setting, and deleting secrets.

import builtins
from importlib.metadata import version
from pathlib import Path
from typing import Annotated, Literal

import typer
from rich.console import Console
from rich.table import Table

from vaultuner.client import find_secret_by_key, get_client, get_or_create_project
from vaultuner.config import (
    DEFAULT_PROJECT_NAME,
    delete_keyring_value,
    get_keyring_value,
    get_settings,
    is_keyring_accessible,
    set_keyring_value,
)
from vaultuner.generate import generate_secret
from vaultuner.models import (
    SecretMetadata,
    SecretPath,
    is_deleted,
    mark_deleted,
    parse_note,
    render_note,
    unmark_deleted,
)

__version__ = version("vaultuner")


def version_callback(value: bool) -> None:
    if value:
        print(f"vaultuner {__version__}")
        raise typer.Exit()


app = typer.Typer(
    help=f"Bitwarden Secrets Manager CLI with PROJECT/[ENV/]SECRET and @ORG/REPO/[ENV/]SECRET naming. (v{__version__})",
    no_args_is_help=True,
)
config_app = typer.Typer(help="Manage vaultuner credentials stored in system keychain.")
app.add_typer(config_app, name="config")


@app.callback()
def main(
    version: Annotated[
        bool, typer.Option("--version", "-V", callback=version_callback, is_eager=True)
    ] = False,
) -> None:
    """Bitwarden Secrets Manager CLI."""


console = Console()
err_console = Console(stderr=True)

ConfigKey = Literal["access-token", "organization-id"]
KEYRING_MAP = {
    "access-token": "bws_access_token",
    "organization-id": "bws_organization_id",
}


@config_app.command("set")
def config_set(
    key: ConfigKey = typer.Argument(..., help="Config key to set"),
    value: str = typer.Argument(..., help="Value to store"),
):
    """Store a credential in the system keychain."""
    keyring_key = KEYRING_MAP[key]
    set_keyring_value(keyring_key, value)
    console.print(f"[green]Stored:[/green] {key}")


@config_app.command("show")
def config_show():
    """Show current configuration status."""
    table = Table(show_header=True, header_style="bold")
    table.add_column("Setting", style="cyan")
    table.add_column("Status")

    keyring_available = is_keyring_accessible()

    if not keyring_available:
        console.print(
            "[yellow]Warning:[/yellow] Keychain is not accessible. "
            "Run this command from a regular (non-remote) shell to manage keychain credentials.\n"
            "You can still use environment variables BWS_ACCESS_TOKEN and BWS_ORGANIZATION_ID.\n"
        )

    access_token = get_keyring_value(KEYRING_MAP["access-token"])
    org_id = get_keyring_value(KEYRING_MAP["organization-id"])

    table.add_row(
        "access-token",
        "[green]configured[/green]" if access_token else "[red]not set[/red]",
    )
    table.add_row(
        "organization-id",
        "[green]configured[/green]" if org_id else "[red]not set[/red]",
    )
    console.print(table)


@config_app.command("delete")
def config_delete(
    key: ConfigKey = typer.Argument(..., help="Config key to delete"),
):
    """Remove a credential from the system keychain."""
    keyring_key = KEYRING_MAP[key]
    delete_keyring_value(keyring_key)
    console.print(f"[red]Deleted:[/red] {key}")


@app.command("list")
def list_secrets(
    project: str | None = typer.Option(
        None, "--project", "-p", help="Filter by project"
    ),
    env: str | None = typer.Option(None, "--env", "-e", help="Filter by environment"),
    deleted: bool = typer.Option(False, "--deleted", "-d", help="Show deleted secrets"),
):
    """List secrets. Optionally filter by project and/or environment."""
    settings = get_settings()
    client = get_client()
    response = client.secrets().list(settings.organization_id)
    if not response.data or not response.data.data:
        console.print("[dim]No secrets found.[/dim]")
        return

    table = Table(show_header=True, header_style="bold")
    table.add_column("Project", style="cyan")
    table.add_column("Env", style="yellow")
    table.add_column("Name", style="green")
    if deleted:
        table.add_column("Status", style="red")

    count = 0
    for secret in response.data.data:
        key = secret.key
        secret_deleted = is_deleted(key)

        if secret_deleted and not deleted:
            continue

        display_key = unmark_deleted(key) if secret_deleted else key

        try:
            path = SecretPath.parse(display_key)
        except ValueError:
            continue

        if project and path.project != project:
            continue
        if env and path.env != env:
            continue

        if deleted:
            status = "[red]deleted[/red]" if secret_deleted else "[green]active[/green]"
            table.add_row(path.project, path.env or "-", path.name, status)
        else:
            table.add_row(path.project, path.env or "-", path.name)
        count += 1

    if count == 0:
        console.print("[dim]No secrets found.[/dim]")
    else:
        console.print(table)


@app.command()
def get(
    path: str = typer.Argument(
        ..., help="Secret path: PROJECT/[ENV/]NAME or @ORG/REPO/[ENV/]NAME"
    ),
    value_only: bool = typer.Option(
        False, "--value", "-v", help="Print only the value"
    ),
):
    """Get a secret by path."""
    client = get_client()
    secret_info = find_secret_by_key(client, path)
    if not secret_info:
        err_console.print(f"[red]Secret not found:[/red] {path}")
        raise typer.Exit(1)

    response = client.secrets().get(secret_info["id"])
    if not response.data:
        err_console.print(f"[red]Failed to retrieve secret:[/red] {path}")
        raise typer.Exit(1)

    if value_only:
        console.print(response.data.value)
    else:
        table = Table(show_header=False, box=None)
        table.add_column("Label", style="dim")
        table.add_column("Value")
        table.add_row("Path", f"[cyan]{response.data.key}[/cyan]")
        table.add_row("Value", f"[green]{response.data.value}[/green]")
        metadata, body = parse_note(response.data.note)
        if metadata.description:
            table.add_row("Description", f"[dim]{metadata.description}[/dim]")
        if body:
            table.add_row("Note", f"[dim]{body}[/dim]")
        console.print(table)


@app.command()
def set(
    path: str = typer.Argument(
        ..., help="Secret path: PROJECT/[ENV/]NAME or @ORG/REPO/[ENV/]NAME"
    ),
    value: str | None = typer.Argument(None, help="Secret value"),
    note: str | None = typer.Option(None, "--note", "-n", help="Optional note"),
    description: str | None = typer.Option(
        None, "--description", "-d", help="Secret description (stored as metadata)"
    ),
    gen: bool = typer.Option(False, "--generate", "-g", help="Generate a random value"),
):
    """Create or update a secret."""
    if gen and value is not None:
        err_console.print(
            "[red]Error:[/red] Cannot use --generate with an explicit value"
        )
        raise typer.Exit(1)

    metadata_only = value is None and not gen
    if metadata_only and description is None and note is None:
        err_console.print("[red]Error:[/red] Provide a value or use --generate")
        raise typer.Exit(1)

    if gen:
        value = generate_secret()

    settings = get_settings()
    client = get_client()

    existing = find_secret_by_key(client, path)
    if existing:
        # Fetch existing secret to preserve value/note when doing metadata-only updates
        existing_response = client.secrets().get(existing["id"])
        if not existing_response.data:
            err_console.print("[red]Failed to retrieve existing secret.[/red]")
            raise typer.Exit(1)

        if metadata_only:
            value = existing_response.data.value

        # Merge metadata into existing note
        existing_metadata, existing_body = parse_note(existing_response.data.note)
        if description is not None:
            existing_metadata.description = description
        if note is not None:
            existing_body = note
        final_note = render_note(existing_metadata, existing_body)

        response = client.secrets().update(
            organization_id=settings.organization_id,
            id=existing["id"],
            key=path,
            value=value,
            note=final_note,
            project_ids=None,
        )
        if not response.data:
            err_console.print("[red]Failed to update secret.[/red]")
            raise typer.Exit(1)
        console.print(f"[yellow]Updated:[/yellow] {path}")
    else:
        if metadata_only:
            err_console.print(
                "[red]Error:[/red] Secret not found. Provide a value to create it."
            )
            raise typer.Exit(1)

        # Build note from scratch for new secrets
        metadata = SecretMetadata(description=description)
        final_note = render_note(metadata, note or "")

        project_id = get_or_create_project(client, DEFAULT_PROJECT_NAME)
        response = client.secrets().create(
            organization_id=settings.organization_id,
            key=path,
            value=value,
            note=final_note,
            project_ids=[project_id],
        )
        if not response.data:
            err_console.print("[red]Failed to create secret.[/red]")
            raise typer.Exit(1)
        console.print(f"[green]Created:[/green] {path}")

    if gen:
        console.print(f"[cyan]Generated value:[/cyan] {value}")


@app.command()
def delete(
    path: str = typer.Argument(
        ..., help="Secret path: PROJECT/[ENV/]NAME or @ORG/REPO/[ENV/]NAME"
    ),
    force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation"),
    permanent: bool = typer.Option(False, "--permanent", help="Permanently delete"),
):
    """Delete a secret (soft-delete by default)."""
    settings = get_settings()
    client = get_client()
    secret_info = find_secret_by_key(client, path)
    if not secret_info and permanent:
        secret_info = find_secret_by_key(client, mark_deleted(path))
    if not secret_info:
        err_console.print(f"[red]Secret not found:[/red] {path}")
        raise typer.Exit(1)

    if not force:
        action = "permanently delete" if permanent else "delete"
        confirm = typer.confirm(f"{action.capitalize()} secret '{path}'?")
        if not confirm:
            raise typer.Abort()

    if permanent:
        client.secrets().delete([secret_info["id"]])
        console.print(f"[red]Permanently deleted:[/red] {path}")
    else:
        response = client.secrets().get(secret_info["id"])
        if not response.data:
            err_console.print("[red]Failed to get secret for deletion.[/red]")
            raise typer.Exit(1)

        deleted_key = mark_deleted(path)
        project_ids = (
            [str(response.data.project_id)] if response.data.project_id else None
        )
        client.secrets().update(
            organization_id=settings.organization_id,
            id=secret_info["id"],
            key=deleted_key,
            value=response.data.value,
            note=response.data.note,
            project_ids=project_ids,
        )
        console.print(f"[red]Deleted:[/red] {path}")


@app.command()
def restore(
    path: str = typer.Argument(
        ..., help="Secret path: PROJECT/[ENV/]NAME or @ORG/REPO/[ENV/]NAME"
    ),
):
    """Restore a soft-deleted secret."""
    settings = get_settings()
    client = get_client()
    deleted_key = mark_deleted(path)
    secret_info = find_secret_by_key(client, deleted_key)
    if not secret_info:
        err_console.print(f"[red]Deleted secret not found:[/red] {path}")
        raise typer.Exit(1)

    response = client.secrets().get(secret_info["id"])
    if not response.data:
        err_console.print("[red]Failed to get secret for restoration.[/red]")
        raise typer.Exit(1)

    project_ids = [str(response.data.project_id)] if response.data.project_id else None
    client.secrets().update(
        organization_id=settings.organization_id,
        id=secret_info["id"],
        key=path,
        value=response.data.value,
        note=response.data.note,
        project_ids=project_ids,
    )
    console.print(f"[green]Restored:[/green] {path}")


@app.command()
def projects():
    """List all projects (derived from secret names)."""
    settings = get_settings()
    client = get_client()
    response = client.secrets().list(settings.organization_id)
    if not response.data or not response.data.data:
        console.print("[dim]No projects found.[/dim]")
        return

    project_names: builtins.set[str] = builtins.set()
    for secret in response.data.data:
        if is_deleted(secret.key):
            continue
        try:
            path = SecretPath.parse(secret.key)
        except ValueError:
            continue
        project_names.add(path.project)

    if not project_names:
        console.print("[dim]No projects found.[/dim]")
        return

    table = Table(show_header=True, header_style="bold")
    table.add_column("Project", style="cyan")

    for name in sorted(project_names):
        table.add_row(name)

    console.print(table)


@app.command()
def generate(
    length: int = typer.Option(24, "--length", "-l", help="Length of generated secret"),
    no_lowercase: bool = typer.Option(
        False, "--no-lowercase", help="Exclude lowercase"
    ),
    no_uppercase: bool = typer.Option(
        False, "--no-uppercase", help="Exclude uppercase"
    ),
    no_numbers: bool = typer.Option(False, "--no-numbers", help="Exclude numbers"),
    no_special: bool = typer.Option(
        False, "--no-special", help="Exclude special characters"
    ),
    allow_ambiguous: bool = typer.Option(
        False, "--allow-ambiguous", help="Allow ambiguous characters (I, O, l, 0, 1)"
    ),
):
    """Generate a random secret value."""
    try:
        value = generate_secret(
            length=length,
            avoid_ambiguous=not allow_ambiguous,
            lowercase=not no_lowercase,
            uppercase=not no_uppercase,
            numbers=not no_numbers,
            special=not no_special,
        )
    except ValueError as e:
        err_console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1) from None
    print(value)


@app.command()
def export(
    project: str | None = typer.Option(
        None,
        "--project",
        "-p",
        help="Project name (defaults to current directory name)",
    ),
    env: str | None = typer.Option(None, "--env", "-e", help="Filter by environment"),
    output: Path = typer.Option(
        Path(".env"), "--output", "-o", help="Output file path (default: .env)"
    ),
):
    """Export project secrets to a .env file."""
    from vaultuner.export import export_secrets

    project_name = project or Path.cwd().name
    added_count, skipped_count = export_secrets(project_name, output, env)

    if added_count == 0 and skipped_count == 0:
        console.print(f"[dim]No secrets found for project '{project_name}'.[/dim]")
    else:
        console.print(
            f"[green]Exported to {output}:[/green] {added_count} added, {skipped_count} already present"
        )


@app.command("import")
def import_env(
    project: str | None = typer.Option(
        None,
        "--project",
        "-p",
        help="Project name (defaults to current directory name)",
    ),
    env: str | None = typer.Option(None, "--env", "-e", help="Environment for secrets"),
    input_file: Path = typer.Option(
        Path(".env"), "--input", "-i", help="Input file path (default: .env)"
    ),
    yes: bool = typer.Option(False, "--yes", "-y", help="Import all without prompting"),
):
    """Import secrets from a .env file to the secret store."""
    from vaultuner.import_env import (
        build_secret_path,
        env_var_to_secret_name,
        parse_env_entries,
    )

    if not input_file.exists():
        err_console.print(f"[red]File not found:[/red] {input_file}")
        raise typer.Exit(1)

    project_name = project or Path.cwd().name
    entries = parse_env_entries(input_file)

    if not entries:
        console.print(f"[dim]No entries found in {input_file}.[/dim]")
        return

    settings = get_settings()
    client = get_client()

    # Phase 1: Collect secrets to import
    to_import: list[tuple[str, str]] = []
    skipped_count = 0

    for var_name, value in entries:
        secret_name = env_var_to_secret_name(var_name)
        secret_path = build_secret_path(project_name, env, secret_name)

        # Check if secret already exists
        existing = find_secret_by_key(client, secret_path)
        if existing:
            console.print(f"[dim]Already exists:[/dim] {secret_path}")
            skipped_count += 1
            continue

        if not yes:
            console.print(f"\n[cyan]{var_name}[/cyan] [dim]({len(value)} chars)[/dim]")
            console.print(f"  → [green]{secret_path}[/green]")
            if not typer.confirm("Store this secret?", default=True):
                skipped_count += 1
                continue

        to_import.append((secret_path, value))

    if not to_import:
        console.print("\n[dim]Nothing to import.[/dim]")
        return

    # Phase 2: Import all approved secrets
    console.print(f"\n[cyan]Importing {len(to_import)} secrets...[/cyan]")
    project_id = get_or_create_project(client, DEFAULT_PROJECT_NAME)
    created_count = 0

    for secret_path, value in to_import:
        response = client.secrets().create(
            organization_id=settings.organization_id,
            key=secret_path,
            value=value,
            note=None,
            project_ids=[project_id],
        )
        if response.data:
            created_count += 1
            console.print(f"[green]Created:[/green] {secret_path}")

    console.print(
        f"\n[green]Import complete:[/green] {created_count} created, {skipped_count} skipped"
    )
