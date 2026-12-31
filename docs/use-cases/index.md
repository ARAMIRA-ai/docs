---
title: What you can ask ARAMIRA.ai
description: Example conversations that show what the ARAMIRA.ai AIOps agent is good for.
---

# What you can ask ARAMIRA.ai

Each page in this section is one example conversation: what you type to the
ARAMIRA.ai agent, and what a good investigation and answer look like. Use them
as ideas for your own questions, or copy a prompt and adapt it.

| Example | What it shows |
|---|---|
| [Investigate a UniFi IP address conflict](unifi-ip-address-conflict.md) | Paste a raw security event and get a root-cause investigation and a fix |
| [Find a newly added IPMI / Supermicro device](find-new-ipmi-device.md) | Ask a plain question and get a list of new devices, with evidence and risk |
| [Respond to an UptimeRobot alert](uptimerobot-alert.md) | Use UptimeRobot's MCP server to read the monitor and its history, then find the cause |
| [Check the health of a Linux server](linux-health-check.md) | One sentence instead of twenty minutes of commands over SSH |
| [Analyze a Red Hat sos report](sos-report-analysis.md) | Hours of reading a diagnostic bundle, done by the agent |
| [Write an outage report as a PDF](outage-report-pdf.md) | Turn an investigation into a document for management |

<!-- DRAFT: add back when JetKVM is confirmed (Ales testing, 31 Dec 2026):
| [Install an operating system through a network KVM](network-kvm-os-install.md) | Console work on a machine with no OS yet, through a KVM such as JetKVM |
-->

## How the examples are written

- **The prompt** is shown verbatim, exactly as a user typed it.
- **What a good answer covers** sketches the investigation. The exact wording,
  the order of steps and the data the agent can reach depend on which log
  sources and integrations you connected to ARAMIRA.ai.
- **Why it is useful** says in one or two lines what the example teaches.
