<!-- ABOUTME: How to build, test and document vaultuner, and how to send a change. -->
<!-- ABOUTME: Adds the vaultuner specifics to the All Tuner Labs default contributing guide. -->

# Contributing

Thanks for taking the time to help. This guide covers vaultuner. It adds to the
[All Tuner Labs default](https://github.com/alltuner/.github/blob/main/CONTRIBUTING.md).

For a small fix (a typo, a clear bug, a docs correction), open a PR directly. For anything bigger, open an issue first so we can agree on the approach.

## Set up

From a clone of the repo, install the dependencies and run the CLI:

```sh
git clone https://github.com/alltuner/vaultuner.git
cd vaultuner
uv sync
uv run vaultuner --help
```

## Credentials for development

The maintainers' development credentials (`BWS_ACCESS_TOKEN`, `BWS_ORGANIZATION_ID`) are age-encrypted in `fnox.toml`. With [fnox](https://fnox.jdx.dev)'s shell hook active they load on `cd`. Otherwise wrap the command:

```sh
fnox exec -- uv run vaultuner list
```

Credentials in the Keychain take precedence over these environment variables.

## Test

The tests do not call Bitwarden. Run the whole suite with:

```sh
uv run pytest
```

## Lint

The pre-commit hooks run `ruff`, among other checks. To run them yourself:

```sh
uv run prek run --all-files
```

## Documentation

The site at [vaultuner.alltuner.com](https://vaultuner.alltuner.com/) is built from `docs/` with the All Tuner docs kit. `just site` builds it into `site/`. `just serve` serves it with live reload. Both need [Bun](https://bun.sh).

Document every new command and option in `docs/reference/cli.md` in the same PR.

Commit messages and PR titles follow [Conventional Commits](https://www.conventionalcommits.org/). release-please writes the changelog from them.
