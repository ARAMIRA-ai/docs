---
title: Troubleshooting
description: Common problems when installing and first starting ARAMIRA.ai, and how to fix them.
---

# Troubleshooting

## Download

| Symptom | Cause | Fix |
|---|---|---|
| The download stopped part-way | The connection dropped | Run the same `curl -C -` command again; it continues where it stopped |
| The checksum does not match | The file is damaged or incomplete | Delete it and download it again. Never use a file with a wrong checksum |

## After the first boot

| Symptom | Cause | Fix |
|---|---|---|
| The address shows an error or a blank page | ARAMIRA.ai is still starting; the first boot takes several minutes | Wait a few minutes and reload |
| The VM never gets an address | No DHCP on the chosen network, or the VM is on the wrong network | Check the bridge or bridged adapter is on your users' network |
| Users cannot open the address shown on the console | The VM is behind NAT or on a network only the host can reach | Attach it to a bridged network on your users' network |
| ARAMIRA.ai cannot finish starting, or cannot reach the AI service | The VM has no internet access, or a firewall blocks the hosts it needs | Allow the [outbound hosts](network.md#outbound-aramiraai-to-the-internet); on VirtualBox host-only, add the NAT adapter as the first adapter |
| The browser shows the sign-in page instead of the setup wizard | The browser rewrites `http://` to `https://` from an earlier visit | Use a private window |
| `https://` redirects to a name that does not resolve | The access URL holds an old value | [Set the access URL](../first-run/network-and-names.md#give-aramiraai-a-name) to the current name or address |
| The browser warns about the certificate | ARAMIRA.ai uses a self-signed certificate until you install a trusted one | See [Certificates](../first-run/network-and-names.md#certificates) |
| The address changed after a restart and bookmarks broke | The DHCP lease moved | [Reserve the address](../first-run/network-and-names.md#make-the-address-stable) on your DHCP server |
| Another machine's DNS name now points to ARAMIRA.ai | Your DHCP server registered the name ARAMIRA.ai announced | [Stop the announcement](../first-run/network-and-names.md#your-dhcp-server-may-register-a-dns-name-for-the-vm) |
| ARAMIRA.ai broke after its hostname was changed | Its components address each other by hostname | Change the hostname back and reboot; set names in DNS instead |

## VirtualBox

| Symptom | Cause | Fix |
|---|---|---|
| ARAMIRA.ai does not start, and the CPU in the VM has no AVX | On Windows, Hyper-V, WSL 2 or "Virtual Machine Platform" is enabled and VirtualBox runs on top of it | Turn those Windows features off, restart Windows, and start the VM again |
| The VM is very slow on Windows (a green turtle icon in the status bar) | Same as above: VirtualBox runs on top of Hyper-V | Same as above |
| "No bootable medium found" | Wrong firmware, or the disk is not on the SATA controller | `--firmware bios`; check `SATA-0-0` in `VBoxManage showvminfo` |
| `VBoxManage` says the medium is locked or in use | The disk is attached to a running VM | Shut that VM down; `VBoxManage list hdds` shows which VM holds it |
| The VM runs but you cannot see its console | It was started headless | `VBoxManage controlvm <vm> screenshotpng /tmp/c.png`, or start it without `--type headless` |
| The console shows `10.0.2.15` and nobody can open it | Only the NAT adapter is attached, or the console shows the NAT address of a host-only setup | Use bridged for network users; for host-only, open the `192.168.56.x` address |
| No address in bridged mode | Bridged onto the wrong host adapter, over Wi-Fi, or blocked by the host firewall | Check `bridgeadapter1` in `showvminfo`; prefer a wired adapter; allow the VM's traffic |
| Only the host can open ARAMIRA.ai | The VM uses host-only networking, which is local by design | Switch to bridged |
| `/dev/vboxdrv` is missing | The VirtualBox kernel driver is not loaded | See the [prerequisites](../install/virtualbox.md#linux-host-preparation) |
| The VM pauses or loses connections | The host went to sleep | Disable sleep on the host while ARAMIRA.ai runs |
| Data damage after a stop | The VM was stopped with `poweroff` | Always use `acpipowerbutton` and wait for `VMState="poweroff"` |

## Proxmox VE

| Symptom | Cause | Fix |
|---|---|---|
| ARAMIRA.ai does not start, and the CPU in the VM has no AVX | The CPU type is not `host`, or the node's CPU has no AVX | `qm set <vmid> --cpu host`; check `grep -w avx /proc/cpuinfo` on the node |
| The VM does not boot | UEFI firmware (OVMF) or an EFI disk was configured | Use the default SeaBIOS and remove the EFI disk |
| The thin pool runs out of space | Writing the image uses the full 62 GiB of the pool | Plan 62 GiB of pool space per ARAMIRA.ai VM |
| `qm disk import` fails with "No space left on device" | The filesystem holding the download is too small | Free up space on the node, or see the [tip on skipping the download](../install/proxmox.md#step-3-download-and-import-the-image) |
| `qm agent <vmid> ping` reports no agent | The guest agent does not answer | Use the console; the setting is harmless |
| Users cannot open the address | The VM's bridge is internal or behind NAT | `qm set <vmid> --net0 virtio,bridge=<bridge on users' network>,firewall=1`, then restart the VM |

## QEMU/KVM

See the troubleshooting table at the end of the
[QEMU/KVM guide](../install/qemu-kvm.md#troubleshooting). The most common
problems:

| Symptom | Cause | Fix |
|---|---|---|
| The VM never answers on the network and its console log stays empty | Started with `-vga none` | Use `-display none -vga std` |
| `-accel kvm: not found`, or the VM is very slow | KVM is not available on the server | Turn on virtualization in the firmware, load `kvm_intel` or `kvm_amd` |
| With NAT, only the server itself can reach ARAMIRA.ai | The port forwards are bound to `127.0.0.1` | Bind them to the server's address |

## Getting help

If your problem is not listed here, or a fix does not work, email
[support@aramira.ai](mailto:support@aramira.ai). Tell us which hypervisor you
use, what you did, and what you see, ideally with a screenshot.
