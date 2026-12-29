---
title: Analyze a Red Hat sos report
description: Give ARAMIRA.ai an sos report and get the likely cause of a problem on a Red Hat Enterprise Linux server.
---

# Analyze a Red Hat sos report

## The prompt

An example prompt; attach the report or let the agent collect it:

```text
Here is the sos report from db02. The server became unresponsive twice this
week around midnight. What is going on?
```

## Why it is useful

An sos report is the standard diagnostic bundle on Red Hat Enterprise Linux
and its derivatives, and the first thing Red Hat support asks for. It holds
hundreds of files: configuration, logs, and the output of many commands.
Reading it by hand takes hours. ARAMIRA.ai unpacks it in its sandbox, reads
the parts that matter for your question, and comes back with findings.

## What a good answer covers

### 1. Get the report

Either you attach the archive (`sosreport-*.tar.xz`) to the conversation, or
the agent connects to the server and runs `sos report` itself.

### 2. Orient

- System: host name, RHEL version, kernel, uptime, CPU and memory, whether it
  runs as a VM.
- When it happened: the times you gave, matched against the logs in the report.

### 3. Look for the cause

Around the time of the problem, the agent looks at:

- **Kernel messages**: out-of-memory kills, hung tasks, soft lockups, disk or
  file system errors.
- **Memory and swap**: was memory exhausted; which processes grew.
- **Storage**: full file systems, slow or failing disks, multipath or LVM
  problems.
- **Services and scheduled jobs**: what runs at midnight (cron, systemd timers,
  backups), and which services failed or restarted.
- **Configuration**: settings that differ from the defaults and are known to
  cause trouble, such as kernel parameters or limits.

### 4. Report

A short summary on top: the most likely cause, the evidence (file in the report
and the relevant lines), other findings worth fixing, and the next steps. If
the report does not hold enough data, the agent says what to collect next.

<!-- TODO: Assumptions to confirm with Ales before publishing:
  - The example prompt is a draft by Claude; replace it with a real one.
  - Skill: AIOps/sos-report-analysis ("Collect and analyze sos reports for Red
    Hat Linux"). Confirm both ways work: attaching an archive to a conversation
    (size limit?) and the agent collecting the report over SSH.
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
