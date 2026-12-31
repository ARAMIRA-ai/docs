---
title: Find a newly added IPMI device
description: Ask ARAMIRA.ai to spot a server management interface that just appeared on your network.
---

# Find a newly added IPMI device

## The prompt

```text
Find a new  IPMI / supermicro that has been just added to our network.
```

## Why it is useful

A new baseboard management controller (BMC) is easy to miss and risky to
leave alone. IPMI interfaces, whether Supermicro IPMI, Dell iDRAC, HPE iLO,
Lenovo XClarity or another vendor's, often ship with default
credentials and old firmware, and they give full control of the server below
the operating system. The prompt names Supermicro only as an example: any
vendor's BMC is found the same way. A one-line question saves you from going through DHCP
leases, switch tables and scan results by hand.

## What a good answer covers

### 1. Find candidates

The agent looks for devices that appeared recently, for example in the last
24 hours or since a time you give, in:

- **DHCP leases**: new MAC addresses and hostnames. BMCs often announce
  telling hostnames, for example Supermicro BMCs start with `SMC` and Dell
  iDRACs with `idrac-`.
- **MAC vendor (OUI)**: MAC prefixes registered to server makers, such as
  Super Micro Computer, Dell, Hewlett Packard Enterprise or Lenovo.
- **Network events**: "new client connected" or "new device" events from
  switches, Wi-Fi controllers or the firewall.
- **Traffic**: connections to typical BMC ports: UDP 623 (IPMI/RMCP), TCP 443
  and 80 (web UI), TCP 5900 (KVM console) and TCP 22.

### 2. Confirm it is a BMC

For each candidate, the answer shows the evidence: IP address, MAC address and
vendor, hostname, switch port or VLAN, first-seen time, and which ports it
answers on. Matching on vendor alone is not enough, because the server's own
network cards carry the same vendor's MAC prefix.

### 3. Assess the risk

- Is the BMC on a dedicated management network or VLAN, or on a user or server
  network where anyone can reach it?
- Is it reachable from the internet?
- Are default credentials or an old firmware version likely (the agent says
  this is a risk to check, not a fact, unless it has the data)?

### 4. Recommend next steps

- Move the BMC to the management VLAN and restrict who can reach it.
- Change the default administrator password and update the BMC firmware.
- Disable IPMI over LAN (UDP 623) if you only use the web UI.
- Add the device to your inventory, with its owner.

### 5. Report

A short summary on top: which device is new, where it is plugged in, whether it
is exposed, and what to do first.

<!-- TODO: Assumptions to confirm with Ales before publishing:
  - Which data sources ARAMIRA.ai uses here: DHCP logs, UniFi/switch events,
    firewall flows, an active network scan? The steps above describe what a
    good investigation looks for, not confirmed product capabilities.
  - Whether ARAMIRA.ai can actively scan or probe a device (ports, web UI), or
    only works from collected logs.
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
