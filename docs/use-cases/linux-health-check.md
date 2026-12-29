---
title: Check the health of a Linux server
description: Ask ARAMIRA.ai to log in to a Linux server over SSH and report what needs attention.
---

# Check the health of a Linux server

## The prompt

An example prompt; adapt the host name and the checks to your server:

```text
Check web01 over SSH: disk space, memory, failed services, pending updates
and anything unusual in the logs since yesterday.
```

## Why it is useful

A routine check that takes a person twenty minutes of typing commands takes
ARAMIRA.ai one sentence. The agent runs the commands itself in its sandbox,
reads the output, and tells you only what needs attention. Ask it regularly
and problems such as a filling disk show up before they cause an outage.

## What a good answer covers

### 1. Connect

The agent connects to the server over SSH from its sandbox and works with
read-only commands unless you ask for a change.

### 2. Check

- **Disk**: usage per file system and inodes (`df -h`, `df -i`); which
  directories grow, for example logs or container images.
- **Memory and load**: free memory, swap use, load average against the number
  of CPUs, processes using the most memory or CPU.
- **Services**: failed systemd units (`systemctl --failed`), recent restarts.
- **Logs**: errors and warnings in the journal since the time you gave, kernel
  messages such as out-of-memory kills or disk errors.
- **Updates**: pending package updates, and whether a security update or a
  reboot is waiting.
- **Time and certificates**: is the clock synchronised; do local TLS
  certificates expire soon.

### 3. Report

A short summary on top, ordered by urgency: what is wrong, the evidence (the
command and the relevant output), and what to do. Things that are fine are
listed in one line, not explained.

### 4. Fix, only if you ask

If you ask the agent to fix something, such as cleaning old logs or restarting
a failed service, it says what it will run before it runs it.

## Variations

- "Do the same for all servers in the list in the Library, and give me one
  table."
- "Check web01 every Monday at 7:00 and tell me only if something is wrong."
  (uses a schedule)

<!-- TODO: Assumptions to confirm with Ales before publishing:
  - The example prompt is a draft by Claude; replace it with a real one.
  - Skill: AIOps/sysadmin (and Role/system-engineer). Confirm the agent uses SSH
    from the sandbox, and how it gets access: the sandbox's public SSH key added
    to the server's authorized_keys? A share with credentials? Add a short
    "Before you start" section with the steps.
  - Does the agent ask before running a command that changes something, or only
    if tool-call approvals are switched on (off by default)? Step 4 must match.
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
