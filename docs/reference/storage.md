---
title: Expand the disk
description: Give ARAMIRA.ai more space when /data/hdd fills up; grow the virtual disk on the hypervisor, then add a partition, a physical volume, volume group space and filesystem space from inside the VM.
---

# Expand the disk

ARAMIRA.ai keeps the data of its containers on **`/data/hdd`**: MongoDB, ZooKeeper,
the Library, the agent's sandboxes and shares. The volume starts at 5 GiB. When it
fills, containers fail to write and the agent stops working. This page grows it.

The procedure has two halves. First you make the virtual disk larger on the
hypervisor. Then you work inside the VM: a new partition takes the new space, it
becomes a physical volume, it joins the `hddvg` volume group, and the logical
volume and the filesystem grow into it.

> **Warning:** growing is one-way. Neither the partition, nor the volume group,
> nor the filesystem can be made smaller again.

## Where the space goes

These are the volumes of the shipped image. Check them against your VM with
`lsblk` before you start.

| Partition | Volume group | Logical volume | Mounted at | Size in the image |
|---|---|---|---|---|
| `/dev/sda2` | — | — | `/boot` | 2 GiB |
| `/dev/sda3` | `systemvg` | `rootlv`, `loglv` | `/` and `/var/log` | 25 GiB |
| `/dev/sda4` | `dockervg` | `dockerlv` | `/var/lib/containerd` | 26 GiB |
| `/dev/sda5` | `hddvg` | `hddlv` | `/data/hdd` | 5 GiB |
| `/dev/sda6` | `ssdvg` | `ssdlv` | `/data/ssd` | 2 GiB |

This procedure appends a new partition at the end of the disk and adds it to
`hddvg`, so **only `/data/hdd` grows**. The other volumes sit earlier on the disk
and cannot be extended this way.

## Before you start

- Check how much space is left, and by what:

  ```bash
  df -h /data/hdd
  sudo du -sh /data/hdd/*
  ```

- Take a snapshot of the VM on the hypervisor, so you can go back if anything
  goes wrong. Remove it when the new space is in use and verified.
- Decide the new size. On Proxmox VE the disk lives on a storage pool: make sure
  the pool has room for the growth.
- You need root inside the VM. The `tladmin` account is in the `sudo` group.

## Step 1 - Grow the virtual disk on the hypervisor

On Proxmox VE the disk can be grown while the VM runs:

```bash
qm resize <vmid> scsi0 +62G
qm config <vmid> | grep scsi0
```

The second command shows the new `size=`. The run command names the disk key from
`qm config`, usually `scsi0`. On another hypervisor use its own tool, for example
`VBoxManage modifymedium disk <disk>.vdi --resize <megabytes>` on VirtualBox, or
`qemu-img resize <disk>.img <size>` on plain QEMU.

The VM does not see the new size until it rescans the device, which is Step 3.

## Step 2 - Open a shell in the VM

SSH is off in the shipped image. Open the VM console, either in the hypervisor's
web interface or with `qm terminal <vmid>` on Proxmox VE, and sign in as
`tladmin`. Turn SSH on and make it survive a reboot:

```bash
sudo systemctl enable --now ssh
```

Then let yourself in with a key. From the machine you work on:

```bash
ssh-copy-id tladmin@<vm-address>
ssh tladmin@<vm-address>
```

The rest of this page runs in that SSH session.

> **Note:** if SSH is not an option in your environment, every command below
> works the same in the VM console.

## Step 3 - Make the VM see the new size

```bash
lsblk /dev/sda
sudo sh -c 'echo 1 > /sys/class/block/sda/device/rescan'
lsblk /dev/sda
```

The size of `sda` must now show the new disk size, with the old partitions at the
start and free space at the end.

## Step 4 - Create the partition

The image does not ship a partitioning tool, so install one:

```bash
sudo apt-get update
sudo apt-get install -y parted
```

The backup copy of the partition table still sits at the old end of the disk.
Move it to the new end and answer `Fix` when parted asks:

```bash
echo Fix | sudo parted ---pretend-input-tty /dev/sda print
```

Now look at the free space, in sectors:

```bash
sudo parted /dev/sda unit s print free
```

The last `Free Space` line is the new room. Take its `Start` value, create the
partition from there to the end of the disk, and mark it as LVM:

```bash
sudo parted -s -a optimal /dev/sda mkpart primary <start>s 100%
sudo parted -s /dev/sda set <number> lvm on
sudo partprobe /dev/sda
lsblk /dev/sda
```

In the shipped image the partition number is `7`, and a 62 GiB growth gives
`/dev/sda7` with the type `Linux LVM`. Your `Start` value differs per disk size,
so always copy it from `print free`.

## Step 5 - Add the space to `/data/hdd`

```bash
sudo pvcreate /dev/sda7
sudo vgextend hddvg /dev/sda7
sudo lvextend -l +100%FREE /dev/hddvg/hddlv
sudo resize2fs /dev/hddvg/hddlv
```

`resize2fs` grows the filesystem while it is mounted, so there is no downtime.
The four commands run in this order for a reason: the physical volume is the new
partition, the volume group needs it before it can hand space to the logical
volume, and the filesystem needs the larger logical volume before it can grow
into it.

## Step 6 - Verify

```bash
df -h /data/hdd
sudo pvs
sudo vgs
sudo lvs
docker ps
```

`df` must show the new size, `hddvg` must list two physical volumes, and every
container must still run. Write a test file to be sure:

```bash
sudo dd if=/dev/zero of=/data/hdd/space-test bs=1M count=100
sudo rm /data/hdd/space-test
```

When you are satisfied, delete the snapshot from Before you start.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `parted: command not found` | The image has no partitioning tool | `sudo apt-get install -y parted` |
| parted warns that not all of the space is used | The backup partition table is at the old end of the disk | Run the `Fix` command in Step 4 |
| `lsblk` still shows the old size | The VM has not rescanned the device | Repeat Step 3, or restart the VM |
| `pvcreate` says the device already holds a physical volume | You picked an existing partition instead of the free space | Use the `Start` value from `print free`; the partition must be the new one |
| `lvextend` reports no free space in the volume group | `vgextend` did not run, or ran on another volume group | Run `sudo vgextend hddvg /dev/sda7` and check `sudo vgs` |
| `df` shows the old size after `lvextend` | The filesystem was not grown | Run `sudo resize2fs /dev/hddvg/hddlv` |
| `qm resize` fails with "no space left" | The storage pool is full | Free space on the node, or move the disk to a larger pool |

If the new space does not appear, or a container fails to start afterwards, stop
here and contact [support@aramira.ai](mailto:support@aramira.ai) with the output
of `lsblk`, `sudo pvs`, `sudo vgs`, `sudo lvs` and `df -h`.
