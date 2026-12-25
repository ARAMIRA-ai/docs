---
title: Download the ARAMIRA.ai image
description: Download the ARAMIRA.ai VHD image and check it against its SHA-256 checksum.
---

# Download the ARAMIRA.ai image

The image is a single file of about 62 GiB, `aramira.vhd`. Download it to the
machine that will run the VM.

On Proxmox VE and QEMU/KVM, download the image on the server itself, as the
[Proxmox VE](proxmox.md) and [QEMU/KVM](qemu-kvm.md) guides show. On Microsoft Azure you do not download it
at all: the [Azure guide](azure.md) copies it straight into your storage account.

## Where to get it

The image is available only in the [ARAMIRA.ai portal](https://www.aramira.ai/portal/):

1. Open the portal and enter your email address. If you are new, this creates
   your free account. There is no password: we email you a sign-in link.
2. Open the link from the email.
3. On the **Overview** page, the **Get started** box has a **Download the VM**
   link and the image's **SHA-256 checksum**. Keep both at hand.

The link does not expire. Each link points to one specific version of the
image, and its checksum belongs to that version. When a new version is
released, it gets a new link and a new checksum.

## Download

**In a browser:** open the link and save the file. Make sure the drive you save
to has at least 62 GiB free. Your browser saves the file under the name of its
version, for example `aramira-vm-261225.vhd`. Rename it to `aramira.vhd`, the
name that the commands on this page and in the install guides use.

**On the command line** (Linux, macOS, and Windows 10 or later, where `curl` is
built in):

```bash
curl -fL -C - -o aramira.vhd "<download link>"
```

To get the link for the command, right-click **Download the VM** in the portal
and copy the link address. The command saves the file as `aramira.vhd` straight
away.

`-C -` resumes an interrupted download: if it stops, run the same command again
and it continues where it left off. A browser download that fails part-way
usually has to start again, so the command line is the safer choice on a slow
or unreliable connection.

## Check the checksum

Before you use the file, make sure it arrived complete and unchanged. Compute its
SHA-256 checksum and compare it with the one shown in the portal. Reading 62 GiB
takes a few minutes.

**Windows** (PowerShell):

```powershell
Get-FileHash .\aramira.vhd -Algorithm SHA256
```

**macOS:**

```bash
shasum -a 256 aramira.vhd
```

**Linux:**

```bash
sha256sum aramira.vhd
```

The long string printed must be exactly the checksum shown in the portal (upper or
lower case does not matter). If it differs, the file is damaged or incomplete:
download it again. Do not use a file whose checksum does not match.

## Next step

Create the VM on your platform. See [Choose a platform](index.md#choose-a-platform).
