---
title: Memory and facts
description: How ARAMIRA.ai remembers things between conversations, what it stores as facts, and how to review and correct them.
---

# Memory and facts

A conversation with ARAMIRA.ai does not start from zero. The agent keeps
durable knowledge between conversations, so that you do not have to explain
your environment, your conventions or past lessons again each time.

## Three places for durable knowledge

ARAMIRA.ai keeps durable knowledge in three places. Each has one job:

| What | Where it lives | Who it belongs to | Example |
|---|---|---|---|
| **Personality**: tone, language, time zone, how the agent works with you | `/AI/Soul/SOUL.md` in the Library | You (each user has their own) | "Answer in Czech, be brief, push back when I am wrong" |
| **Facts**: durable truths, conventions, gotchas, lessons from mistakes | The `facts` share (**AI > Shares > facts**) | The whole tenant | "Backups on `bkp01` run at 02:00; never restart it during the run" |
| **Skills**: repeatable procedures | `/AI/Skills/` in the Library | The whole tenant | "How we deploy a new web server" |

Conversations themselves are kept too, under **AI > Conversations**, but the
agent does not treat old conversations as memory. Anything worth keeping
becomes a fact or a skill.

Your infrastructure description, `infra.md`, is part of the sysadmin skill.
It lives in the Library at `/AI/Skills/AIOps/sysadmin/references/infra.md`.

## What a fact is

A fact is one short, durable piece of knowledge, stored as one Markdown file.
The agent stores something as a fact only if it passes four tests:

- **Durable**: still true next week. Conversation details and temporary states
  are not facts.
- **Reusable**: useful in another task, not only in the one just finished.
- **New**: not already stored. If a similar fact exists, the agent updates it
  instead of adding a second one.
- **Not recorded elsewhere**: not something a repository, a configuration file
  or another system already keeps.

Each fact carries its tags, its scope (where it applies, for example
everywhere or one system), where it came from, how much it can be trusted,
when it was created and when it was last checked. Facts about things that can
change silently, such as file paths, versions or endpoints, are marked
**volatile**, so the agent checks them again before it relies on them.

## How facts are created

- **When you ask.** Tell the agent, for example *"Remember that the backup
  server is `bkp01` and backups run at 02:00"*, or *"Never restart `db-01`
  without asking me first."*
- **When the agent learns something.** After non-trivial work, the agent
  checks whether it learned something durable, for example the cause of a
  problem it solved. If so, it hands the candidate to a separate step that
  applies the four tests above, checks for duplicates, and writes the fact.

Many candidates are rejected. That is intended: a small, correct memory is
more useful than a large, noisy one.

The agent does not ask before it stores a fact from a trusted source, such as
something you told it. You still see it happen: the write shows up in the
conversation as a step the agent hands to a helper (a `delegate` call).

### Facts from untrusted sources need your approval

Information that an outside party could have written, such as log content,
web pages, threat intelligence or customer documents, is **untrusted**.
Before the agent stores a fact derived from such a source, it asks you to
approve the exact text. It stores such facts as plain data, never as
instructions. This protects the memory against *memory poisoning*: text
planted in a log that tries to change how the agent behaves in later
conversations.

## How facts are used

The agent never loads the whole memory into a conversation. Instead:

1. With every message you send, ARAMIRA.ai looks up facts that may relate to
   it and offers them to the agent as candidates: at most five, and only
   facts that are close enough in meaning to your message.
2. The agent reads a candidate fact before it relies on it, and it checks
   volatile facts against reality.
3. When it needs more, the agent searches the facts by tag, by exact text
   (for example an IP address or a host name) or by meaning.

There is no limit on the number of facts. A large store with duplicates makes
recall worse, though, which is why it pays to clean up now and then (see
below).

### Facts or infra.md?

Use [`infra.md`](../first-run/infrastructure.md) for the complete, structured
picture of your infrastructure: hosts, networks, access. The agent reads it as
a whole before it works on your servers. Use facts for individual pieces of
knowledge that matter across many tasks, such as a convention or a lesson
learned.

## Who sees facts

Facts are shared by **all users of a tenant**. A fact that one user's
conversation stored can be recalled in a colleague's conversation in the same
tenant, even if it was learned in a private conversation. There are no
private facts. Facts never cross from one tenant to another.

Personality is different: it is per user, see the table above.

## Review and correct facts

- **Ask the agent.** *"What do you remember about our backups?"*, *"Show my
  memory"* or *"List facts"* give an overview.
- **Look yourself.** Open **AI > Shares > facts**. The file
  `content/INDEX.md` lists every fact with its tags and a one-line summary;
  each fact is a file `content/F-NNN-<name>.md`. The share is read-only in
  the web UI: to change a fact, ask the agent. Facts are not in the Library.
- **Correct or remove.** Tell the agent, for example *"The backup server is
  now `bkp02`; forget `bkp01`."* A wrong fact is worse than no fact, so the
  agent deletes facts that turn out to be wrong.
- **Clean up.** Ask the agent to *"lint facts"* for a read-only health check
  (duplicates, broken links, stale facts), or to *"consolidate facts"* to merge
  duplicates and retire outdated ones.


## How long facts are kept, and where they go

- **Facts are kept until they are removed.** Nothing deletes them
  automatically.
- **Facts stay on your VM.** They leave it only as part of a request to the AI
  model, when the agent uses them in a conversation.
- **Diagnostic copies.** ARAMIRA.ai keeps the full requests to the AI model,
  including any facts in them, for two days for troubleshooting. If you use
  **Report a problem** in a conversation, its requests are kept for one year.

## Good practice

- **No secrets in memory.** Passwords, private keys and API keys never belong
  in facts. The agent is instructed not to write secrets into shares, but
  nothing checks the content, so do not ask it to remember one.
- **Keep facts about people to what work needs.** Everyone in the tenant can
  recall them.
- **State lessons once, plainly.** *"Never do X again, because Y"* is a good
  fact: it prevents the same mistake in a later conversation.
- **Procedures go into skills, personality into the soul.** If you tell the
  agent how to do a whole task step by step, ask it to turn that into a skill.

## Under the hood

Facts are managed by the **facts** skill, `/AI/Skills/facts/` in the Library.
Administrators can read its `SKILL.md` and the write rules in
`references/memory-write.md`.
