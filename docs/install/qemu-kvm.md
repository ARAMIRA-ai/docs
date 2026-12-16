---
title: Run ARAMIRA.ai on QEMU/KVM
description: Create the ARAMIRA.ai virtual machine on a Linux host with QEMU/KVM and libvirt, put the image on its disk and start it.
---

# Run ARAMIRA.ai on QEMU/KVM

This guide creates the ARAMIRA.ai VM on a Linux host with QEMU/KVM.
Run the commands as `root` on the host, or as a user who may manage virtual
machines.

<!-- DRAFT SKELETON: waiting for Ales's brief from the deployment on TeskaLabs infrastructure. Everything below the headings is a placeholder or a proposed approach to be checked against the brief. -->

## Before you start

- A Linux host with hardware virtualization (Intel VT-x or AMD-V) and KVM
  enabled, and a CPU with AVX. See the [requirements](index.md).
- <!-- TODO (brief): tools used: plain QEMU, or libvirt (virsh / virt-install / virt-manager)? Tested distribution and versions. -->
- More than 62 GiB free where the VM disk will live.
- A network bridge on the network your users are on.
  <!-- TODO (brief): bridge setup used (existing br0, macvtap, NAT default network?) -->

## Choose your values

```bash
URL='<download link>'      # from your ARAMIRA.ai welcome email
SHA256='<checksum>'        # from the same email
VMNAME=aramira             # the VM's name (any name you like)
DISKDIR=/var/lib/libvirt/images   # where the VM disk will live
BRIDGE=br0                 # the bridge on your users' network
```

<!-- TODO (brief): confirm the variables and defaults. -->

## Step 1 - Check the host

<!-- TODO (brief): checks used, e.g. KVM available, AVX, free space, bridge. -->

## Step 2 - Download and check the image

Download the image on the host and verify its checksum, as described in
[Download the image](download.md).

## Step 3 - Prepare the disk

<!-- TODO (brief): was the VHD used directly (format=vpc), or converted first (qemu-img convert to qcow2 or raw)? Which format and why? -->

## Step 4 - Create the virtual machine

<!-- TODO (brief): exact command (virt-install --import ... or a qemu-system-x86_64 command line) with CPU (host-passthrough?), 4 vCPU, 8 GB RAM, virtio disk and network, legacy BIOS (SeaBIOS), serial/VNC console, autostart. -->

## Step 5 - Start ARAMIRA.ai and find its address

<!-- TODO (brief): how to watch the console on first boot (virsh console, VNC), and how to find the IP (console banner, virsh domifaddr, DHCP lease). -->

Then continue with [Set up ARAMIRA.ai](../first-run/setup.md).

## Everyday operations

<!-- TODO (brief): start, shut down, autostart, snapshots/backups. -->

## Add disk capacity

<!-- TODO: grow the disk (qemu-img resize / virsh blockresize) once the in-VM procedure exists. -->
