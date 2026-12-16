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

Outbound connections use **HTTPS on TCP port 443**; only Ubuntu updates also
use HTTP on TCP port 80. Allow these hosts:

| Purpose | Hosts |
|---|---|
| AI inference | `ai.logman.io` |
| ARAMIRA.ai software (container images) | `docker.teskalabs.com`, `pcr.teskalabs.com`, `rcr.teskalabs.com` |
| Third-party container images | `registry-1.docker.io`, `auth.docker.io`, `production.cloudflare.docker.com`, `docker-images-prod.6aa30f8b08e16409b46e0173d6de2f56.r2.cloudflarestorage.com`, `download.docker.com` |
| Web application updates | `asabwebui.z16.web.core.windows.net`, `webappsreg.z6.web.core.windows.net`, `webappsreg-secondary.z6.web.core.windows.net` |
| Content updates | `libsreg.z6.web.core.windows.net`, `libsreg-secondary.z6.web.core.windows.net`, `lmio.blob.core.windows.net` |
| Operating system updates (TCP 443 and 80) | `archive.ubuntu.com`, `security.ubuntu.com` |

ARAMIRA.ai needs a direct connection to these hosts. Outbound proxy servers are
not supported yet; support is planned for a future release.

<!-- TODO: confirm this list for ARAMIRA.ai (it is taken from the LogMan.io networking page). Document proxy configuration once supported. -->

## Basic network services

The VM also needs the usual services of your network:

| Service | Port | Purpose |
|---|---|---|
| DHCP | UDP 67/68 | Getting an address (unless you configure a static one) |
| DNS | UDP/TCP 53 | Resolving the hosts above |
| NTP | UDP 123 | Keeping the clock right; certificates and sign-in depend on it |

<!-- TODO: confirm NTP servers used by default, and that DNS/NTP go to the servers given by DHCP. -->
