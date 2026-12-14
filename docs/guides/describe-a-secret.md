---
title: Describe a secret
description: Attach a description and a note to a secret, and see how vaultuner stores them.
sidebar:
  order: 3
---

## Add a description

A description is one line that says what a secret is for. Add it with `--description` when you create the secret.

```sh
vaultuner set myapp/api-key "sk-abc123" --description "Stripe test key"
```

To add one later, leave out the value. `set` then changes only the description and keeps the value.

```sh
vaultuner set myapp/api-key --description "Stripe test key"
```

`get` shows the description next to the value.

```console
$ vaultuner get myapp/api-key
Path         myapp/api-key
Value        sk-abc123
Description  Stripe test key
```

## Add a note

A note is free text. Use `--note` or `-n`.

```sh
vaultuner set myapp/api-key -n "Rotated quarterly"
```

`get` shows it as `Note`. A description and a note go together in one command.

```sh
vaultuner set myapp/api-key "sk-abc123" \
  -d "Stripe test key" -n "Rotated quarterly"
```

Setting a note replaces the old note. Setting a description replaces the old description.

## How it is stored

Bitwarden gives each secret one note field. vaultuner writes the description there as YAML front matter, above the note text.

```text
---
description: Stripe test key
---
Rotated quarterly
```

You see this text when you open the secret in the Bitwarden web vault. A secret whose note has no front matter works as before: vaultuner treats the whole note as the note text, and adds the front matter only when you set a description.
