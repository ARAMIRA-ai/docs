---
title: Conversations
description: Start conversations with the AI agent, decide who sees them, and find earlier ones.
---

# Conversations

Menu: **AI > Conversations**

A conversation is a chat with the ARAMIRA.ai agent. In a conversation the
agent can use tools and skills, run commands in its own
[sandbox](sandboxes.md), and remember facts for later (see
[Memory and facts](memory.md)). Every user with the `ai-user` role can use
conversations.

## Start a conversation

1. Go to **AI > Conversations** and click **New Conversation**.
2. Choose **Who can see this conversation?**: **Only me** or **Everyone in
   tenant**. If you choose neither, everyone in your organisation can see it.
3. Type your message and press **Submit**. Press **Stop** to interrupt the
   agent while it works.

To attach a file, click **Add files ...** next to the message box.

## Who can see a conversation

| Setting | Who sees it |
|---|---|
| Everyone in tenant (default) | All users of your organisation's ARAMIRA.ai |
| Only me | Only you. Private conversations show a lock icon in the list. |

Only the person who started the conversation can change this. Click the lock
or chat icon in the conversation header to switch between private and
tenant-wide.

There are no links for sharing a conversation with a single person. To show a
conversation to colleagues, make it tenant-wide.

> **Facts are shared anyway.** What the agent remembers as a fact is visible
> to everyone in your organisation, even if it learned it in a private
> conversation. See [Who sees facts](memory.md#who-sees-facts).

## Find, rename and delete conversations

The list shows each conversation with its status, last activity and model.

- **Search:** type into the filter above the list. It searches the content
  of the conversations, not only the titles.
- **Rename:** open the conversation and click its title. Press Enter to save
  or Escape to cancel. A conversation without a title gets one automatically.
- **Delete:** click the trash icon (**Delete conversation**) in the list and
  confirm. The conversation and all its messages are removed for good.

There is no export of a whole conversation. To copy an answer, use **Copy
Markdown to clipboard** or **Copy HTML to clipboard** on the message.

## The + menu

The **+** button in a conversation opens more options:

| Option | What it does |
|---|---|
| **Tools** | Choose which tools the agent can use in this conversation |
| **Skills** | Choose which skills the agent can use |
| **Model settings** | Choose the AI model |
| **Goal** | Give the agent a goal to work towards on its own |
| **Share** | Mount a [share](shares.md) (a persistent folder) into the conversation's sandbox |
| **Summarize** | Summarize the conversation so far |
| **Compact** | Shorten a long conversation so it fits the model again (when available) |
| **Report a problem** | Send a problem report to the ARAMIRA.ai team, see below |
| **Add files ...** | Attach files |

<!-- TODO (Ales): one sentence each on Goal and Compact from a user's point of view; screenshots later. -->

## Report a problem

If the agent did something wrong, open **+ > Report a problem**, describe
what went wrong in **What went wrong?**, and click **Submit report**. Your
description and the diagnostic data of this conversation, including the full
requests sent to the AI model, are then kept for one year so that the issue
can be investigated. Without a report, that diagnostic data is deleted after
two days.

## How long conversations are kept

Conversations are kept until someone deletes them. There is no automatic
expiry.
