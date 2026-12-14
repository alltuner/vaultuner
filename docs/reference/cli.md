---
title: Command line
description: Every vaultuner command and option, with the path format and the exit behavior.
sidebar:
  order: 1
---

The `vaultuner` command has the subcommands below. `vaultuner --help` lists them, and `vaultuner <command> --help` lists the options of one. `vaultuner --version` (or `-V`) prints the version.

Every command except `generate` and `config` needs [credentials](/docs/reference/configuration/). A path is `PROJECT/[ENV/]NAME` or `@ORG/REPO/[ENV/]NAME`. See [Name your secrets](/docs/guides/name-your-secrets/).

## `list`

Prints a table of secrets with the columns Project, Env and Name. A secret with no environment shows `-` in Env.

```sh
vaultuner list -p myapp -e prod
```

| Option | Description |
|---|---|
| `-p`, `--project` | Show only this project. |
| `-e`, `--env` | Show only this environment. |
| `-d`, `--deleted` | Include deleted secrets, and add a Status column. |

## `get`

Prints a secret: its path, its value and, when it has them, its description and note.

```sh
vaultuner get myapp/prod/db-password --value
```

| Option | Description |
|---|---|
| `-v`, `--value` | Print only the value. |

If the secret does not exist, `get` prints `Secret not found` to stderr and exits with code 1.

## `set`

Creates a secret, or updates it when the path exists.

```sh
vaultuner set myapp/api-key "sk-abc123" -d "Stripe test key"
```

| Option | Description |
|---|---|
| `-d`, `--description` | The description. See [Describe a secret](/docs/guides/describe-a-secret/). |
| `-n`, `--note` | The note. It replaces the old note. |
| `-g`, `--generate` | Use a random value, as `generate` makes with its defaults. `set` prints it after it saves the secret. |

- To create a secret, give a value or `--generate`.
- To update only the description or the note, leave out the value. The value stays.
- A value together with `--generate` is an error.
- A new secret goes into a Bitwarden project named `vaultuner`. vaultuner creates the project when it is missing.

## `delete`

Renames a secret with a `_deleted_/` prefix, or removes it. See [Delete and restore secrets](/docs/guides/delete-and-restore/).

```sh
vaultuner delete myapp/api-key -f
```

| Option | Description |
|---|---|
| `-f`, `--force` | Do not ask for confirmation. |
| `--permanent` | Remove the secret from Bitwarden, also when you already deleted it. You cannot restore it. |

## `restore`

Renames a deleted secret back to its original path.

```sh
vaultuner restore myapp/api-key
```

If no deleted secret has that path, `restore` prints `Deleted secret not found` and exits with code 1.

## `projects`

Prints the projects found in your secret paths, sorted by name. It skips deleted secrets and names that are not valid paths.

```sh
vaultuner projects
```

## `generate`

Prints a random value to stdout. It uses Python's `secrets` module.

```sh
vaultuner generate -l 32 --no-special
```

| Option | Description |
|---|---|
| `-l`, `--length` | The length. Default: `24`. |
| `--no-lowercase` | Leave out lower-case letters. |
| `--no-uppercase` | Leave out upper-case letters. |
| `--no-numbers` | Leave out digits. |
| `--no-special` | Leave out the characters `!@#$%^&*`. |
| `--allow-ambiguous` | Keep `I`, `O`, `l`, `0` and `1`. By default they are left out. |

If you turn off every set of characters, or give a length under 1, `generate` prints an error and exits with code 1.

## `export`

Appends the secrets of one project to a `.env` file. See [Sync an .env file](/docs/guides/sync-an-env-file/).

```sh
vaultuner export -p myapp -e prod -o .env.prod
```

| Option | Description |
|---|---|
| `-p`, `--project` | The project. Default: the name of the current directory. |
| `-e`, `--env` | The environment, matched exactly. Without it, only project-level secrets. |
| `-o`, `--output` | The file to write. Default: `.env`. |

## `import`

Creates a secret for each variable of a `.env` file, and skips the ones that exist.

```sh
vaultuner import -p myapp -e dev -i .env -y
```

| Option | Description |
|---|---|
| `-p`, `--project` | The project. Default: the name of the current directory. |
| `-e`, `--env` | The environment of the new secrets. Without it, they are project-level. |
| `-i`, `--input` | The file to read. Default: `.env`. |
| `-y`, `--yes` | Do not ask before each secret. |

If the input file does not exist, `import` prints `File not found` and exits with code 1.

## `config`

Manages the credentials in the macOS Keychain. The keys are `access-token` and `organization-id`.

| Command | Description |
|---|---|
| `config set KEY VALUE` | Store a value in the Keychain. |
| `config show` | Show whether each key is set. It never prints the value. |
| `config delete KEY` | Remove a value from the Keychain. |

```sh
vaultuner config set access-token <your-access-token>
```

Off macOS, `config set` and `config delete` exit with a message that points to the environment variables.
