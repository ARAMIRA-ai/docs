---
title: Run ARAMIRA.ai on QEMU/KVM
description: Run the ARAMIRA.ai virtual machine on a Linux server with plain QEMU/KVM, convert the image, start it as a service and reach it from your network.
---

# Run ARAMIRA.ai on QEMU/KVM

This guide runs the ARAMIRA.ai VM on a Linux server with plain QEMU and KVM:
`qemu-system-x86_64` and `qemu-img`, without libvirt. The VM is described in
one small start script and runs as a systemd service.

Run the commands as `root` on the server.

## Before you start

- A Linux server with hardware virtualization (Intel VT-x or AMD-V), KVM
  enabled, and a CPU with AVX. See the [requirements](index.md).
- QEMU. On Debian and Ubuntu:

    ```bash
    apt install qemu-system-x86 qemu-utils
    ```

    This guide was tested with QEMU 8.2 on Ubuntu 24.04.

- About 90 GiB of free disk space while you set up: 62 GiB for the download and
  about 22 GiB for the VM disk. Once the VM runs you can delete the download.
  The VM disk then grows as ARAMIRA.ai stores data, up to 62 GiB.
- For a VM that everyone on your network can open: a network bridge on your
  users' network, for example `br0`. See [Step 3](#step-3-choose-the-network).

## Choose your values

Set these once in the shell you use for the rest of the guide:

```bash
URL='<download link>'      # portal, Get started: right-click Download the VM, copy link
SHA256='<checksum>'        # shown next to the link
DIR=/srv/aramira           # where the VM disk and its files live
VM=aramira                 # the VM's name (any name you like)
```

## Step 1 - Check the server

```bash
grep -o -m1 -w avx /proc/cpuinfo        # must print: avx
qemu-system-x86_64 -accel help          # must list: kvm
ls -l /dev/kvm                          # must exist
mkdir -p "$DIR" && df -h "$DIR"         # about 90 GiB free
```

If `kvm` is missing, turn on virtualization in the server's firmware (BIOS/UEFI)
and check that the `kvm_intel` or `kvm_amd` module is loaded
(`lsmod | grep kvm`).

## Step 2 - Download, check and convert the image

Download the image:

```bash
cd "$DIR"
curl -fL -C - -o aramira.vhd "$URL"
```

If the download stops, run the same command again; it continues where it left
off.

Check the checksum. The command prints `aramira.vhd: OK` if the file is intact:

```bash
echo "$SHA256  aramira.vhd" | sha256sum -c
```

If it prints `FAILED`, delete the file and download it again.

Convert the image to a qcow2 disk. This takes under a minute and turns the
62 GiB image into a disk of about 22 GiB that grows as needed and supports
snapshots:

```bash
qemu-img convert -f raw -O qcow2 aramira.vhd aramira.qcow2
qemu-img check aramira.qcow2            # must say: No errors were found
```

`-f raw` is correct: the image is a fixed VHD, whose content is the raw disk.
`qemu-img` reads it as raw, and the 512-byte VHD footer at the end is ignored.

Keep `aramira.vhd` until the VM has started successfully (Step 5), then delete
it: `rm "$DIR/aramira.vhd"`.

## Step 3 - Choose the network

ARAMIRA.ai is used from a browser, so its address must be reachable for your
users. Choose one of two ways:

| | Bridge (recommended) | User-mode NAT |
|---|---|---|
| The VM's address | Its own address on your network, from DHCP | The server's address |
| Who can reach it | Everyone on the network | Through ports you forward on the server |
| Needs | A bridge on the server, for example `br0` | Nothing |
| Good for | Real use | Testing, or servers where you cannot add a bridge |

**Bridge.** QEMU connects the VM to an existing bridge, but does not create the
bridge. If the server has no bridge yet, create one with your distribution's
network tools (for example netplan or NetworkManager) and put the server's
uplink in it. Then allow QEMU to use it:

```bash
mkdir -p /etc/qemu
echo "allow br0" >> /etc/qemu/bridge.conf
```

Without this line QEMU stops with `failed to parse default acl file
/etc/qemu/bridge.conf`.

**User-mode NAT.** QEMU gives the VM a private address (`10.0.2.15`) that exists
only inside QEMU. Users reach ARAMIRA.ai through ports forwarded on the server:
HTTP (80) for the one-time setup and HTTPS (443) for everyday use. Forward the
same port numbers, so that the redirect from HTTP to HTTPS lands on the right
port. Nothing else on the server may use ports 80 and 443. The forwards are
bound to the server's own address, not to `127.0.0.1`; otherwise nobody else
could reach them.

## Step 4 - Create the start script

Choose a MAC address for the VM once. Without one, QEMU gives every VM the same
MAC address, which clashes when two QEMU VMs share a bridge. This prints a
random one in QEMU's range:

```bash
printf '52:54:00:%02x:%02x:%02x\n' $((RANDOM%256)) $((RANDOM%256)) $((RANDOM%256))
```

Save this as `$DIR/start-aramira.sh`. Set `NETWORK` to the way you chose in
Step 3, and `MAC` to the address you just printed:

