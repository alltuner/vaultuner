---
title: Sync an .env file
description: Write the secrets of a project to a .env file, and read a .env file into your vault.
sidebar:
  order: 2
---

## Export secrets to a file

`export` writes the secrets of one project to a file. It defaults to `.env` in the current directory, and to the name of the current directory as the project.

```sh
vaultuner export -p myapp -o .env
```

An environment is matched exactly. Without `-e`, `export` writes only the project-level secrets (`myapp/NAME`). With `-e prod`, it writes only the secrets of `myapp/prod/NAME`.

```sh
vaultuner export -p myapp -e prod -o .env.prod
```

Each secret becomes one line. The name is upper-cased and its dashes become underscores, and the value is in double quotes.

```text
API_KEY="sk-abc123"
DB_PASSWORD="hunter2"
```

If the file exists, `export` appends to it and does not change the lines already there. A variable that the file already defines is not written again. It goes in as two comment lines that name the secret it came from.

When it finishes, it prints how many secrets it added and how many the file already had. Soft-deleted secrets are never exported.

## Import secrets from a file

`import` reads a `.env` file and creates one secret for each variable. It defaults to `.env` and to the name of the current directory as the project.

```sh
vaultuner import -p myapp -e dev -i .env
```

The name goes the other way: `DB_PASSWORD` becomes `db-password`, so this file creates `myapp/dev/db-password`. Without `-e`, the secret is a project-level one.

For each variable, `import` shows the variable, the length of its value and the path it will create, and asks `Store this secret?`. Add `-y` to accept all of them.

```sh
vaultuner import -p myapp -i .env -y
```

`import` skips blank lines and lines that start with `#`. It removes one pair of single or double quotes around a value. It never overwrites: a secret that already exists is skipped and reported.

## Round trip

Export and import convert names in opposite directions, so a lower-case, dashed secret name survives the trip: `api-key`, `API_KEY`, `api-key`. A name that has underscores or capitals comes back in lower case with dashes.
