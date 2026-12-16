<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://brand.alltuner.com/logos/vaultuner/carved/horizontal-on-dark-plate.svg">
    <img src="https://brand.alltuner.com/logos/vaultuner/carved/horizontal.svg" alt="vaultuner">
  </picture>
</p>

vaultuner is a command line tool for Bitwarden Secrets Manager. Bitwarden addresses every secret by UUID. vaultuner lets you address them by path, such as `myapp/prod/db-password`, organized by project and environment. You can read and write secrets, sync them with `.env` files, and delete them with an undo. It is for developers who keep their project secrets in Bitwarden Secrets Manager.

## Install

```sh
uv tool install vaultuner
```

## Example

```sh
vaultuner set myapp/prod/db-password "hunter2"
vaultuner get myapp/prod/db-password --value
```

## Learn more

- [vaultuner.alltuner.com](https://vaultuner.alltuner.com/): the project site.
- [Getting started](https://vaultuner.alltuner.com/docs/getting-started/): install it, store your credentials and create a secret.
- [Name your secrets](https://vaultuner.alltuner.com/docs/guides/name-your-secrets/): paths, environments and scoped names.
- [Sync an .env file](https://vaultuner.alltuner.com/docs/guides/sync-an-env-file/): export and import.
- [Command line](https://vaultuner.alltuner.com/docs/reference/cli/) and [Configuration](https://vaultuner.alltuner.com/docs/reference/configuration/): every option and variable.
- [Changelog](https://vaultuner.alltuner.com/docs/changelog/)
- [Contributing](https://github.com/alltuner/vaultuner/blob/main/CONTRIBUTING.md)
- [License](https://github.com/alltuner/vaultuner/blob/main/LICENSE): MIT.
- [Sponsor the project](https://alltuner.com/sponsor/)

vaultuner is an open source project by [All Tuner Labs](https://www.alltuner.com/).