```bash
#!/bin/bash
set -eu
DIR=/srv/aramira
VM=aramira
MAC=52:54:00:00:00:00  # replace with the address you printed
NETWORK=bridge         # bridge or nat
BRIDGE=br0             # bridge only: the bridge on your users' network
SERVER_IP=192.0.2.10   # nat only: the server's address on your network

if [ "$NETWORK" = bridge ]; then
  NETDEV="bridge,id=net0,br=$BRIDGE"
else
  NETDEV="user,id=net0,hostfwd=tcp:$SERVER_IP:80-:80,hostfwd=tcp:$SERVER_IP:443-:443"
fi

exec qemu-system-x86_64 \
  -name "$VM" \
  -machine pc,accel=kvm \
  -cpu host -smp 4 -m 8192 \
  -drive file=$DIR/aramira.qcow2,if=virtio,format=qcow2,cache=none,discard=unmap \
  -netdev "$NETDEV" \
  -device virtio-net-pci,netdev=net0,mac=$MAC \
  -device virtio-rng-pci \
  -display none -vga std \
  -chardev socket,id=ser0,path=$DIR/serial.sock,server=on,wait=off,logfile=$DIR/console.log,logappend=on \
  -serial chardev:ser0 \
  -qmp unix:$DIR/qmp.sock,server=on,wait=off \
  -pidfile $DIR/$VM.pid \
  -daemonize
```

```bash
chmod +x "$DIR/start-aramira.sh"
```

What the important options do:

| Option | Why |
|---|---|
| `-machine pc,accel=kvm` | Uses KVM, and stops with an error if KVM is not available instead of running very slowly |
| `-cpu host` | Passes the server's CPU features, including AVX, to the VM |
| `-smp 4 -m 8192` | 4 vCPUs and 8 GiB of memory, as recommended. The minimum is `-smp 2 -m 4096`. |
| `if=virtio,format=qcow2` | The image has virtio drivers. Always give the format. |
| `virtio-rng-pci` | Randomness for the keys and certificates created at first boot. Without it the first boot can stall for minutes. |
| `-display none -vga std` | No window, but a graphics device. **Do not use `-vga none`**: the VM then never finishes booting. |
| `-chardev ... logfile=` | The serial console, on a socket you can attach to, with a log file of everything it prints |
| `-qmp unix:...` | QEMU's control socket, used to shut the VM down cleanly |

There is no firmware option: the image boots with QEMU's default BIOS
(SeaBIOS). Do not use UEFI (OVMF).

