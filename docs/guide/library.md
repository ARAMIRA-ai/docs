---
title: Library
description: "The Library: files that shape how ARAMIRA.ai behaves, and how to edit them."
---

# Library

Menu: **Library**

The Library holds the files that shape how ARAMIRA.ai behaves: site settings,
agent personalities, descriptions of your environment and more.

> **Who can see it.** Users with the `ai-admin` role and the built-in `admin` account (`superuser`) see **Library** in
> the menu. Regular users (`ai-user`) work with its content through the
> agent, but do not open it directly. To let a colleague edit the Library, see
> [Make a user an ARAMIRA.ai administrator](../first-run/ai-admin.md).

## What is in the Library

| Path | What it controls |
|---|---|
| `/AI/Soul/SOUL.md` | The agent personality, created in [Set up the agent personality](../first-run/setup.md#set-up-the-agent-personality). Each user has their own. |
| `/AI/Skills/` | All skills of the agent. The agent first sees only each skill's name and description, and reads the rest when it uses the skill. |
| `/AI/Skills/AIOps/sysadmin/references/infra.md` | The description of your infrastructure, see [Describe your infrastructure](../first-run/infrastructure.md) |
| `/AI/Skills/facts/SKILL.md` | How the agent stores and recalls facts, see [Memory and facts](memory.md) |
| `/AI/Prompts/default.md` | The base instructions of every new conversation |
| `/AI/Prompts/Extras/` | Extra instructions added after the base ones. Empty by default. |
| `/AI/AGENTS.md` | House rules for the agent's own files, such as how to handle secrets |
| `/Site/` | Site settings: the address of ARAMIRA.ai, the AI models and the ARAMIRA.ai key, and the services of the VM. Only `admin` can change them. |
| `/Templates/` | Templates for notifications |

## Layers: personal, tenant, global

A Library file can be stored on three layers, and ARAMIRA.ai uses the most
specific one:

| Layer | Who it applies to | Use it for |
|---|---|---|
| Personal | Only you | Your agent personality (`/AI/Soul/SOUL.md`) |
| Tenant | Everyone in your organisation | Shared files such as `infra.md` |
| Global | Every organisation on this ARAMIRA.ai | Settings in `/Site/` (only `admin`) |

**Save** stores your change on your personal layer. To share it with your
organisation, click **...** next to the file and choose **Promote**; **Restore**
in the same menu goes back to the original. See
[Share infra.md with your team](../first-run/infrastructure.md#share-inframd-with-your-team).

## Edit a file

See [Edit a Library file](../first-run/ai-admin.md#edit-a-library-file).

<!-- TODO (Ales): screenshots of the Library (later session); iterate over skills content. -->
