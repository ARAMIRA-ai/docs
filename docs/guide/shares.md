---
title: Shares
description: Persistent folders that sandboxes and skills use, how to create them and get files in and out.
---

# Shares

Menu: **AI > Shares**

A share is a persistent folder that belongs to your organisation. It is
mounted into sandboxes as `/workspace/<name>`, so the agent can keep files
there across conversations and sandboxes. Every user with the `ai-user` role
can use shares.

Some shares are created and used by ARAMIRA.ai itself:

| Share | What it holds |
|---|---|
| `facts` | The facts the agent remembers, see [Memory and facts](memory.md) |
| `conversations` | The search index of your conversations |
| `lmio`, `gitlab`, `github` and others | Connection files and API keys for the skill of the same name, see [API keys](../first-run/infrastructure.md#api-keys) |

A skill that needs a share mounts it automatically when the agent uses the
skill, and creates it if it does not exist yet.

## Create a share

1. Go to **AI > Shares** and click **New Share**.
2. Enter a **Share name**, for example `my-notes`. Use letters, numbers,
   hyphens or underscores, and start with a letter or number.
3. Click **Create**.

## Mount a share in a conversation

1. In the conversation, open **+ > Share**.
2. Click **Mount** next to the share. It appears in the sandbox at
   `/workspace/<name>`.

Mounting or unmounting restarts a running sandbox. Click **Unmount** to remove
the share from the sandbox again; the files stay in the share.

## Look at the files

Click a share in the list to browse its files and preview them. This view is
read-only. To upload, change or download files, mount the share in a
conversation and use the file browser of the sandbox, see
[Sandboxes](sandboxes.md#work-with-a-sandbox).

## Good to know

- **Shares are visible to the whole organisation.** Every user of your
  ARAMIRA.ai sees every share. There is no per-user share.
- **No links, no expiry.** A share is not a public link, and it does not
  expire.
- **No delete in the web UI.** Shares cannot be deleted or renamed from the
  web UI yet.
- **No encryption.** Files in shares are stored as plain files on the VM.
