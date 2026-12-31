---
title: Collect and analyze a diagnostic report from a Linux server
description: Let ARAMIRA.ai collect diagnostic data from a Linux server, in the style of an sos report, and find the cause of a problem.
---

# Collect and analyze a diagnostic report from a Linux server

## The prompt

An example prompt; adapt the server and the problem:

```text
Collect an sos report from db02 and analyze it. The server became
unresponsive twice this week around midnight. What is going on?
```

## Why it is useful

When a Linux server misbehaves, the first step is to collect its state:
configuration, logs and the output of many commands. The idea comes from the
`sos` tool (formerly `sosreport`) that Red Hat support asks for, but ARAMIRA.ai
does this on any Linux distribution, such as Ubuntu, Debian, Red Hat
Enterprise Linux and its derivatives, or SUSE. Reading such a report by hand
takes hours. ARAMIRA.ai collects it, reads the parts that matter for your
question, and comes back with findings.

## What a good answer covers

### 1. Collect the data

The agent connects to the server and gathers a diagnostic snapshot: system
information, configuration, logs, and the output of commands that show the
state of memory, storage, network and services. If you already have an
archive, for example one made by `sos report`, you can give it to the agent
instead.

### 2. Orient

- System: host name, distribution and version, kernel, uptime, CPU and memory,
  whether it runs as a VM.
- When it happened: the times you gave, matched against the logs.

### 3. Look for the cause

Around the time of the problem, the agent looks at:

- **Kernel messages**: out-of-memory kills, hung tasks, soft lockups, disk or
  file system errors.
- **Memory and swap**: was memory exhausted; which processes grew.
- **Storage**: full file systems, slow or failing disks, RAID, multipath or
  LVM problems.
- **Services and scheduled jobs**: what runs at midnight (cron, systemd timers,
  backups), and which services failed or restarted.
- **Configuration**: settings that differ from the defaults and are known to
  cause trouble, such as kernel parameters or limits.

### 4. Report

A short summary on top: the most likely cause, the evidence (the file or
command and the relevant lines), other findings worth fixing, and the next
steps. If the data does not show enough, the agent says what to collect next.

<!-- TODO: Assumptions to confirm with Ales before publishing:
  - The example prompt is a draft by Claude; replace it with a real one.
  - Skill: AIOps/sos-report-analysis. Ales 31 Dec 2026: works on any Linux
    (Ubuntu etc.), inspired by the sosreport package. Confirm how it collects
    (own commands over SSH vs running `sos report` when installed) and whether
    an existing archive can be attached to a conversation (size limit?).
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
