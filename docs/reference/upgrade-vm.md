---
title: Upgrade the VM to a new image
description: "Move ARAMIRA.ai to a new VM image without losing data: archive the data on the old VM, install the new image as a new VM, restore the data, verify, then retire the old VM."
---

# Upgrade the VM to a new image

**You rarely need this page.** The ARAMIRA.ai software is updated from the web
application, without touching the VM. This page is for the rare case when the
VM itself has to be replaced by a new image.

<!-- TODO (Ales): link the software-update page (web UI, screenshot coming from Ales) from here and from "Before you start". -->

A new VM image is not installed over the old VM. Instead you archive its data, install the new image as a second
VM, restore the data into it, and check that everything is there. The old VM
stays switched off, untouched, until you are sure. If anything goes wrong, you
start the old VM again and you are back where you were.

Plan about two hours, most of it for the download. Users cannot work with
ARAMIRA.ai from the moment you stop the old VM until the new one is verified.

## What moves to the new VM

ARAMIRA.ai keeps its state in a few places. The archive takes all of them:

| Data | Where it lives on the VM |
|---|---|
| Conversations, messages, traces and uploaded files | MongoDB, database `lmio-microlink` |
| Users, tenants, roles and credentials | MongoDB, databases `auth` and `config` |
| Site settings, your Library changes and the secrets (including the key that encrypts stored credentials, the TLS certificate and the AI API key) | ZooKeeper: `/library` and `/asab/vault`, `/asab/config` |
| Facts and other shares | `/data/hdd/ai/shares` |
| Sandbox workspaces | `/data/hdd/ai/sandboxes` |
| The sandboxes' certificate authority and the agent's SSH key | `/data/hdd/ai/sandbox-ca`, `/data/hdd/lmio-microlink-1` |
| The `tladmin` home folder, with its SSH keys | `/home/tladmin` |

Container images, the web application, search indexes, caches and logs are not
archived. The new VM downloads or rebuilds them.

> **The secrets must travel with the data.** The `auth` database is encrypted
> with a key that is stored in ZooKeeper's vault. If you restore the database
> without that key, nobody can sign in. Always restore both together.

> **The archive contains your secrets in plain text.** Keep it somewhere only
> administrators can read, and delete it once the upgrade is verified.

## Before you start

- The newest image, downloaded and checked. See [Download the image](../install/download.md).
  Always upgrade to the newest image the portal offers, never to an older one.
  The old VM keeps updating its services while it runs, so an older image can
  hold older services than the data you restore into it.
- **The ARAMIRA.ai software on the old VM fully updated** (highly
  recommended), from the web application. Then the data you move was written
  by the newest software. Use the newest image as well, so that its services are
  not older than the old VM's.
- Room on the hypervisor for a second VM of the same size as the old one, for
  the time of the upgrade.
- A machine outside the VM to hold the archive, for example your workstation
  or the hypervisor host. The archive is usually a few gigabytes; most of it is
  sandbox workspaces and uploaded files.
