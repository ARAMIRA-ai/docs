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

You need the `ai-admin` role for this page, because `infra.md` lives in the
Library. See [Make a user an ARAMIRA.ai administrator](ai-admin.md).

## Step 1: Write infra.md

`infra.md` belongs to the **sysadmin** skill in the Library.

<!-- TODO (Ales): exact Library path of the sysadmin skill and infra.md. Does the file exist out of the box (with a template), or does the admin create it? Can the agent help write it in a conversation? Screenshot of the file in the Library. -->

1. Sign in with your own `ai-admin` account and open **Library**.
2. Open `infra.md` in the sysadmin skill.
3. Click **Edit**, describe your infrastructure, and click **Save**.

Plain sentences, lists and tables are all fine. Start small and add to it over
time: a short, correct description is more useful than a long, outdated one.

### What to write

A suggested outline:

| Section | What to include |
|---|---|
| Overview | What the organization does and what the IT supports, in a few lines |
| Sites and networks | Locations, IP ranges and VLANs, internet uplinks, VPNs |
| Key systems | Servers, hypervisors, firewalls, switches and Wi-Fi: name, address, role |
| Services | Important applications, where they run and who depends on them |
| Identity | Directory (for example Active Directory or Entra ID), admin groups |
| Monitoring and logs | Where logs and alerts come from (SIEM, syslog, UniFi, cloud) |
| Access | Which systems ARAMIRA.ai may connect to, and how (see Step 2) |
| Rules | What the agent must never do (for example: no changes in production without approval), maintenance windows, contacts |

<!-- TODO (Ales): confirm or replace this outline; ideally provide an example infra.md (anonymized) that we can publish. -->

> **Do not put secrets in infra.md.** Passwords, private keys and API keys
> do not belong in the file. Describe *which* access exists, and supply the
> credentials as described in Step 2.

<!-- TODO (Ales): confirm this rule. If credentials do live in the Library or the sysadmin skill, how are they protected? -->

## Step 2: Give ARAMIRA.ai access

<!-- TODO (Ales): how are credentials supplied: where ARAMIRA.ai's own SSH public key is found (or how a key pair is created), where API keys are stored, and which systems/APIs are supported today. -->

### SSH

1. Get ARAMIRA.ai's SSH public key. <!-- TODO: where -->
2. On each server the agent should reach, add the key to a dedicated account,
   for example `aramira`, in `~/.ssh/authorized_keys`.
3. Note the server and account in `infra.md`.

### API keys

Create an API key in the system you want ARAMIRA.ai to use (for example a
firewall, a hypervisor or a cloud account) and store it in ARAMIRA.ai.
<!-- TODO: where and how -->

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

<!-- TODO (Ales): one or two good verification prompts. -->
