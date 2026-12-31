---
title: Sandboxes
description: "The agent's own Linux workspace: what runs there, network modes, files, and lifetime."
---

# Sandboxes

Menu: **AI > Sandboxes**

A sandbox is a small Linux container where the agent works: it runs commands,
writes scripts and files, and connects to your systems over SSH or web APIs.
A conversation gets a sandbox when the agent first needs one. Every user with
the `ai-user` role can use sandboxes.

## What is in a sandbox

- **A Linux shell.** The agent runs commands there, and so can you, in the
  terminal on the sandbox page.
- **A persistent workspace.** Only `/workspace` and the home folder
  `/home/ai` are kept. The rest of the system is read-only, and temporary
  folders are emptied when the sandbox stops.
- **Shares** you mount appear as folders under `/workspace/<name>`, see
  [Shares](shares.md).
- **ARAMIRA.ai's SSH key**, so the agent can reach the servers you allowed,
  see [Describe your infrastructure](../first-run/infrastructure.md#ssh).

## Network: NAT or restricted

| Mode | In the list | Internet access |
|---|---|---|
| NAT (default) | `NAT` | Open: the sandbox can connect to anything the VM can reach, including your internal network |
| Restricted (in development) | `Restricted` | Meant to go only through ARAMIRA.ai's egress gateway, which filters the connections, with private address ranges blocked |

The **New Sandbox** drop-down already offers **New Restricted Sandbox**, but the
restricted mode is still in development. Do not rely on it to control where the
agent connects. For now, use your own firewall to limit what the VM can reach.

<!-- TODO (Ales): what the restricted mode allows by default (the gateway allowlist), and when users should pick it. -->

## Work with a sandbox

On **AI > Sandboxes** you see all sandboxes of your organisation. Click one to
open it.

| Button | What it does |
|---|---|
| **Show public SSH key** | Shows ARAMIRA.ai's public SSH key, with **Copy** |
| **New Sandbox** / **New Restricted Sandbox** | Creates an empty sandbox |
| **Start new conversation** | Starts a conversation that uses this sandbox |
| **Terminate** | Stops the sandbox. The files in `/workspace` stay. |
| **Launch** | Starts a stopped sandbox again |

The sandbox page has a terminal and a file browser for `/workspace`. In the
file browser you can **View file**, **Download**, search files, and upload
with **Upload to /workspace** or **Upload to folder**.

Limits: an upload can be up to 2 GiB. Files up to 512 KiB (images up to
16 MiB) can be viewed in the browser; download larger ones.

## Lifetime

A sandbox that has been idle for 3 hours is stopped automatically. Its
workspace is not deleted: click **Launch** to start it again with the same
files. Workspaces are never deleted automatically, so keep an eye on the
disk space of the VM.

## Who can use a sandbox

Sandboxes belong to your organisation, not to one person. Every user with
`ai-user` sees all sandboxes and can open their terminal, read and upload
files, and terminate them. Do not leave anything in a sandbox that your
colleagues should not see.
