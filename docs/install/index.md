---
title: Install ARAMIRA.ai
description: What the ARAMIRA.ai virtual machine needs and how the installation works.
---

# Install ARAMIRA.ai

ARAMIRA.ai ships as a single virtual machine disk image. Installing it takes four
steps:

1. **Download** the disk image and check its checksum. See
   [Download the image](download.md).
2. **Create a VM** around that disk on your platform. See
   [Choose a platform](#choose-a-platform) below.
3. **Start the VM** and read its network address from the console.
4. **Open that address in a browser** and run the one-time setup. See
   [Set up ARAMIRA.ai](../first-run/setup.md).

## Choose a platform

| Platform | Typical use | Guide |
|---|---|---|
| Oracle VirtualBox | Trying ARAMIRA.ai on a workstation (Windows, macOS on Intel, Linux) | [VirtualBox](virtualbox.md) |
| Proxmox VE | Running ARAMIRA.ai on your own server | [Proxmox VE](proxmox.md) |
| QEMU/KVM | Running ARAMIRA.ai on a Linux server without a virtualization platform | [QEMU/KVM](qemu-kvm.md) |
| Microsoft Azure | Running ARAMIRA.ai in the cloud, without downloading the image | [Microsoft Azure](azure.md) |

If you use another platform, contact [support@aramira.ai](mailto:support@aramira.ai).
More guides are on the way.

<!-- TODO: further platforms (VMware, Hyper-V) as guides are added. -->

## The image

| Property | Value |
|---|---|
| Format | Fixed-size VHD (`.vhd`) |
| Disk size | 62 GiB |
| Firmware | Legacy BIOS (GPT disk with a BIOS boot partition, no EFI partition) |
| Guest operating system | Ubuntu 26.04 LTS, 64-bit |
| Drivers | virtio network and disk drivers included |

<!-- TODO: confirm these values hold for every released image, or move them to a per-release table. -->

Keep the disk exactly the size it is. Do not grow or shrink it when you create
the VM.

## Requirements

### Hypervisor host

- A 64-bit Intel or AMD (x86-64) host with hardware virtualization enabled.
  Windows, macOS on Intel and Linux hosts all work. Arm hosts, including Macs
  with Apple silicon, cannot run the image at this moment.
- One of the [supported platforms](#choose-a-platform).
- Free disk space for the VM disk (see below). On VirtualBox, the downloaded
  image needs about 62 GiB more until you delete it.

### Virtual machine

| Resource | Minimum | Recommended |
|---|---|---|
| vCPU cores | 2 | 4 |
| Memory | 4 GB | 8 GB |
| Disk | 62 GiB (as shipped) | 200 GB |
| CPU features | AVX | AVX |

The CPU must support **AVX**. ARAMIRA.ai does not start without it. On Proxmox VE
and QEMU/KVM the guides set the CPU type to `host` for this reason. Current Azure VM sizes
have AVX. On VirtualBox the VM
normally gets the host's AVX support without any setting; see
[Troubleshooting](../reference/troubleshooting.md#virtualbox) if it does not.

The image comes with a 62 GiB disk, which is enough to install and start
ARAMIRA.ai. Plan to add more disk capacity soon after ARAMIRA.ai goes into use: its
data grows over time, and 200 GB is recommended for regular use. Keep the
disk at 62 GiB while you install, and grow it afterwards.

<!-- TODO: link the procedure for adding disk capacity to a running ARAMIRA.ai VM once it is documented. -->

### Network

- **Internet access from the VM.** ARAMIRA.ai downloads its components and uses
  its AI inference service from the first boot onward. A VM without outbound
  internet access will not finish starting. If your firewall restricts outbound
  traffic, allow HTTPS (TCP port 443) to the hosts listed in
  [Network requirements](../reference/network.md), plus HTTP (TCP port 80)
  for operating system updates. An outbound proxy is not supported yet.

- **Reachable from your users.** The VM's address is opened in a browser by the
  administrator and later by every user, so the VM must sit on a network those
  machines can reach. A VM behind NAT, or on an isolated internal network, is
  unusable for anyone but the host.
- **A stable address.** Users bookmark the address, and ARAMIRA.ai records it as its
  access URL and issues its certificate for it. Plan a fixed DHCP lease or a DNS
  name before you hand it out. See
  [Network address and names](../first-run/network-and-names.md).

### What you need to have ready

- The download link and the SHA-256 checksum of the image, from your ARAMIRA.ai
  welcome email.
- The API key for the AI inference service (`ai.logman.io`). Your welcome
  email contains a secure link to it. You enter it right after the setup
  wizard, in the **Connect AI models** step.

## Two rules worth knowing up front

**Do not rename the VM's guest operating system.** The hostname inside the image
is part of how ARAMIRA.ai's components find each other and of its certificate.
You can call the VM anything you like in your hypervisor; that label is separate
and harmless. If users should reach ARAMIRA.ai under a friendly name, set that name
outside the VM, in DNS or in your DHCP server.

**Run the setup before anyone else uses the address.** The first visit to the
address starts a one-time setup wizard meant for the administrator. See
[Set up ARAMIRA.ai](../first-run/setup.md).
