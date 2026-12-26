# Open questions (internal)

What the docs still need from Ales or the product. Pages mark the same gaps
with `<!-- TODO: ... -->` comments, which the build strips; `grep -rn TODO docs/`
lists them. Updated 25 Dec 2026.

## Waiting for a product change

- **VM activation.** The portal ties each ARAMIRA.ai key to one VM and
  activates the VM with a time-based code. No released image has the new
  Connect AI models dialog yet. When one does, update `first-run/setup.md`
  (Before you start, Connect AI models step). The portal page is titled
  "ARAMIRA.ai keys"; the menu label is "Keys".
- **Inference host name.** `ai.logman.io` gets the public alias
  `via.aramira.ai`. Once it works, change `install/index.md` and
  `reference/network.md`. Existing installs keep the old name.
- **Portal on www.** The portal lives only on nwww until Ales approves it. The
  preprod build rewrites portal links and the logo link to nwww; do not merge
  the portal-first pages into the `production` branch before approval.
- **ai-admin and the Library.** The shipped `*/ai-admin` role lacks
  `asab:library:access` (a bug, Ales 18 Dec). The docs assume ai-admin sees
  the Library.
- **Agent writes to the tenant layer.** `library_write` cannot write to the
  tenant target yet, so the agent's edits to infra.md land on the personal
  layer and need Promote.
- **Connect AI models vs `/Site/`.** The dialog is offered to `ai:admin`, but
  `/Site/*` writes need superuser. Does it work for an ai-admin who is not a
  superuser?

## Pages and how-tos still to write

- **Upgrade to a new image** (`reference/upgrade.md`, written 26 Dec 2026
  from Ales's runbook, still a draft). Missing: the ZooKeeper export and import
  commands for a stock VM (Steps 2.4 and 6.4).
- **Create your own skill** (queued by Ales 25 Dec 2026): a user or admin
  writes a new skill for the agent. Needs from Ales: where skills live in the
  Library and the files a skill needs (with a minimal example), who may create
  one (role, Library layer), how the agent picks up a new or changed skill,
  and how to test it.
- **Tenants and admin functions**: add a tenant, give a user access to a
  second tenant and switch tenants, and what the other screens under
  Auth & Roles and Maintenance do. Needs a session with Ales.
  `guide/maintenance.md` stays a draft until then.
- **Change the access URL after setup** (`/Site/` in the Library).
- **Install a trusted TLS certificate.**
- **Configure SMTP** so ARAMIRA.ai can send password reset emails.
- **Use case: build a static website** with the static-site-builder skill.
  Ales to supply the prompt, the result and how it is delivered.
- **Screenshots**: Library and other pages, in the `demo` tenant on ai1-vm,
  in a session with Ales.

## Facts to confirm

- **Image facts per release** (fixed VHD, 62 GiB, legacy BIOS, Ubuntu 26.04):
  confirm for each image, or move them to a per-release table.
- **Network list** (`reference/network.md`): no image comes from Docker Hub;
  NTP and DNS defaults and whether DHCP-provided servers are used.
- **Azure guide**: not yet booted on Azure (NIC naming against the netplan
  `en*` match).
- **QEMU/KVM**: the explicit `mac=` in the start script is not in the tested
  runbook.
- **Restricted sandboxes**: what the restricted mode allows by default.
- **Conversations**: one sentence each on Goal and Compact.
- **UniFi use case**: whether SWORP is a console or a switch in the real
  example.
- **API keys for target systems**: the upload flow and the GitHub file name;
  is a UI for credentials planned?
- **Support address in the product**: the API key dialog still says
  support@teskalabs.com; the docs use support@aramira.ai.

## Decisions taken while writing (Ales to confirm)

- Home page product description drafted by Claude.
- Proxmox: commands run as root on the node; `--onboot 1`; download-and-import
  is option A, streaming is option B; `qm disk import`.
- VMs are created with the recommended 4 vCPU / 8 GB; the minimum is noted.
- No rename recipe for the guest; a warning about two ARAMIRA.ai VMs on one
  network instead.
- VirtualBox remote console uses RDP on port 3389 (Oracle Extension Pack).
