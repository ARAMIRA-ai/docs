---
title: Network address and names
description: Give ARAMIRA.ai a stable address and a friendly name without changing the VM itself.
---

# Network address and names

Users bookmark ARAMIRA.ai's address, and ARAMIRA.ai records it as its access URL and
uses it for its certificate. Settle the address, and the name if you want one,
before you hand it out.

## Keep the VM's own hostname

Do not change the hostname, the machine ID or the `/etc/hosts` file inside the
VM. ARAMIRA.ai's components find each other by that hostname, and its certificate
is tied to it. Changing it breaks ARAMIRA.ai in ways that are hard to see from
outside.

The VM's name in your hypervisor is only a label and can be anything.

Any name your users should type is set outside the VM, as described below.

## Make the address stable

The VM gets its address by DHCP. A lease can change, for example after a long
shutdown, and bookmarks then break. Fix it in one of two ways:

- **Reserve the address on your DHCP server (recommended).** Bind the VM's MAC
  address to a fixed IP address. Nothing changes inside the VM. Find the MAC
  with `qm config <vmid> | grep net0` on Proxmox VE, in the start script on
  QEMU/KVM (`MAC=`), or
  `VBoxManage showvminfo <vm> --machinereadable | grep '^macaddress1='` on
  VirtualBox.
- **On Microsoft Azure,** the VM keeps its private address, and the
  [Azure guide](../install/azure.md) gives it a stable DNS name
  (`<label>.<region>.cloudapp.azure.com`). Use that name as the access URL.
- **For a VirtualBox host-only trial,** take the address out of the dynamic range
  of VirtualBox's own DHCP server with `VBoxManage dhcpserver modify`.

## Give ARAMIRA.ai a name

If users should type a name such as `aramira.example.com` instead of an address,
create it outside the VM:

- **DNS record (recommended).** An `A` record from the name to the VM's fixed
  address. A trusted certificate needs this.
- **DHCP server.** Many DHCP servers can attach a name to the reservation.
- **The client's `hosts` file.** Enough for a few administrators testing
  ARAMIRA.ai, but not for users at large.

