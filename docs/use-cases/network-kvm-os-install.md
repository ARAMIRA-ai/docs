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

## How ARAMIRA.ai works with the KVM

ARAMIRA.ai connects to the KVM through an MCP server. For JetKVM, the MCP
server gives the agent tools to:

| What | Tools |
|---|---|
| See the screen | `screenshot`, `zoom` (a closer look at part of the screen, for small text) |
| Use the mouse | `click`, `move_mouse`, `drag`, `scroll` |
| Use the keyboard | `type_text`, `paste_text`, `press_key`, `copy_text` |
| Control the machine | `power` |
| Boot from an image | `mount_image`, `unmount_image` |
| Text consoles | `terminal`, `serial` |

The agent works in a loop: take a screenshot, decide what to do, press keys or
click, and take another screenshot to check the result.

While the agent works, the JetKVM web page shows an **Agent has control**
banner, so anyone watching knows that the agent is at the console. Press
**Take control** in that banner to take over at any moment.

## Set up the JetKVM MCP server

First, create a token on the JetKVM:

1. In the JetKVM web interface, open **Settings > Access > Agents and API**.
2. Turn on **Allow agents and API access**.
3. Select **Connect an agent** and go through its four steps:
    1. **Choose your agent**: select **Other** (Any MCP client), then
       **Continue**.
    2. **Choose what it can do**: give it control of the computer, so that it
       can type and click, not only watch.
    3. **Name it**, for example `ARAMIRA.ai`.
    4. **Connect**: copy the token.

ARAMIRA.ai then appears in the list of connected agents on the same page,
with the time it was last active. Select **Revoke** there to cut its access at
any time.

Then add the JetKVM MCP server to the ARAMIRA.ai Library as
`/AI/MCP/jetkvm.json`. Set the URL to your JetKVM's address and the bearer
token to the one you copied:

```json
{
    "mcpServers": {
        "jetkvm": {
            "url": "http://<JetKVM IP address>/api/mcp",
            "headers": {
                "Authorization": "Bearer <from JetKVM>"
            },
            "description": "JetKVM KVM-over-IP console controlling the attached computer through screen, keyboard and mouse. Start with screenshot; coordinates are pixels in the returned screenshot image. terminal, paste_text and copy_text need OS Services on the target; power needs an active ATX or DC extension."
        }
    }
}
```

The `description` tells the agent how to use the device. Keep it: it explains
that some tools need extra hardware or software on the JetKVM side.

> **Note** `terminal`, `paste_text` and `copy_text` need OS Services on the
> target machine, and `power` needs a JetKVM ATX or DC extension. Without them,
> the agent still works through the screen, keyboard and mouse.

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

<!-- TODO: Confirmed by Ales 31 Dec 2026: the agent finished an Ubuntu Server
  install through JetKVM. The prompt above is Claude's example (Ales: the prompt
  is not important). Token: JetKVM Settings > Access > Agents and API (Ales's screenshot 31 Dec;
  Connect an agent > Other > what it can do > name > connect; exact option
  names in step 2 and the token display not yet seen). Open:
  whether the agent asks before erasing a disk (step 1); link the general
  "add an MCP server" page once it exists. -->
