---
title: Configuration
description: Where vaultuner reads its credentials, which one wins, and the environment variables that it understands.
sidebar:
  order: 2
---

## Credentials

vaultuner needs two values.

| Key | Environment variable | What it is |
|---|---|---|
| `access-token` | `BWS_ACCESS_TOKEN` | The access token of a Secrets Manager machine account. |
| `organization-id` | `BWS_ORGANIZATION_ID` | The ID of your Bitwarden organization. |

It reads the macOS Keychain first, under the service name `vaultuner`. For each value that the Keychain does not have, it reads the environment variable. When a value is in both places, the Keychain wins.

Store the values in the Keychain with [`config set`](/docs/reference/cli/#config).

When a value is missing from both places, a command that needs it exits and tells you to run `config set`.

## Environment variables

Use environment variables on a system without the macOS Keychain, or in a shell where the Keychain is not reachable (for example, over a remote login).

```sh
export BWS_ACCESS_TOKEN=<your-access-token>
export BWS_ORGANIZATION_ID=<your-org-id>
```

`vaultuner config show` warns when it cannot reach the Keychain.

## Bitwarden servers

By default vaultuner talks to Bitwarden's US cloud. Two more variables point it at another server, such as a self-hosted one.

| Variable | Default |
|---|---|
| `BWS_API_URL` | `https://vault.bitwarden.com/api` |
| `BWS_IDENTITY_URL` | `https://vault.bitwarden.com/identity` |
