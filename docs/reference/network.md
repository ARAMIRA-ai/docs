---
title: Network requirements
description: Ports and hosts ARAMIRA.ai uses, for firewall configuration.
---

# Network requirements

Use this page to configure firewalls around the ARAMIRA.ai VM.

## Inbound: users and administrators to ARAMIRA.ai

| Port | Protocol | From | Purpose | Required |
|---|---|---|---|---|
| 443 | TCP (HTTPS) | Users' and administrators' browsers | ARAMIRA.ai web interface | Yes |
| 80 | TCP (HTTP) | Administrator's browser; users' browsers | The one-time setup wizard; afterwards only a redirect to HTTPS | Yes for setup, recommended afterwards |
| 22 | TCP (SSH) | Administrators | Shell access to the VM | Optional, off by default |

## Outbound: ARAMIRA.ai to the internet

The VM connects out over **HTTPS on TCP port 443**. Only the Ubuntu package
mirrors use plain **HTTP on TCP port 80**. Allow these hosts:

| Purpose | Hosts | Port |
|---|---|---|
| AI inference | `ai.logman.io` | 443 |
| ARAMIRA.ai software (container images) | `docker.teskalabs.com`, `pcr.teskalabs.com` | 443 |
| Web application updates | `webappsreg.z6.web.core.windows.net`, `webappsreg-secondary.z6.web.core.windows.net` | 443 |
| Content and Library updates | `libsreg.z6.web.core.windows.net`, `libsreg-secondary.z6.web.core.windows.net` | 443 |
| Docker Engine updates | `download.docker.com` | 443 |
| Operating system updates | `archive.ubuntu.com`, `cz.archive.ubuntu.com`, `sk.archive.ubuntu.com`, `at.archive.ubuntu.com` | 80 |
| Operating system security updates | `security.ubuntu.com` | 80 |

The VM connects to these hosts directly; support for an outbound proxy server
is planned for a future release. Networks without internet access need an island
installation, see [Requirements](../install/index.md#network).

<!-- TODO (Ales): list confirmed from the product code (Dec 2026). Removed rcr.teskalabs.com, the Docker Hub hosts, asabwebui.z16... and lmio.blob... (not used by the shipped VM). The asab-maestro-library descriptors were not reviewed: confirm no image there comes from Docker Hub. -->

### What the agent itself connects to

The hosts above are what the VM needs to run and stay up to date. When the
agent works for you, its sandboxes also connect to the systems you point it
at: for example your servers over SSH (TCP 22), the web APIs of your tools,
or web pages it reads. Allow those connections from the VM's address as well,
in line with what you want ARAMIRA.ai to reach. See
[Describe your infrastructure](../first-run/infrastructure.md) for how to give
the agent access.

## Where the AI models run

The VM sends its requests for our hosted AI models only to the AI inference
host above. The models run in the European Union, mainly on our own AI cluster.
On the Free and Team plans, requests can also be handled by other EU providers
when our cluster runs short of capacity. If you connect your own models,
requests for them go to the address you set.

## Basic network services

The VM also needs the usual services of your network:

| Service | Port | Purpose |
|---|---|---|
| DHCP | UDP 67/68 | Getting an address (unless you configure a static one) |
| DNS | UDP/TCP 53 | Resolving the hosts above |
| NTP | UDP 123 | Keeping the clock right; certificates and sign-in depend on it |

<!-- TODO (Ales): NTP and DNS come from the Ubuntu base image (netplan, timesyncd), not from product code; confirm defaults and DHCP use. -->
