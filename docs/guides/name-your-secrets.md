---
title: Name your secrets
description: How a secret path maps to a project, an environment and a name, and how scoped paths work.
sidebar:
  order: 1
---

## The path format

A secret path has two or three parts, separated by `/`.

| Path | Meaning |
|---|---|
| `PROJECT/NAME` | A secret that does not vary by environment. |
| `PROJECT/ENV/NAME` | A secret for one environment. |

```text
myapp/api-key
myapp/dev/db-password
myapp/prod/db-password
```

The path is the secret's key in Bitwarden. `list`, `projects` and `export` read only keys that follow one of these forms, and skip the rest.

## Scoped paths

A path that starts with `@` has an `@ORG/REPO` project in place of the project. Use it for a secret that belongs to a GitHub repository.

| Path | Meaning |
|---|---|
| `@ORG/REPO/NAME` | A project-level secret of the repository. |
| `@ORG/REPO/ENV/NAME` | A secret of the repository for one environment. |

```text
@alltuner/vaultuner/token
@alltuner/vaultuner/prod/token
```

The project of a scoped path is `@ORG/REPO`. Pass that whole string to `-p`.

```sh
vaultuner list -p @alltuner/vaultuner
```

## Choose names

vaultuner does not enforce a style. These conventions keep paths easy to type.

- Project: the name of your repository or service, in lowercase.
- Environment: a short word such as `dev`, `staging` or `prod`.
- Name: lowercase words joined by dashes, such as `stripe-secret-key`.

The dash style matters for [`.env` files](/docs/guides/sync-an-env-file/): `export` turns `stripe-secret-key` into `STRIPE_SECRET_KEY`.

## List projects

`vaultuner projects` prints every project that appears in your secret paths. A project exists only through its secrets, so it is gone when its last secret is gone.
