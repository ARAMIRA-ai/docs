---
title: Run ARAMIRA.ai on Proxmox VE
description: Create the ARAMIRA.ai virtual machine on Proxmox VE, put the image on its disk and start it.
---

# Run ARAMIRA.ai on Proxmox VE

This guide creates the ARAMIRA.ai VM on a Proxmox VE node. Run the commands as
`root` on the node, either over SSH or in the node's **Shell** in the Proxmox web
interface.

## Choose your values

Set these once in the shell you use for the rest of the guide:

```bash
URL='<download link>'      # portal, Get started: right-click Download the VM, copy link
SHA256='<checksum>'        # shown next to the link
VMID=900                   # a free VM ID; `pvesh get /cluster/nextid` suggests one
VMNAME=aramira             # the VM's name in Proxmox (any name you like)
STORE=local-lvm            # the storage for the VM disk
BRIDGE=vmbr0               # the bridge on your users' network
```

## Step 1 - Check the node

```bash
pvesm status
qm list
ip -br addr show type bridge
grep -o -m1 -w avx /proc/cpuinfo
```

Check that:

1. `$STORE` is `active` and has more than 62 GiB available.
2. `$VMID` is not in `qm list`.
3. `$BRIDGE` is on the network your users are on. The address ARAMIRA.ai gets on
   that bridge is the address everyone opens in a browser. A bridge behind NAT,
   or an internal bridge with no uplink, gives an address nobody outside the
   node can open.
4. The last command prints `avx`. ARAMIRA.ai cannot run on a CPU without AVX.

## Step 2 - Create the VM

```bash
qm create $VMID \
  --name $VMNAME \
  --ostype l26 \
  --cores 4 --sockets 1 --cpu host \
  --memory 8192 --balloon 0 \
  --scsihw virtio-scsi-single \
  --net0 virtio,bridge=$BRIDGE,firewall=1 \
  --serial0 socket \
  --agent enabled=1 \
  --boot order=scsi0 \
  --onboot 1
```

- The default firmware (SeaBIOS) is correct. Do not switch to OVMF (UEFI) and do
  not add an EFI disk.
- `--cpu host` passes the host's CPU features, including AVX, to the VM.
- 4 cores and 8 GiB of memory are recommended; the minimum is
  `--cores 2 --memory 4096`.
- `--onboot 1` starts ARAMIRA.ai when the node boots.

The VM has no disk yet. Leave it stopped.

## Step 3 - Download and import the image

The download needs about 62 GiB of temporary space on the node. Check there is
room, then download the image:

```bash
df -h /var/tmp
curl -fL -C - -o /var/tmp/aramira.vhd "$URL"
```

If the download stops, run the same `curl` command again; it continues where it
left off.

Check the checksum. The command prints `aramira.vhd: OK` if the file is intact:

```bash
cd /var/tmp && echo "$SHA256  aramira.vhd" | sha256sum -c
```

If it prints `FAILED`, delete the file and download it again.

Import it into the VM and attach it as the boot disk:

```bash
qm disk import $VMID /var/tmp/aramira.vhd $STORE
qm set $VMID --scsi0 $STORE:vm-$VMID-disk-0,iothread=1
```

The import prints the name of the new disk at the end, for example
`unused0: successfully imported disk 'local-lvm:vm-900-disk-0'`. If the name
differs from `$STORE:vm-$VMID-disk-0`, use the printed name in the second
command.

Delete the download when the VM has started successfully:
`rm /var/tmp/aramira.vhd`.

> **Tip: no room for the download?** A fixed VHD is the raw disk content
> followed by a 512-byte footer. On thin LVM storage you can therefore skip the
> temporary file: create an empty 62 GiB disk (`qm set $VMID --scsi0 $STORE:62`)
> and write the image's first 62 GiB, without the footer, straight into it from
> the download server, for example with `curl` and range requests into the
> disk's device (`pvesm path $STORE:vm-$VMID-disk-0`). If you need help with
> this, contact [support@aramira.ai](mailto:support@aramira.ai).

## Step 4 - Start the VM

> **Important:** if another ARAMIRA.ai VM from the same image already runs on this
> network, the new one starts with the same hostname and identity. Read
> [Running more than one ARAMIRA.ai VM](../first-run/network-and-names.md#running-more-than-one-aramiraai-vm)
> first.

```bash
qm start $VMID
```

The first boot takes several minutes: ARAMIRA.ai downloads its components and
prepares its database. Give it time before you open the address.

## Step 5 - Find the VM's address

Open the VM's console: in the web interface select the VM and then
**Console**, or on the node run

```bash
qm terminal $VMID          # leave with Ctrl+O
```

When the VM is up, the console shows a short banner above the login prompt:

```
  Hostname: <hostname>
  IPv4: <address>
  IPv6: <link-local address>

<hostname> login: _
```

The `IPv4` line is the address to open. You can also find it from the VM's MAC
address (`qm config $VMID | grep net0`) in your DHCP server's lease list.

## Step 6 - Set up ARAMIRA.ai

Open the address in a browser and continue with
[Set up ARAMIRA.ai](../first-run/setup.md).

Before you give the address to users, make it permanent. See
[Network address and names](../first-run/network-and-names.md).

## Everyday operations

```bash
qm status $VMID
qm shutdown $VMID                  # clean shutdown
qm start $VMID
qm snapshot $VMID before-upgrade   # on storage that supports snapshots
```
