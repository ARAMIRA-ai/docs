---
title: Investigate an IP address conflict
description: Paste a raw network event and let ARAMIRA.ai find which devices share an IP address, and why.
---

# Investigate an IP address conflict

## The prompt

````text
Investigate:

```
CEF:0|Ubiquiti|UniFi Network|11.1.61|539|Device IP Address Conflict|8|UNIFIcategory=UniFi Devices UNIFIhost=SWORP UNIFInetworkName=OilVan Network UNIFInetworkSubnet=10.17.160.0/19 UNIFInetworkVlan=3 UNIFIreference=https://help.ui.com/hc/en-us/articles/19154105498007 UNIFIutcTime=2026-12-14T16:13:59.330Z msg=Multiple devices are using the same 10.17.170.113 IP address.
```
````

## Why it is useful

You do not need to explain anything. A one-word instruction and a raw event,
copied straight from a console, a syslog viewer or an alert email, are enough for
ARAMIRA.ai to decode the event, pull the surrounding context and come back with
a likely cause and a concrete fix. An IP address conflict is a typical "small
but annoying" incident: it causes intermittent outages that are hard to trace
by hand, because the symptom moves between two devices.

The event in the prompt comes from Ubiquiti UniFi, but that is only an
example. The same works with an IP conflict reported by any other source, such
as a Cisco, MikroTik or Fortinet device, a Windows or ISC DHCP server, or the
operating system of the affected machine, in CEF, syslog or any other format.

## What a good answer covers

### 1. Decode the event

ARAMIRA.ai first restates the event in plain language:

| Field | Value | Meaning |
|---|---|---|
| Vendor / product | Ubiquiti UniFi Network 11.1.61 | Event from the UniFi Network application (controller) |
| Event ID, name | 539, Device IP Address Conflict | Two or more devices answer for the same IPv4 address |
| Severity | 8 (of 10) | High in CEF terms |
| `UNIFIhost` | SWORP | The UniFi console or device that reported the event |
| Network | OilVan Network, VLAN 3, `10.17.160.0/19` | The subnet spans `10.17.160.0` to `10.17.191.255`, so `10.17.170.113` is a valid host address in it |
| Time | 2026-12-14 16:13:59 UTC | When the conflict was detected |
| Address | `10.17.170.113` | The contested address |

### 2. Find who is using the address

The key question is which devices (MAC addresses) claim `10.17.170.113`. A good
investigation looks for:

- **The DHCP lease** for `10.17.170.113` on the gateway that serves VLAN 3:
  which MAC holds it, since when, and its hostname.
- **ARP entries and client records** around 16:13 UTC that tie the address to
  more than one MAC. The UniFi client list usually shows both devices.
- **The switch port** each MAC was seen on, from the switch MAC address table,
  so a person can physically find the devices.
- **The vendor** of each MAC, from its OUI prefix (for example a printer, a
  hypervisor's virtual NIC, or an IoT device).

### 3. Look at history

- Is this the first conflict for this address, or does it repeat? Recurring
  conflicts at boot time point to a device with a static address.
- Are there other conflicts on the same network? Many conflicts at once point to
  a rogue DHCP server or a DHCP pool problem rather than to one device.
- Did anything change shortly before: a new device, a cloned VM, a DHCP scope
  or reservation edit, a firmware upgrade?

### 4. Name the likely cause

Ranked by how common they are:

1. **A static IP address inside the DHCP pool.** A device was configured by hand
   with `10.17.170.113`, and the DHCP server later leased the same address to
   another device. Check whether the address lies in the DHCP range of VLAN 3.
2. **A cloned virtual machine** that kept the original's static address (or,
   less often, its MAC address).
3. **A rogue DHCP server** on VLAN 3, such as a consumer router plugged in
   backwards, handing out overlapping addresses.
4. **A stale configuration**, for example a device that was moved from another
   site that uses the same addressing, or a duplicated fixed-IP reservation.
5. **A shared or floating address** (VRRP, a cluster virtual IP, a load
   balancer) configured on two nodes at once.

### 5. Recommend a fix

- Identify the device that should own `10.17.170.113`; move the other one to a
  free address or back to DHCP.
- If a device needs a fixed address, create a DHCP reservation for it, or give
  it an address outside the DHCP pool, and record it.
- If a rogue DHCP server is involved, find its port and shut it down; consider
  enabling DHCP guarding on the UniFi network.
- Confirm the fix: no new event 539 for this address, and one MAC per address
  in ARP.

The event carries the vendor article in `UNIFIreference`; a good answer links
to it for the UniFi-specific steps.

### 6. Report

A short summary on top: what happened, which two devices collide, the most
likely cause, the fix, and how urgent it is. Event severity 8 is high on the
CEF scale, but the real impact depends on what the two devices are: a conflict
with a gateway or a server is urgent, a conflict between two phones is not.

## What the agent can reach

What the agent can look at depends on what you connected:

- **Out of the box**, the agent has the event you pasted, its own knowledge,
  and public documentation it can fetch from the web, for example the UniFi
  documentation. It cannot search past events: ARAMIRA.ai does not collect
  logs itself.
- **With LogMan.io connected**, the agent can search the history of
  events (step 3) in LogMan.io. This needs a LogMan.io API key in the `lmio`
  share, see [API keys](../first-run/infrastructure.md#api-keys).
- **With access to your UniFi controller or devices**, the agent can look up
  clients, DHCP leases and switch tables (step 2) itself. This needs
  credentials you provide; ARAMIRA.ai has no built-in UniFi integration.

Without these, the agent tells you what to check and you run the checks.

<!-- TODO (Ales): whether SWORP is a UniFi console or a switch in the real example; ideally replace the sketch above with a real (redacted) answer from ARAMIRA.ai. -->
