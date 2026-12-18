---
title: First steps with ARAMIRA.ai
description: What to do in ARAMIRA.ai after the setup wizard and the agent personality are done.
---

# First steps with ARAMIRA.ai

You have finished the setup: the AI models are connected, your users exist,
and you have set up the agent personality. This page shows what to do next, so
that ARAMIRA.ai starts helping with real work in the first hour.

## Before you start

- Sign in with your own account (not `admin`), so that the agent uses the
  personality you just set up. The personality is set per user.
- Optional: an SSH account on one server that ARAMIRA.ai may reach, and an
  event or log line from your own systems to investigate.

## Step 1: Have your first conversation

Open Mission Control. The home page has two tiles for working with the AI
agent:

- **New Conversation** starts a fresh conversation with the agent.
- **Conversations** lists your earlier conversations, so you can read them
  again or continue where you left off. The same list is under
  **AI > Conversations** in the side menu.

![Mission Control home page with the New Conversation and Conversations tiles](images/mission-control-home.png)

Start with a question about your own environment, in your own words. You do
not need special syntax.

These prompts work on a fresh installation, before you connect anything:

- *"Remember that our gateways are managed by our provider and must never be
  rebooted without asking me."* The agent stores this as a fact, and recalls
  it in later conversations. See [Memory and facts](../guide/memory.md).
- *"Read this document and give me a one-page summary as a Word file, then a
  PDF of the same content."* Attach the document with **Add files ...**. The
  agent creates the files in its [sandbox](../guide/sandboxes.md), where you
  can download them.
- *"Build a one-page website for our team, with the text I paste below. Ask
  me about fonts and colours first."* The agent creates a static website in
  its sandbox, ready to download.

Each conversation is visible to everyone in your organisation unless you
choose **Only me** when you start it, see
[Conversations](../guide/conversations.md).

## Step 2: Describe your infrastructure and give access

This is the most important next step. ARAMIRA.ai is an AIOps agent, so it needs
to know your IT infrastructure and be able to reach it. An administrator
describes the infrastructure in `infra.md` (part of the sysadmin skill in the
Library) and gives ARAMIRA.ai access with SSH keys and API keys. The easiest
start is to ask the agent: *"Act as a sysadmin and help me document my
infrastructure: ask me for hosts, network segments and the SSH user."* See
[Describe your infrastructure](infrastructure.md).

## Step 3: Try an example investigation

Paste a real event from your own systems and ask ARAMIRA.ai to investigate it.
The [use-case examples](../use-cases/index.md) show prompts that work well,
for example [Investigate a UniFi IP address conflict](../use-cases/unifi-ip-address-conflict.md).

## Step 4: Look at the Library (administrators)

If you have the `ai-admin` role, open **Library** from the menu. It holds the
files that shape how ARAMIRA.ai behaves, for example the description of your
infrastructure. Regular users do not see the Library. See
[Library](../guide/library.md).

## Step 5: Bring in your team

Invite colleagues as described in [Create a user](setup.md#create-a-user), and
give them the `default/ai-user` role. Each person sets up their own agent
personality at first sign-in.

## Step 6: Let the agent check things on a schedule

Once the agent can reach your systems, let it do routine checks for you, for
example every weekday morning. See [Schedules](../guide/schedules.md).

## What next

- [Use-case examples](../use-cases/index.md): ideas for what to ask.
- [Use ARAMIRA.ai](../guide/index.md): a tour of conversations, sandboxes,
  shares, schedules and the Library.
- [Network address and names](network-and-names.md): give ARAMIRA.ai a stable
  address and a name.
- Questions or feedback: write to support@aramira.ai.
