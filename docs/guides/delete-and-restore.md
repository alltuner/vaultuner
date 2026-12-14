---
title: Delete and restore secrets
description: Delete a secret so you can undo it, find deleted secrets, and remove a secret for good.
sidebar:
  order: 4
---

## Delete a secret

`delete` asks for confirmation, then renames the secret with a `_deleted_/` prefix. The value stays in Bitwarden.

```sh
vaultuner delete myapp/api-key
```

Add `-f` to skip the question.

```sh
vaultuner delete myapp/api-key -f
```

After the delete, the secret is `_deleted_/myapp/api-key` in Bitwarden. `list`, `projects` and `export` ignore it.

## Find deleted secrets

`list -d` shows deleted secrets together with active ones, and adds a Status column.

```sh
vaultuner list -d
```

## Restore a secret

Give `restore` the original path, without the prefix.

```sh
vaultuner restore myapp/api-key
```

The secret gets its old name back, with its value and note.

## Delete for good

`--permanent` removes the secret from Bitwarden. You cannot restore it afterwards.

```sh
vaultuner delete myapp/old-key --permanent
```

`--permanent` also removes a secret that you already deleted. Give `delete` the original path. If a live secret and a deleted one share the path, `delete --permanent` removes the live one.

:::caution[No undo]
A permanent delete cannot be reversed.
:::
