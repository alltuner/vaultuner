---
tagline: Readable secret paths for Bitwarden Secrets Manager.
lede: Bitwarden names every secret by UUID. vaultuner names them by path, such as `myapp/prod/db-password`, so you can read, write and sync them from a shell.
install:
  - label: uv
    command: uv tool install vaultuner
  - label: From source
    command: git clone https://github.com/alltuner/vaultuner.git && cd vaultuner && uv sync
install_note: Or run it once with `uvx vaultuner list`.
usage:
  lang: sh
  code: |
    vaultuner get myapp/prod/db-password
  caption: Print the secret at that path, with its description and note.
demo:
  - label: Read and write
    terminal: |
      $ vaultuner set myapp/prod/db-password "hunter2"
      Created: myapp/prod/db-password
      $ vaultuner get myapp/prod/db-password --value
      hunter2
    caption: Create a secret by its path, then print only its value.
  - label: Sync
    terminal: |
      $ vaultuner export -p myapp -e prod -o .env.prod
      Exported to .env.prod: 1 added, 0 already present
    caption: Write the production secrets of a project to a .env file.
facts:
  - MIT license
  - Python 3.11 to 3.14
  - Keychain on macOS
  - Bitwarden Secrets Manager
features:
  - title: Paths, not UUIDs
    body: "Name a secret `project/name` or `project/env/name`. Scoped names like `@org/repo/name` work too."
  - title: Project and environment
    body: "Filter `list` and `export` by `-p` project and `-e` environment, so dev and prod stay apart."
  - title: .env in and out
    body: "`export` writes a project's secrets to a `.env` file. `import` reads one back, and asks before each secret."
  - title: Delete with an undo
    body: "`delete` renames a secret instead of removing it. `restore` brings it back. `--permanent` removes it for good."
  - title: A description for each secret
    body: "`--description` stores a line of text with the secret, so the next person knows what it is for."
  - title: Credentials in the Keychain
    body: "`config set` keeps your access token in the macOS Keychain. Environment variables work too."
steps:
  - title: Install it
    body: Install vaultuner as a uv tool. It needs Python 3.11 or newer.
    code: |
      uv tool install vaultuner
    lang: sh
  - title: Store your credentials
    body: Give it a Secrets Manager access token and your organization ID. It keeps them in the macOS Keychain.
    code: |
      vaultuner config set access-token <token>
      vaultuner config set organization-id <org-id>
    lang: sh
  - title: Create and read a secret
    body: Set a secret by its path, then get it back.
    code: |
      vaultuner set myapp/api-key "sk-abc123"
      vaultuner get myapp/api-key --value
    lang: sh
faq:
  - q: Do I need the Bitwarden CLI?
    a: No. vaultuner uses the Bitwarden SDK. You need a Secrets Manager account, a machine account access token and your organization ID.
  - q: Where does it keep my secrets?
    a: In Bitwarden. Each secret's key is the full path, such as `myapp/prod/db-password`. New secrets go into a Bitwarden project named `vaultuner`, which vaultuner creates when it is missing.
  - q: Does it work off macOS?
    a: The `config` commands need the macOS Keychain. On another system, set `BWS_ACCESS_TOKEN` and `BWS_ORGANIZATION_ID` as environment variables instead.
  - q: What happens to secrets that are not in path form?
    a: "`list`, `projects` and `export` skip a name that is not a valid path. `get` finds a secret by its exact name, so it still reads them."
  - q: Does delete remove the secret?
    a: Not by default. It renames the secret with a `_deleted_/` prefix, and `restore` renames it back. Add `--permanent` to remove it from Bitwarden.
---
