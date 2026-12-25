---
title: Describe your infrastructure
description: Tell ARAMIRA.ai about your IT infrastructure in infra.md and give it access to your systems, the most important step after setup.
---

# Describe your infrastructure

ARAMIRA.ai is an AIOps agent: it helps you run your IT. To do that well it
needs two things that only you can give it:

1. **Knowledge** of your infrastructure: what you run, where, and why. You
   write this down in one Markdown file, `infra.md`.
2. **Access** to your systems, so the agent can look for itself: SSH keys,
   API keys and similar credentials.

This is the most important step after the setup. Without it, ARAMIRA.ai can
only answer from what you paste into a conversation.

Any user can let the agent write `infra.md` in a conversation. To edit it by
hand in the Library, or to share it with your team, you need the `ai-admin`
role, see
[Make a user an ARAMIRA.ai administrator](ai-admin.md).

## Step 1: Write infra.md

`infra.md` is a reference file of the **sysadmin** skill, at
`/AI/Skills/AIOps/sysadmin/references/infra.md` in the Library. Out of the box
it is an empty stub that says *"This document is empty!"*.

The agent does not read `infra.md` in every conversation. It reads the whole
file when the sysadmin skill is in use, for example when you ask it to check a
server. There is no size limit, but keep the file short and easy to scan:
tables, not command dumps.

**The easiest way: let the agent write it.** Start a new conversation and ask,
for example: *"Document my IT infrastructure in infra.md."* The agent follows
the skill's own procedure (`references/init-infra.md`): it reads what is
already there, asks you one short questionnaire, writes the file, and then
checks SSH access to the hosts you named. It does not invent host names,
addresses or users; everything comes from you.

A good prompt to start with: *"Act as a sysadmin and help me document my
infrastructure: ask me for hosts, network segments and the SSH user."*

You can also edit it by hand: sign in with your own account, open
**Library**, go to `AI > Skills > AIOps > sysadmin > references`, open
`infra.md`, click **Edit**, and click **Save**.

Start small and add to it over time: a short, correct description is more
useful than a long, outdated one. Even a few lines with the SSH user, one
network segment and a table of the hosts you care about are enough.

### What to write

The skill expects this order of sections. Leave out what does not apply.

| Section | What to include |
|---|---|
| Header | Tenant or deployment name, date of the last update, owner contact for escalation |
| Access conventions | Default SSH user (often `tladmin`), SSH key, `sudo` rules, jump host (bastion) and when it is required |
| Network segments | Name, address range (CIDR) and notes on what the agent can reach |
| Hosts | Host name, IP address, role, how to reach it (direct or via the bastion), caveats |
| Services and endpoints | Important URLs and which hosts serve them |
| Operating notes | Change windows, hosts not to touch, "ask before restart" rules, segments the agent cannot reach |

Use tables for hosts and segments, so that the agent can scan them quickly.

> **Do not put secrets in infra.md.** Passwords, private keys and API keys
> do not belong in the file. Describe *which* access exists, and supply the
> credentials as described in Step 2.



### Share infra.md with your team

The Library keeps a file on one of three layers: **personal** (only you),
**tenant** (everyone in your organisation) and **global** (every organisation
on this ARAMIRA.ai). `infra.md` belongs on the **tenant** layer, so that every
colleague's agent works from the same description.

A change you save in the Library, or that the agent saves for you, first lands
on your **personal** layer. To share it with your team, promote it:

1. Open **Library** and go to
   `AI > Skills > AIOps > sysadmin > references > infra.md`.
2. Make your change and click **Save**. The file is now your personal copy.
3. Click **...** next to `infra.md` in the tree and choose **Promote**.

The file moves to the tenant layer, and everyone in your organisation now uses
it. Hover over the layer icon next to the file name to see which layer it is
on. Use **Restore** in the same menu to go back to the original file.

![Library with the menu of infra.md open, showing Promote](images/library-promote.png)

<!-- TODO (product): library_write (agent) cannot write to the tenant target yet; the agent's version lands on the personal layer and must be promoted by hand. -->

## Step 2: Give ARAMIRA.ai access

The agent works in its own Linux sandbox (see [Sandboxes](../guide/sandboxes.md)).
It reaches your systems from there, in two ways: over SSH with ARAMIRA.ai's
own key, and through the web APIs of your tools with API keys you provide.

### SSH

Your ARAMIRA.ai VM has one SSH key pair. It is created automatically, the
private key never leaves the VM, and every sandbox gets a copy. To let the
agent reach a server:

1. Get the public part of ARAMIRA.ai's SSH key: go to **AI > Sandboxes**,
   click **Show public SSH key**, and click **Copy**. It is one line that
   starts with `ssh-ed25519` and ends with `ai@logman.io`.
2. On each server, add it to `~/.ssh/authorized_keys` of the account the agent
   should use, for example a dedicated `aramira` account.
3. Record the server and the account in `infra.md`. ARAMIRA.ai has no default
   SSH user; the agent uses the one you write there.
4. Ask the agent to check access. It uses non-interactive SSH
   (`ssh user@host "command"`), and it reports a missing key or an unreachable
   network precisely instead of trying other user names.

The key is shared by the whole VM: every user's agent can use it. The
sandboxes also accept any host key without asking, so only add the key to
servers that the agent should reach, and use a network you trust.

### API keys

API keys are kept in files in a [share](../guide/shares.md), a folder that
the skill for that system mounts into the sandbox when it needs it. They are
not kept in the Library and not in `infra.md`. Out of the box, ARAMIRA.ai has
skills for these systems:

| System | Share | File |
|---|---|---|
| TeskaLabs LogMan.io | `lmio` | `/workspace/lmio/<instance>.json` with `BASE_URL` and `API_KEY`. The key value starts with `ApiKey `. Dots in the host name become hyphens: `app.example.com` is `app-example-com.json`. |
| GitLab | `gitlab` | `/workspace/gitlab/<instance>.cfg`, a `python-gitlab` configuration with `url` and `private_token` |
| GitHub | `github` | Ask the agent which file the GitHub skill expects |

For other systems with a web API, the agent can call the API directly with
`curl`; tell it in `infra.md` where the key file is.

To put a key file in place without pasting the key into a conversation:

1. Ask the agent to use the skill once, for example *"List my LogMan.io
   tenants"*. This mounts the share into the conversation's sandbox.
2. Open the sandbox in **AI > Sandboxes**, and use **Upload to folder** to
   upload the file into the share folder, for example `/workspace/lmio/`.

<!-- TODO (Ales): confirm this upload flow and the GitHub file name; is there a planned UI for credentials? -->

> **How the keys are protected.** Share folders are plain files on the VM,
> not encrypted, and every user of your organisation's ARAMIRA.ai can read
> them. Protect the VM itself, and use keys with the least access that does
> the job. The ARAMIRA.ai key you entered in **Connect AI models** is stored
> separately, in the Library, and only the `admin` account can change it.

### Good practice

- **Use dedicated accounts and keys** for ARAMIRA.ai, never a person's own.
  Then you can see what the agent did, and revoke its access in one place.
- **Start read-only.** Give the agent read access first, and widen it only
  where you want it to act.
- **Rotate and revoke.** Treat the agent's credentials like any service
  account's.

## Step 3: Check that it works

Start a [new conversation](first-steps.md#step-1-have-your-first-conversation)
and ask the agent to summarize your infrastructure, or to check one of the
servers you gave it access to.

For example:

- *"Summarize my infrastructure from infra.md."*
- *"Check that you can reach all hosts in infra.md over SSH and show me the
  uptime of each one."*