Then make ARAMIRA.ai use the name, so that its links and redirects point to it:
enter it as the **Access URL** in the [setup wizard](setup.md#phase-1-run-the-setup-wizard).
After setup, the access URL is part of the site configuration, kept in
ARAMIRA.ai's **Library** in the `/Site/` folder.

<!-- TODO: how-to for changing the access URL after setup. From code: PUBLIC_URL in /Site/model.yaml, then `cd /opt/site && ./gov.sh up` and `docker exec nginx-1 nginx -s reload`; the setup wizard comes back on every boot while the marker comment "# Change the default public URL to a custom domain." is still in the file. Needs a tested procedure before publishing. -->

Check from a user's machine:

```bash
dig +short aramira.example.com
curl -sS  -o /dev/null -w "http  %{http_code} -> %{redirect_url}\n" http://aramira.example.com/
curl -skS -o /dev/null -w "https %{http_code}\n"                   https://aramira.example.com/
```

If `https://` redirects to a name that does not resolve, the access URL still
holds an old value. Set it to the current name or address.

## Certificates

Out of the box ARAMIRA.ai uses a self-signed certificate, so browsers warn when
users open it. A certificate that browsers accept needs a DNS name that matches
the certificate and that the users' machines can resolve.

The certificate settings are also kept in the Library, in the `/Site/` folder.

<!-- TODO: link the how-to for installing a trusted certificate once it exists. -->

## Your DHCP server may register a DNS name for the VM

Many DHCP servers, including those in typical office routers, publish the
hostname a machine announces as a DNS name. ARAMIRA.ai announces its built-in
hostname, so it may take over that name on your network, even if another machine
used it before.

Check with `dig +short <hostname>.<your-domain>` before and after the first
boot. To stop the VM announcing its hostname, sign in to the VM console (see
[Console access](#console-access)) and edit the network configuration:

```bash
grep -l dhcp4 /etc/netplan/*.yaml                         # find the file
sudo cp /etc/netplan/<file>.yaml /etc/netplan/<file>.yaml.bak
sudoedit /etc/netplan/<file>.yaml
```

Add the `dhcp4-overrides` block under the interface the file already defines:

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    primary:                      # keep the interface name already in your file
      match:
        name: "en*"
      dhcp4: true
      dhcp-identifier: mac
      dhcp4-overrides:
        send-hostname: false      # do not announce the hostname
        use-hostname: false       # ignore a hostname sent by the server
```

```bash
sudo netplan try        # applies the change, rolls back unless you confirm
```

Indentation matters in YAML: `dhcp4-overrides` sits under the interface, and its
two keys two spaces deeper. This only changes what the VM announces; its
hostname stays the same.

## Running more than one ARAMIRA.ai VM

Every VM created from the same image starts with the same hostname, machine ID
and SSH host keys. On one network, two of them announce the same name and look
like the same machine.

<!-- TODO: replace this section when multi-VM deployments are announced. -->

Run one ARAMIRA.ai VM per network. If you need more than one, contact us before
you deploy the second.

## Console access

The VM's console is always available through your platform: the VM window in
VirtualBox, **Console** in the Proxmox VE web interface, the serial console
socket on QEMU/KVM (`nc -U serial.sock`), or **Serial console** in the Azure
portal.

You sign in to the console as **`tladmin`**, the operating system's
administrator account. Keep its password safe: it gives full administrative
access to the VM. You do not need this account for normal use of ARAMIRA.ai.

### Set the tladmin password at the first sign-in

`tladmin` has no password when the VM is new. The first time you sign in, the
console asks you to choose one:

1. At the `login:` prompt, type `tladmin` and press Enter.
2. When asked for a **New password**, type the password you want. Nothing
   appears on the screen while you type; this is normal.
3. Type the same password again when asked to **Retype new password**.

You are then signed in. From now on, sign in with `tladmin` and this password.

The usual Ubuntu password rules apply; ARAMIRA.ai adds none of its own.
SSH is off on a new VM, so until you [turn it on](#ssh-access), `tladmin` can
only sign in on the console.

### Change the tladmin password later

Sign in on the console (or over SSH) as `tladmin` and run:

```bash
passwd
```

Enter the current password, then the new one twice.

`tladmin` is not the same account as `admin`, the ARAMIRA.ai administrator you
create in the [setup wizard](setup.md). The two accounts and their passwords are
independent: changing one does not change the other.

## SSH access

SSH is off by default. To use it, sign in on the console as `tladmin` (see
[Console access](#console-access)) and turn it on.

**Until the next restart of the VM:**

```bash
sudo systemctl start ssh.service
```

**Permanently, so SSH also starts after every restart:**

```bash
sudo systemctl enable --now ssh.service
```

Check that it runs:

```bash
systemctl status ssh.service
```

Then connect from your computer with `ssh tladmin@<address>` and the `tladmin`
password. Make sure port 22 is open between your computer and the VM (on
Azure, add it to the VM's network security group, limited to your own IP).

**To turn SSH off again:**

```bash
sudo systemctl disable --now ssh.service ssh.socket
```

### Use an SSH key instead of the password (recommended)

A key is much harder to guess or steal than a password. Once your key works,
turn off password sign-in over SSH, so that nobody can try to guess the
`tladmin` password over the network. The console still accepts the password.

**1. Create a key on your computer** (skip this if you already have one in
`~/.ssh/id_ed25519.pub`). This works in a terminal on Linux and macOS and in
PowerShell on Windows:

```bash
ssh-keygen -t ed25519
```

Press Enter to accept the default file, and choose a passphrase to protect the
key.

**2. Copy the public key to the VM.** On Linux and macOS:

```bash
ssh-copy-id tladmin@<address>
```

On Windows (PowerShell):

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh tladmin@<address> "install -d -m 0700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 0600 ~/.ssh/authorized_keys"
```

Both ask for the `tladmin` password one last time.

**3. Check that the key works.** Open a new terminal and run
`ssh tladmin@<address>`. You should get in without the `tladmin` password (you
may be asked for your key's passphrase). Keep this session open until step 4
is done, so you cannot lock yourself out.

**4. Turn off password sign-in over SSH.** On the VM:

```bash
printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\n' | sudo tee /etc/ssh/sshd_config.d/10-key-only.conf
sudo sshd -t && sudo systemctl reload ssh.service
```

`sshd -t` checks the configuration first; the reload only runs if it is valid.
From a third terminal, confirm that `ssh tladmin@<address>` still works with
your key.

To allow passwords again, delete the file and reload:

```bash
sudo rm /etc/ssh/sshd_config.d/10-key-only.conf
sudo systemctl reload ssh.service
```

### Optional: sudo without a password

By default `sudo` asks for the `tladmin` password. If you administer the VM
often, especially over SSH with a key, you can let `tladmin` use `sudo` without
it:

```bash
echo 'tladmin ALL=(ALL) NOPASSWD: ALL' | sudo tee /etc/sudoers.d/tladmin && sudo chmod 440 /etc/sudoers.d/tladmin
sudo visudo -cf /etc/sudoers.d/tladmin      # must print: parsed OK
```

> **Warning:** anyone who gets into the `tladmin` account then has full control
> of the VM without knowing any password. Do this only together with
> [key-only SSH](#use-an-ssh-key-instead-of-the-password-recommended), and keep
> your SSH key protected with a passphrase.

To undo it:

```bash
sudo rm /etc/sudoers.d/tladmin
```
