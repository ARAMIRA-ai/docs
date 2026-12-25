---
title: Run ARAMIRA.ai on VirtualBox
description: Create and start the ARAMIRA.ai virtual machine on Oracle VirtualBox on Windows, macOS or Linux.
---

# Run ARAMIRA.ai on VirtualBox

VirtualBox runs on Windows, macOS (Intel) and Linux. This guide shows two ways
to create the ARAMIRA.ai VM:

- **[With the VirtualBox window](#create-the-vm-in-the-virtualbox-window)**, on
  any desktop. Start here if you are not sure.
- **[With `VBoxManage` on the command line](#create-the-vm-on-the-command-line)**,
  for servers without a desktop and for scripted installs.

Both create the same VM. The steps after it, finding the address and setting
ARAMIRA.ai up, are the same.

## Before you start

- An x86-64 host. Macs with Apple silicon cannot run ARAMIRA.ai at this moment.
- VirtualBox 7 installed from [virtualbox.org](https://www.virtualbox.org/wiki/Downloads).
- The image downloaded, renamed to `aramira.vhd` and its checksum checked. See
  [Download the image](download.md).
- On **Windows**, Hyper-V should be off. When Hyper-V, WSL 2 or Windows
  "Virtual Machine Platform" is enabled, VirtualBox runs much slower and may
  hide the AVX instructions ARAMIRA.ai needs. See
  [Troubleshooting](../reference/troubleshooting.md#virtualbox).

## Create the VM in the VirtualBox window

Menu names below are from VirtualBox 7. Older versions use similar names.

### 1. Copy the image to VirtualBox's own format (recommended)

VirtualBox can run the `.vhd` file directly, but then the downloaded file
becomes the VM's disk and changes as soon as the VM starts. A copy in
VirtualBox's own VDI format keeps the download as a clean original and lets you
take snapshots. It needs another 62 GiB of free space.

1. Open **File > Tools > Media** (Virtual Media Manager).
2. Click **Add** and select `aramira.vhd`.
3. Select it in the list and click **Copy**.
4. Choose **VDI (VirtualBox Disk Image)**, keep **Pre-allocated Full Size**
   unchecked, name the copy `aramira.vdi`, and click **Copy**.

If disk space is tight, skip this and use `aramira.vhd` itself in the next step.

### 2. Create the VM

1. Click **New**.
2. **Name:** `ARAMIRA.ai` (any name works; it is only VirtualBox's label).
   **Type:** Linux. **Version:** Ubuntu (64-bit). Leave **ISO Image** empty.
3. **Hardware:** at least 4096 MB of memory and 2 processors; 8192 MB and 4
   processors recommended. Leave **Enable EFI** unchecked.
4. **Hard Disk:** choose **Use an Existing Virtual Hard Disk File**, click the
   folder icon, and pick `aramira.vdi` (or `aramira.vhd`).
5. Click **Finish**.

### 3. Check the settings

Select the VM and open **Settings**:

1. **System > Motherboard:** **Enable EFI** must be unchecked. With EFI the VM
   does not boot.
2. **Audio:** uncheck **Enable Audio**. **USB:** uncheck **Enable USB
   Controller**. ARAMIRA.ai uses neither.
3. **Network > Adapter 1:** choose the network setup, as described in
   [Choose the network setup](#choose-the-network-setup) below. Under
   **Advanced**, set **Adapter Type** to **Paravirtualized Network
   (virtio-net)**.

### 4. Start it

Select the VM and click **Start**. A console window opens. Continue with
[Find the VM's address](#find-the-vms-address).

## Choose the network setup

Pick one of the two setups. Change network settings only while the VM is
powered off.

### Bridged: for users on your network (recommended)

The VM gets an address from your network, like any other computer, and everyone
on that network can open ARAMIRA.ai in a browser.

In **Settings > Network > Adapter 1**, set **Attached to** to **Bridged Adapter**
and **Name** to the host's network adapter that is connected to your users'
network. Prefer a wired adapter: bridging over Wi-Fi does not work with some
drivers.

### Host-only: for a private trial on the host itself

Only the computer running VirtualBox can open ARAMIRA.ai. Use this to try ARAMIRA.ai
before exposing it to your network.

A host-only network has no internet access, and ARAMIRA.ai needs it, so this setup
uses two adapters. Keep this order:

1. **Adapter 1:** **Attached to** **NAT**. This gives the VM internet access.
2. **Adapter 2:** check **Enable Network Adapter**, **Attached to**
   **Host-only Adapter**, and pick the host-only network (usually
   `vboxnet0` or "VirtualBox Host-Only Ethernet Adapter"). This is how your
   browser reaches ARAMIRA.ai. If none exists, create one in **File > Tools >
   Network Manager**.

Set the **Adapter Type** of both to **Paravirtualized Network (virtio-net)**.

## Find the VM's address

The first boot takes several minutes: ARAMIRA.ai downloads its components and
prepares its database. When it is up, the console shows a short banner above
the login prompt:

```
  Hostname: <hostname>
  IPv4: <address>
  IPv6: <link-local address>

<hostname> login: _
```

- **Bridged:** the `IPv4` line is the address to open in a browser.
- **Host-only:** the `IPv4` line may show `10.0.2.15`, the NAT address, which
  no browser can use. Use the host-only address instead, usually
  `192.168.56.101`. To see it, sign in on the console as `tladmin` (see
  [Console access](../first-run/network-and-names.md#console-access)) and run
  `ip -br addr`.

You can also look up the VM's MAC address (shown in **Settings > Network >
Advanced**) in your router's or DHCP server's list of devices.

## Set up ARAMIRA.ai

Open the address in a browser and continue with
[Set up ARAMIRA.ai](../first-run/setup.md).

Before you give the address to users, make it permanent. See
[Network address and names](../first-run/network-and-names.md).

## Everyday operations

- **Shut down cleanly:** right-click the VM, **Stop > ACPI Shutdown**, and wait
  until it shows **Powered Off**. Never use **Power Off**: it is like pulling
  the power cable and can damage ARAMIRA.ai's data.
- **Snapshots** (VDI disk only): select the VM, open **Snapshots**, click
  **Take**. Take one before an upgrade.
- **Keep the host awake.** If the host is a desktop or laptop, stop it from
  going to sleep while ARAMIRA.ai runs, or ARAMIRA.ai sleeps with it.

## Create the VM on the command line

These commands use `VBoxManage`, which comes with VirtualBox. They are written
for a Linux or macOS shell. On Windows, `VBoxManage.exe` is in
`C:\Program Files\Oracle\VirtualBox\`; adjust the variable syntax for
PowerShell, or use the VirtualBox window instead.

### Linux host preparation

On Linux, your user must be in the `vboxusers` group and the VirtualBox kernel
driver must be loaded:

```bash
id -nG | tr ' ' '\n' | grep -x vboxusers
ls -l /dev/vboxdrv
```

If `/dev/vboxdrv` is missing, install the driver for your distribution (on
Debian and Ubuntu the `virtualbox-dkms` package; on openSUSE
`virtualbox-kmp-default` matching the running kernel), then run
`sudo systemctl enable --now vboxdrv`, or `sudo /sbin/vboxconfig` where your
distribution ships that script instead. You need root only for this. Creating
and running VMs does not.

### Choose your values

```bash
VMNAME=aramira                 # the VM's name in VirtualBox (any name you like)
DIR=~/aramira                  # the folder that holds aramira.vhd
IFACE=enp2s0                   # the host network adapter to bridge onto
```

### Convert the image and create the VM

```bash
VBoxManage clonemedium disk "$DIR/aramira.vhd" "$DIR/aramira.vdi" --format VDI

VBoxManage createvm --name "$VMNAME" --ostype Ubuntu_64 --register
VBoxManage modifyvm "$VMNAME" \
  --memory 8192 --cpus 4 \
  --firmware bios \
  --ioapic on --rtcuseutc on \
  --audio-enabled off --usb-ohci off --usb-ehci off --usb-xhci off --vram 16 \
  --boot1 disk --boot2 none --boot3 none --boot4 none
VBoxManage storagectl "$VMNAME" --name SATA --add sata --controller IntelAhci \
  --portcount 2 --bootable on
VBoxManage storageattach "$VMNAME" --storagectl SATA --port 0 --device 0 \
  --type hdd --medium "$DIR/aramira.vdi"
```

`--firmware bios` is required. The minimum is `--memory 4096 --cpus 2`.

### Network

Bridged (choose `$IFACE` by its address, from the list):

```bash
VBoxManage list bridgedifs | grep -E "^(Name|Status|IPAddress):"
VBoxManage modifyvm "$VMNAME" --nic1 bridged --bridgeadapter1 "$IFACE" --nictype1 virtio
```

Or host-only, with NAT first for internet access:

```bash
VBoxManage list hostonlyifs          # usually vboxnet0
VBoxManage hostonlyif create         # only if the list above is empty
VBoxManage modifyvm "$VMNAME" \
  --nic1 nat --nictype1 virtio \
  --nic2 hostonly --hostonlyadapter2 vboxnet0 --nictype2 virtio
```

### Start and read the console

```bash
VBoxManage startvm "$VMNAME" --type headless
VBoxManage controlvm "$VMNAME" screenshotpng /tmp/aramira-console.png
```

Open the screenshot to read the address banner, as described in
[Find the VM's address](#find-the-vms-address).

### Everyday commands

```bash
VBoxManage list runningvms
VBoxManage controlvm "$VMNAME" acpipowerbutton     # clean shutdown
until VBoxManage showvminfo "$VMNAME" --machinereadable | grep -q '^VMState="poweroff"'; do sleep 3; done
VBoxManage startvm "$VMNAME" --type headless
VBoxManage snapshot "$VMNAME" take "before-upgrade"
```

To start ARAMIRA.ai when the host boots, enable the VirtualBox autostart service on
the host and run
`VBoxManage modifyvm "$VMNAME" --autostart-enabled on --autostart-delay 30`.

### Remote console without a desktop

With the Oracle VirtualBox Extension Pack installed, the VM's console is
available over the Remote Desktop Protocol:

```bash
VBoxManage modifyvm "$VMNAME" --vrde on --vrdeport 3389
```

Connect any RDP client to the host on port 3389. The port is unauthenticated by
default, so open it only on a trusted network or through an SSH tunnel.
