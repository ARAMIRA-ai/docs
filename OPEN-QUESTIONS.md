# Open questions (internal)

Facts the inputs leave open. Each is also marked in the pages with an HTML
comment `<!-- TODO: ... -->`; `grep -rn TODO docs/` lists them.

## Open

1. **Adding disk capacity** to a running ARAMIRA.ai VM: procedure to be written
   later (placeholder in `install/index.md`).
2. **Network list** (`reference/network.md`) is taken from the LogMan.io
   networking page: confirm it applies to ARAMIRA.ai as-is, and NTP servers.
   Proxy support is planned for the future (docs say not supported yet).
3. **Assigning a role**: docs say "in Auth & Roles"; exact steps/screenshot
   would help.
   SMTP (outgoing email) configuration how-to: to be written later.
4. **How-tos for `/Site/`** in the Library: access URL, certificate (planned).
5. **Image facts per release**: fixed VHD, 62 GiB, legacy BIOS, Ubuntu 26.04;
   version number / file name to quote.
6. **Self-service download page** URL, once the website and online docs exist.
7. **Azure guide** (`install/azure.md`, drafted from Azure docs, untested):
   has the image been booted on Azure (Hyper-V drivers, NIC naming vs the
   netplan `en*` match, no Azure agent)?
8. **`tladmin` password rules** (minimum length, complexity), to check later.

- **Use case: Build a static website** (added 16 Dec 2026). New use-case example
  based on the new static-site-builder skill (`~/Workspace/aramira/skills/static-site-builder/`).
  Ales to supply details later: the prompt, what ARAMIRA.ai produces, how the result
  is delivered/hosted. Then add `docs/use-cases/build-static-website.md`, a row in
  `docs/use-cases/index.md` and a nav entry.

- **Tenants and other admin functions** (added 18 Dec 2026): document how to add a
  new tenant, assign users to it, and the other admin functions (Auth & Roles,
  Maintenance). Needs a separate session with Ales (screenshots later).
- **Screenshots**: none from ai1-vm for now; Ales will organise a dedicated session.

## From the source-code review (2026-12-18)

The answered QUESTIONS-FOR-SOURCE-REVIEW.md (sections A-F) is folded into the
pages. Still open, needs a live install or sources outside the reviewed repos:

- **infra.md target** (Ales 18 Dec, verified in demo tenant): Save -> personal layer, then item ... > Promote -> tenant layer. Documented with a screenshot. Product: library_write (agent) cannot write to tenant yet.
- **ai-admin resources** (Ales 18 Dec): missing Library access in the shipped ai-admin role is a bug, to be fixed in the product. Docs assume ai-admin sees the Library.
- **API key dialog vs /Site/ rule.** Connect AI models is offered to ai:admin, but `/Site/*` writes need superuser. Does it work for a non-superuser ai-admin?
- **Network list.** Confirm no image in asab-maestro-library comes from Docker Hub (Docker Hub hosts removed from the page).
- **Not in the reviewed code:** TLS certificate install, SMTP, disk grow procedure, NTP/DNS defaults, Maintenance screen, restricted-sandbox egress allowlist, Goal and Compact in user terms.
- **Security notes for the product team (not for public docs; Ales confirmed 18 Dec):** REST API checks tenant only, not ai:access/ai:admin; download signature not bound to a path; share housekeeping runs `.housekeeping/script.sh` from share storage; share dirs mode 0777; sandbox SSH has StrictHostKeyChecking off.
- **Tenants and admin functions:** section G of the questions file is still unanswered.

## Answered (2026-12-14)

- Download link and instructions go out by email during the beta, later
  self-service on the website. SUPERSEDED (Ales, 24 Dec 2026): the link and
  checksum are in the "Get started" box of the portal; docs updated. The box is
  not live yet, so publish the docs change together with it. A SHA-256 checksum is always provided.
  Sampled-window checks removed from the docs.
- Minimum 2 vCPU, 4 GB RAM, 62 GiB disk (as shipped); recommended 4 vCPU, 8 GB RAM, 200 GB
  disk. AVX is required. Users are told to add disk capacity soon after
  going into use; the procedure will be documented later.
- Outbound: `ai.logman.io` (inference API), `pcr.teskalabs.com` and
  `docker.teskalabs.com` (containers), plus Azure for content. Details later. TCP/443 outbound, plus TCP/80 for Ubuntu updates.
- Download links are static and versioned (one link per image version); they
  do not expire. The self-service page comes with the website / online docs.
- Roles: `*/superuser` (admin, no limits, not for daily use), `*/ai-admin`
  (configure LLMs, invite users), `*/ai-user` (daily use). Tenants: `default`
  (use this) and `system` (internal). Typical user: `default/ai-user`.
- Support contact for docs and emails: support@aramira.ai (the API key
  dialog in the product still says support@teskalabs.com).
- The agent personality (SOUL) is user-specific; regular users see Get started
  with only the personality task.
- No SMTP out of the box, so reset links are sent manually; SMTP config will
  be documented later.
- Setup wizard has two screens: Initial setup (admin password, access URL),
  then Setup complete. Both documented with screenshots.
- The AI inference API key (for `ai.logman.io`) is sent in the welcome email.
  SUPERSEDED (Ales, 24 Dec 2026): the user creates the key on the portal's
  API keys page; no BagMan link. Docs updated.
- Wizard settings live in the Library under `/Site/`; how-tos will follow.
- `tladmin` is the OS user; its password is set on the console. `admin` is the
  ARAMIRA.ai (LogMan.io Microlink) user; its password is set in the wizard. The
  two are not connected.
- Clustering of ARAMIRA.ai VMs works technically but is not announced yet. Docs
  say one VM per network, and to contact us for more; no mention of
  clustering until the official announcement.
- All x86-64 hosts must be covered: VirtualBox guide now has GUI steps for
  Windows, macOS (Intel) and Linux, plus `VBoxManage`.

## Decisions taken while writing (please confirm)

- Home page product description drafted by Claude (Ales to review).
- Forensic image inspection from the inputs replaced by a table of image facts.
- Proxmox: commands run as root on the node; `--onboot 1`; download-and-import
  is Option A (simplest), streaming is Option B; `qm disk import`.
- VMs created with the recommended 4 vCPU / 8 GB, minimum noted.
- The "start with link down" step replaced by a warning about two ARAMIRA.ai VMs
  on one network; the rename recipe is left out.
- VirtualBox remote console uses RDP on port 3389 (Oracle Extension Pack).

## VM activation (2026-12-25)

- The portal now ties each ARAMIRA.ai key to one VM and activates the VM with a
  time-based code. The VM side (new Connect AI models dialog) is not in any
  released image yet; plan and texts:
  /mnt/project-files/portal/briefings/vm-hosted-model-access-briefing.md.
  Update first-run/setup.md (Connect AI models step, "Before you start") when an
  image with activation is released. The portal page title stays
  "ARAMIRA.ai keys"; only the menu label is "Keys".
