---
title: Respond to an UptimeRobot alert
description: Let ARAMIRA.ai read the monitor's details and history through UptimeRobot's MCP server and investigate the outage.
---

# Respond to an UptimeRobot alert

## The prompt

An example. Paste the alert as you received it, by email, Slack or another
alert channel:

```text
UptimeRobot says our website is down. Check the monitor in UptimeRobot and
find out why:

Monitor is DOWN: Company website (https://www.example.com) - Reason: Connection Timeout
```

## Why it is useful

UptimeRobot tells you *that* something is down. ARAMIRA.ai helps you find out
*why*. ARAMIRA.ai connects to external MCP servers, so through UptimeRobot's
MCP server the agent can read the monitor, its
incident history and its response times by itself, so you do not have to copy
them from the UptimeRobot dashboard. It then combines them with what it knows
about your own infrastructure: logs, recent changes, and the servers and
network devices behind the service.

## What a good answer covers

### 1. Read the alert from UptimeRobot

Using UptimeRobot's MCP server, the agent looks up:

- **The monitor**: its type (HTTP, keyword, ping, port, DNS and so on), the
  URL or host it checks, and its check interval.
- **The incident**: when it started, whether it is still open, and the
  reported cause, such as a timeout, a connection refusal or an HTTP 5xx error.
- **History**: earlier incidents on the same monitor, uptime and response times
  over the last days. A slow rise in response time before the outage points to
  load or resource exhaustion; a sudden stop points to a crash, a network
  change or an expired certificate.
- **Related monitors**: whether other monitors went down at the same time. Many
  monitors down at once points to shared infrastructure (network, DNS, a
  hosting provider), not to one application.
- **Third-party services**: whether a provider the service depends on reports
  an incident.

### 2. Check your side

The agent correlates the incident time with the data it has about your
infrastructure:

- Logs of the web server, load balancer, firewall and application around the
  start of the incident.
- Is the host reachable, and does DNS still resolve to the right address?
- For HTTPS monitors: has the TLS certificate expired?
- Recent changes: a deployment, a configuration change, a firewall rule, a
  maintenance task.

### 3. Name the likely cause and the fix

A short summary on top: what is down, since when, the most likely cause with
the evidence behind it, and what to do first. If the outage is planned work,
the agent can suggest a maintenance window so that UptimeRobot stops alerting.

### 4. Act, only if you allow it

With full access, UptimeRobot's MCP server can also pause or resume monitors
and schedule maintenance windows. Connect it with read-only access if you want
the agent to investigate only.

## Connect UptimeRobot

UptimeRobot hosts its MCP server at `https://mcp.uptimerobot.com/mcp`, on every
UptimeRobot plan including Free. You approve read-only or full access when you
connect, or you use an UptimeRobot API key (a read-only key allows read access
only). See [UptimeRobot's MCP page](https://uptimerobot.com/mcp/).

You start the investigation: paste or describe the alert in a conversation, as
in the prompt above.

<!-- TODO: Open points to confirm with Ales before publishing:
  - Confirmed 28 Dec 2026: ARAMIRA.ai connects to external MCP servers and calls
    UptimeRobot's functions (recent release). Still open: where the MCP
    connection is set up in ARAMIRA.ai, and which auth it supports (browser
    sign-in vs Bearer API key). Add the steps to "Connect UptimeRobot".
  - Confirmed 28 Dec 2026: today the user starts the investigation. Automatic
    reaction to a new alert is being built; do not document it until released,
    then add a section on it.
  - Which infrastructure data step 2 can use depends on the connected log
    sources; written as what a good investigation looks for, not as product
    capabilities.
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
