---
title: Install an operating system through a network KVM
description: Let ARAMIRA.ai work on a new machine's console through a network KVM such as JetKVM, before the machine has an OS or a network.
---

# Install an operating system through a network KVM

## The prompt

An example prompt; adapt the device, the machine and the OS:

```text
The new server in rack 2 is connected to the JetKVM at 10.0.5.20. Install
Ubuntu Server 24.04 LTS on it: one disk, static IP 10.0.5.31/24, gateway
10.0.5.1, OpenSSH enabled. Tell me when it is reachable over SSH.
```

## Why it is useful

A new machine has no operating system, no network configuration and no SSH,
so the usual remote tools do not reach it. A network KVM, such as JetKVM, sits
between the machine and the network: it captures the machine's screen and acts
as its keyboard and mouse, and many models can also present an ISO image as a
USB drive. Working through it, ARAMIRA.ai can do the console work a person
would otherwise do in front of the machine: get into the firmware setup, boot
the installer and answer its questions. Once the OS is up, the agent continues
over SSH as usual.

## What a good answer covers

### 1. Prepare

- Connect to the KVM and check what is on the machine's screen.
- Make the installer available: attach the OS image as virtual media, if the
  KVM supports it (JetKVM does: see
  [Mount a drive](https://jetkvm.com/docs/peripheral-devices/mount-drive)).
- Confirm the plan with you before anything is erased: which disk, which
  partitioning, which network settings.

### 2. Boot the installer

- Enter the firmware setup or the boot menu with the right key, and choose the
  virtual USB drive.
- If needed, adjust firmware settings, such as boot order or Secure Boot, and
  say what was changed.

### 3. Install

- Go through the installer screens: language, keyboard, disk, network, user,
  SSH server.
- Check each screen before answering it, and stop to ask if something
  unexpected appears, such as a disk with existing data.

### 4. Finish and hand over

- Detach the virtual media and reboot into the new OS.
- Check that the machine answers over SSH at the planned address.
- Report: what was installed, the settings used, the first user, and anything
  that still needs doing (updates, monitoring, adding it to the inventory).

## Variations

- "The server at the JetKVM 10.0.5.20 does not boot. Look at the console and
  tell me what is wrong."
- "Update the BIOS settings on this machine to boot from the network."

<!-- TODO: Unconfirmed, ask Ales before publishing:
  - The example prompt is a draft by Claude; replace it with a real one.
  - Has Ales actually done this with ARAMIRA.ai? Which steps worked (firmware,
    installer, virtual media)?
  - How the agent connects to the KVM: JetKVM web UI, its API, SSH (developer
    mode), something else? From the sandbox? Which credentials, stored where?
    (The built-in browser is headless and read-only, so probably not via it.)
  - How the agent "sees" the screen (screenshots and a vision model?) and types.
  - Which other network KVMs work (PiKVM, BMC/IPMI consoles)?
  - Does the agent ask before erasing a disk, or only if tool-call approvals are
    on? Step 1 must match.
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