You can change the number of vCPUs and the memory later. Do not change the size
of the disk this way; see [Add disk capacity](#add-disk-capacity).

### A small control client

QEMU is controlled through its QMP socket. Save this client as
`$DIR/qmp.py`:

```python
#!/usr/bin/env python3
# Usage: qmp.py <qmp-socket> <command> ['<json-arguments>']
import json, socket, sys

s = socket.socket(socket.AF_UNIX)
s.connect(sys.argv[1])
f = s.makefile("rw")

def call(command, arguments=None):
    message = {"execute": command}
    if arguments:
        message["arguments"] = arguments
    f.write(json.dumps(message) + "\n")
    f.flush()
    while True:
        reply = json.loads(f.readline())
        if "return" in reply or "error" in reply:
            return reply

f.readline()                      # greeting
call("qmp_capabilities")
args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
print(json.dumps(call(sys.argv[2], args), indent=2))
```

<!-- TODO (Ales): the explicit mac= is not in the tested runbook (QEMU default 52:54:00:12:34:56); confirm. This client is written from the QMP protocol; the runbook's own qmp.py was not attached. Replace it with the tested one if they differ. -->

### Run it as a service

To start ARAMIRA.ai with the server and stop it cleanly, save a stop script as
`$DIR/stop-aramira.sh`. It asks the VM to shut down and waits up to 90
seconds:

```bash
#!/bin/bash
set -u
DIR=/srv/aramira
VM=aramira
[ -S "$DIR/qmp.sock" ] || exit 0
python3 "$DIR/qmp.py" "$DIR/qmp.sock" system_powerdown >/dev/null 2>&1 || true
for i in $(seq 1 45); do
  [ -f "$DIR/$VM.pid" ] && kill -0 "$(cat "$DIR/$VM.pid")" 2>/dev/null || exit 0
  sleep 2
done
python3 "$DIR/qmp.py" "$DIR/qmp.sock" quit >/dev/null 2>&1 || true
```

Then create `/etc/systemd/system/aramira.service`:

```ini
[Unit]
Description=ARAMIRA.ai (QEMU/KVM)
After=network-online.target
Wants=network-online.target

[Service]
Type=forking
PIDFile=/srv/aramira/aramira.pid
ExecStart=/srv/aramira/start-aramira.sh
ExecStop=/srv/aramira/stop-aramira.sh
TimeoutStopSec=120

[Install]
WantedBy=multi-user.target
```

```bash
chmod +x "$DIR/stop-aramira.sh"
systemctl daemon-reload
```

## Step 5 - Start the VM

> **Important:** if another ARAMIRA.ai VM from the same image already runs on this
> network, the new one starts with the same hostname and identity. Read
> [Running more than one ARAMIRA.ai VM](../first-run/network-and-names.md#running-more-than-one-aramiraai-vm)
> first.

```bash
systemctl enable --now aramira.service
systemctl status aramira.service
```

The first boot takes several minutes: ARAMIRA.ai downloads its components and
prepares its database. Give it time before you open the address.

## Step 6 - Find the VM's address

Read the end of the console log:

```bash
sed -e 's/\x1b\[[0-9;?]*[a-zA-Z]//g' "$DIR/console.log" | tail -12
```

When the VM is up, it shows a short banner above the login prompt:

```
  Hostname: <hostname>
  IPv4: <address>
  IPv6: <link-local address>

<hostname> login:
```

- **Bridge:** the `IPv4` line is the address to open. You can also find it from
  the VM's MAC address (`$MAC` in the start script) in your DHCP server's lease
  list.
- **User-mode NAT:** the banner shows `10.0.2.15`, which nobody can open. Use the
  server's address (`$SERVER_IP`) instead.

To type at the console, for example to [sign in as `tladmin`](../first-run/network-and-names.md#console-access),
attach to its socket:

```bash
nc -U "$DIR/serial.sock"           # one client at a time; Ctrl+C to leave
```

Check from another machine that ARAMIRA.ai answers:

```bash
curl -sS -o /dev/null -w '%{http_code}\n' http://<address>/
```

`200` means the setup wizard is waiting. `301` means the setup is already done
and HTTP only redirects to HTTPS.

## Step 7 - Set up ARAMIRA.ai

Open `http://<address>/` in a browser and continue with
[Set up ARAMIRA.ai](../first-run/setup.md).

Before you give the address to users, make it permanent: a DHCP reservation
for the VM's MAC address (bridge), or a fixed server address (NAT). See
[Network address and names](../first-run/network-and-names.md). Do not change
the VM's own hostname; give it a name in your DNS instead.

## Everyday operations

```bash
systemctl status aramira.service                     # running?
systemctl stop aramira.service                       # clean shutdown
systemctl start aramira.service
python3 "$DIR/qmp.py" "$DIR/qmp.sock" query-status   # QEMU's own view
```

A clean shutdown takes about half a minute. Do not kill the QEMU process: the
VM's disk may be left damaged.

### Snapshots and backups

With the VM stopped, `qemu-img` can take and restore snapshots of the qcow2
disk:

```bash
systemctl stop aramira.service
qemu-img snapshot -c before-upgrade "$DIR/aramira.qcow2"   # create
qemu-img snapshot -l "$DIR/aramira.qcow2"                  # list
qemu-img snapshot -a before-upgrade "$DIR/aramira.qcow2"   # go back to it
qemu-img snapshot -d before-upgrade "$DIR/aramira.qcow2"   # delete
systemctl start aramira.service
```

`qemu-img` refuses to work on the disk while the VM runs
(`Failed to get "write" lock`). That protects the disk; stop the VM first.

For a backup, copy `aramira.qcow2` while the VM is stopped. A copy taken while
the VM runs is not a usable backup.

## Add disk capacity

The VM disk is 62 GiB, and the partitions inside the VM are made for exactly
that size. Growing it takes two steps: enlarge the qcow2 file
(`qemu-img resize`, with the VM stopped), then grow the partitions inside the
VM. The procedure inside the VM is not documented yet; contact
[support@aramira.ai](mailto:support@aramira.ai) before you grow the disk.

<!-- TODO: link the in-VM grow procedure once it exists. -->

## Troubleshooting

| Symptom | Cause | What to do |
|---|---|---|
| `-accel kvm: not found`, or the VM is very slow | KVM is not available | Turn on virtualization in the firmware, load `kvm_intel` or `kvm_amd` |
| The VM never answers on the network and the console log stays empty | Started with `-vga none` | Use `-display none -vga std` |
| The console log is empty although the VM runs | The `-chardev` line has no `logfile=` | Add `logfile=$DIR/console.log,logappend=on` |
| `failed to parse default acl file /etc/qemu/bridge.conf` | QEMU may not use the bridge | `echo "allow br0" >> /etc/qemu/bridge.conf` |
| Bridged VM gets no address | The bridge has no uplink to your network | Put the server's network interface in the bridge |
| With NAT, only the server itself can reach ARAMIRA.ai | The forwards are bound to `127.0.0.1` | Bind them to the server's address |
| `-daemonize` fails at once | The serial console or monitor is on `stdio` | Keep the serial console and QMP on sockets, as in the script |
| `Failed to get "write" lock` | The VM is running | Stop the VM, then run `qemu-img` |
| The browser warns about the certificate | ARAMIRA.ai starts with a self-signed certificate | Expected; see [Accept the self-signed certificate](../first-run/setup.md#accept-the-self-signed-certificate) |
| The setup wizard does not appear, only HTTPS | The browser remembers the HTTPS redirect, or the setup is already done | Use a private window; see [Why a private window](../first-run/setup.md#why-a-private-window) |

For other problems, see [Troubleshooting](../reference/troubleshooting.md).