- SSH access to the VM as `tladmin`. See
  [SSH access](../first-run/network-and-names.md#ssh-access).
- A snapshot of the old VM, if your hypervisor takes snapshots. It is a second
  safety net.

The commands on the VM run as root. Start a root shell with `sudo -i`.

## Step 1 - Write down the current state

You compare against these numbers at the end:

```bash
docker ps --format '{{.Names}}\t{{.Status}}' | sort
docker exec mongo-1 mongosh --quiet lmio-microlink --eval '
  ["conversations","items","traces","fs.files","schedules"].forEach(
    c => print(c, db.getCollection(c).countDocuments()))'
du -sh /data/hdd/ai/shares /data/hdd/ai/sandboxes
```

The number of `fs.files` can drop a little after the upgrade: ARAMIRA.ai's
housekeeping removes stored files whose traces have already expired. The other
counts must match exactly.

## Step 2 - Archive the data on the old VM

### 2.1 Stop everything except the databases

Stop the containers that start the others first, then the rest. Leave
`mongo-1`, `zookeeper-1` and `asab-library-1` running: the archive is taken
through them. This is where users lose access.

```bash
docker stop asab-governator-1 asab-remote-control-1
docker ps --format '{{.Names}}' | grep -v -x -e mongo-1 -e zookeeper-1 -e asab-library-1 | xargs -r docker stop
docker ps          # only mongo-1, zookeeper-1 and asab-library-1 are left
```

With the application stopped, nothing is written between the database dump and
the file copy, so the archive is consistent.

### 2.2 Dump MongoDB

```bash
mkdir -p /root/upgrade
docker exec mongo-1 mongodump --archive > /root/upgrade/mongodb.archive
docker exec -i mongo-1 mongorestore --archive --dryRun -v < /root/upgrade/mongodb.archive 2>&1 | grep -c 'found collection'
```

The second command reads the dump back without writing anything and counts the
collections in it. It must be more than zero.

### 2.3 Archive the files

```bash
tar -C / -cJf /root/upgrade/files.tar.xz \
  --exclude='node_modules' --exclude='__pycache__' --exclude='*.pyc' \
  --exclude='data/hdd/ai/sandboxes/*/.ai' \
  data/hdd/ai/shares data/hdd/ai/sandboxes data/hdd/ai/sandbox-ca \
  data/hdd/lmio-microlink-1 home/tladmin
```

The excluded folders are tool caches inside the sandboxes; they come back when
the tools run again.

### 2.4 Export ZooKeeper

ZooKeeper holds the settings, your Library changes and the secrets. Some of
them are several lines long, such as keys and certificates, so they are
exported with a short Python script that runs in the `asab-library-1`
container:

```bash
docker exec -i asab-library-1 python3 - > /root/upgrade/zookeeper.json <<'PY'
import base64, json
from kazoo.client import KazooClient

zk = KazooClient(hosts="zookeeper-1:2181")
zk.start()
nodes = {}

def walk(path):
    data, _ = zk.get(path)
    nodes[path] = base64.b64encode(data or b"").decode()
    for child in sorted(zk.get_children(path)):
        walk(path.rstrip("/") + "/" + child)

walk("/")
zk.stop()
print(json.dumps(nodes, indent=1, sort_keys=True))
PY
python3 -c "import json; print(len(json.load(open('/root/upgrade/zookeeper.json'))), 'znodes')"
```

The last command prints the number of exported nodes, typically about a
hundred.

### 2.5 Checksums

```bash
cd /root/upgrade && sha256sum * > SHA256SUMS && cat SHA256SUMS
```

## Step 3 - Copy the archive off the VM

The old VM is about to be switched off, so the archive must not stay on it.
From the machine that will keep it:

```bash
mkdir aramira-upgrade && cd aramira-upgrade
ssh tladmin@<old VM address> 'sudo tar -C /root/upgrade -cf - .' | tar -xf -
sha256sum -c SHA256SUMS
```

Every line must end with `OK`.

## Step 4 - Shut down the old VM and keep it

Stop the databases cleanly, then power off:

```bash
docker stop zookeeper-1 mongo-1
sync
poweroff
```

Do not delete the old VM or its disk. It is your way back until Step 7 is
done. Make sure it does not start on its own when the host reboots, for example
with **Start at boot** off in Proxmox VE.

## Step 5 - Install the new image as a new VM

Create the new VM with your platform's install guide, with three differences:

- **Give it the old VM's MAC address**, so that it gets the old VM's DHCP
  lease, address and DNS name. Users keep their bookmarks, and the restored
  certificate still matches. Copy the MAC address from the old VM's network
  settings. The old VM is off, so the two never meet on the network.
- **Do not run the setup wizard** in the browser. The restore brings back the
  old settings, users and `admin` password, and then switches the wizard off.
- **Give it the disk space the data needs.** The image comes with 5 GiB for
  `/data/hdd`. If the old VM's disk was grown, or `du` in Step 1 showed more
  than about 4 GiB, grow the new VM's disk before the restore. See
  [Expand the disk](storage.md).

Start the new VM and wait until the console shows its address. Sign in on the
console as `tladmin` and set its password (see
[Set the tladmin password at the first sign-in](../first-run/network-and-names.md#set-the-tladmin-password-at-the-first-sign-in)),
then turn on SSH:

```bash
sudo systemctl enable --now ssh.service
```

Copy the archive to the new VM:

```bash
ssh tladmin@<new VM address> 'mkdir -p upgrade'
scp * tladmin@<new VM address>:upgrade/
ssh tladmin@<new VM address> 'cd upgrade && sha256sum -c SHA256SUMS'
```

## Step 6 - Restore the data on the new VM

In a root shell on the new VM, with the archive in `/home/tladmin/upgrade`:

### 6.1 Stop everything except the databases

```bash
docker stop asab-governator-1 asab-remote-control-1
docker ps --format '{{.Names}}' | grep -v -x -e mongo-1 -e zookeeper-1 -e asab-library-1 | xargs -r docker stop
```

### 6.2 Restore the files

```bash
tar -C / -xJpf /home/tladmin/upgrade/files.tar.xz
```

Run it as root, so that file owners and permissions come back exactly. This
also brings back the old `tladmin` SSH keys.

### 6.3 Restore MongoDB

```bash
docker exec -i mongo-1 mongorestore --archive --drop \
  --nsInclude 'lmio-microlink.*' --nsInclude 'auth.*' --nsInclude 'config.*' \
  < /home/tladmin/upgrade/mongodb.archive
```

The output ends with the number of documents restored and `0 document(s) failed`.

### 6.4 Restore ZooKeeper

The import writes back your Library changes, the secrets, the tenant settings
and the AI API key. It leaves the new image's own site model in place and
copies only the access URL (`PUBLIC_URL`) into it:

```bash
docker exec -i asab-library-1 python3 - <<PY
import base64, json
from kazoo.client import KazooClient

dump = json.loads(base64.b64decode("""$(base64 -w0 < /home/tladmin/upgrade/zookeeper.json)"""))

SUBTREES = ("/library/.personal", "/asab/vault", "/asab/config/Tenants")
NODES = ("/library/Site/model-ai-api-key.yaml",)

zk = KazooClient(hosts="zookeeper-1:2181")
zk.start()

def put(path, data):
    if zk.exists(path):
        zk.set(path, data)
    else:
        zk.create(path, data, makepath=True)

n = 0
for path, b64 in sorted(dump.items()):
    if path in NODES or any(path == r or path.startswith(r + "/") for r in SUBTREES):
        put(path, base64.b64decode(b64))
        n += 1
print("zk nodes written:", n)

old_model = base64.b64decode(dump["/library/Site/model.yaml"]).decode()
public_url = next(l.split(":", 1)[1].strip() for l in old_model.splitlines()
                  if l.strip().startswith("PUBLIC_URL:"))
path = "/library/Site/model.yaml"
model, _ = zk.get(path)
out = []
for line in model.decode().splitlines():
    if line.strip().startswith("PUBLIC_URL:"):
        line = "  PUBLIC_URL: " + public_url
    out.append(line)
zk.set(path, ("\n".join(out) + "\n").encode())
print("PUBLIC_URL ->", public_url)
zk.stop()
PY
```

It prints the number of nodes written and the access URL it set.

### 6.5 Start ARAMIRA.ai

```bash
docker start $(docker ps -aq)
cd /opt/site && ./gov.sh up
```

`gov.sh up` needs `asab-governator-1` and `asab-remote-control-1` to be up;
the first command starts every container. Run `./gov.sh up` a second time if
you changed a version pin: the first run updates the container that applies
the model, the second lets it rebuild the site.

`gov.sh up` rebuilds the configuration from the restored settings and secrets:
the old certificate, the old AI API key, the old encryption key. It also takes
the setup wizard off port 80.

### 6.6 Carry over version pins

The old site model may pin some services to a specific version, for example
because support moved one to a newer release. The new image does not know
about those pins, and a service that falls back to an older version can lose
settings. For example, uploads larger than 1 MB then fail. Compare the pins:

```bash
python3 - /home/tladmin/upgrade/zookeeper.json <<'PY'
import base64, json, sys
model = base64.b64decode(json.load(open(sys.argv[1]))["/library/Site/model.yaml"]).decode()
lines = model.splitlines()
for i, l in enumerate(lines):
    if l.strip().startswith("version:"):
        print(lines[i - 1].strip(), l.strip())
PY
```

This lists the service and version lines of the old model. Find the same
services in the new model, in the Library under `/Site/model.yaml`. If the old
model pinned a service to a version and the new one does not, or pins an older
one, bring the old pin over. Sign in as `admin`, edit `/Site/model.yaml` in the Library,
then run `cd /opt/site && ./gov.sh up` twice. If no service has a version
line in the old model, there is nothing to do. With the newest image this is
rare: its own versions are usually at least as new as the old VM's.

## Step 7 - Verify, then retire the old VM

Check each of these on the new VM:

- `docker ps` shows the containers up, none restarting.
- The Step 1 counts match (`fs.files` may be slightly lower).
- Large uploads still work. This prints a number greater than 0:

  ```bash
  docker exec nginx-1 nginx -T 2>/dev/null | grep -c client_max_body_size
  ```

- `https://<address>` opens without a new certificate warning (unless the old
  VM had one too), and you can sign in with the old `admin` password and as a
  regular user.
- An old conversation opens, a sandbox starts, and the agent can still read a
  fact from its memory.

When all of these pass, delete the archive from the machine that held it and
from `/home/tladmin/upgrade` on the new VM. Then delete the old VM and its disk,
and any snapshot you took.

If a check fails and you cannot fix it, shut the new VM down and start the old
one. Contact [support@aramira.ai](mailto:support@aramira.ai) with what you saw.

## Notes

- **The new VM has a new hostname inside**, for example `aramira-vm` where the
  old image had `ai-vm`. That is expected; do not rename it. Nothing in the
  restored data depends on it.
- **Do not install backup tools from the old VM** on the new one. Some early
  images carried an `ai-backup` package; it is obsolete.
