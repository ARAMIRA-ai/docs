# Questions for a source-code review: ARAMIRA.ai documentation gaps

## Instructions for the reviewer (LLM)

You have access to the source code of the product (LogMan.io Microlink, sold as
**ARAMIRA.ai**) and to its **AI library** (skills, prompts, the Library content
shipped with the product). We are writing end-user documentation for ARAMIRA.ai
and need facts that only the code can confirm.

For each question below:

1. Answer from the code and the shipped Library content only. Do not guess. If
   the code does not settle it, write **"Not determinable from code"** and say
   what is missing.
2. Cite where you found it: repository, file path and, if useful, function or
   line (for example `lmio-microlink/ai/memory/store.py: save_fact()`).
3. Keep each answer short and factual, written for a documentation writer, not a
   developer. Quote exact UI labels, Library paths, role and resource names, and
   file names exactly as they appear.
4. If you notice something important for users that no question covers (a
   feature, limit, or permission), add it under **Other findings** at the end.

Answer in the same Markdown file, directly below each question, after `**Answer:**`.

Context you can rely on (already confirmed):

- Roles: `*/superuser` (built-in `admin`), `*/ai-admin`, `*/ai-user`. Tenants:
  `default` (use) and `system` (internal).
- The Library holds site settings in `/Site/`. Each user's agent personality is
  `/AI/Soul/SOUL.md`; it holds personality only, "facts are kept separately".
- The Mission Control side menu: **AI** (Conversations, Sandboxes, Shares,
  Schedules), **Library**, **Maintenance**, **Auth & Roles**.
- Only `ai-admin` and `superuser` see the Library in the menu.
- Infrastructure knowledge goes into `infra.md` inside the **sysadmin** skill.
- No SMTP is configured out of the box.

---

## A. Memory and facts (highest priority)

**A1.** What kinds of memory does the agent keep between conversations
(personality, facts, conversation history, anything else)? Give each its
internal name.

**Answer:**

**A2.** How is a fact created? Automatically by the agent during a conversation,
only when the user asks ("remember that..."), or both? Which tool, skill or
prompt decides this? Does the agent tell the user, or ask for confirmation,
before storing a fact?

**Answer:**

**A3.** Where and in what format are facts stored (Library path, database,
file per fact, one file per user)? Give an example of a stored fact as it looks
on disk.

**Answer:**

**A4.** Scope and visibility: are facts per user, per tenant, or global? Can a
fact saved by one user appear in another user's conversation? Can an
`ai-admin` or `superuser` see or edit other users' facts?

**Answer:**

**A5.** How are facts used: loaded into every new conversation (system prompt),
retrieved when relevant (search/RAG), or on explicit request? Is there a limit
on the number or size of facts, and what happens when it is reached?

**Answer:**

**A6.** How does a user review, correct or delete facts: in a UI screen, in the
Library, or only by asking the agent ("forget X")? Exact click path or command.

**Answer:**

**A7.** Retention and privacy: are facts kept only inside the VM? Are they sent
to the AI inference service (`ai.logman.io`) only as part of a conversation's
context? Are they ever deleted automatically? Is there any guard against
storing secrets (passwords, keys) as facts?

**Answer:**

**A8.** How do facts relate to `SOUL.md` and to `infra.md`? When should a user
put information into `infra.md` rather than rely on facts?

**Answer:**

## B. Infrastructure description and access for the agent

**B1.** Exact Library path of the **sysadmin** skill and of `infra.md`. Does
`infra.md` exist out of the box (empty or with a template)? If there is a
template, paste it.

**Answer:**

**B2.** How does the agent use `infra.md` (always loaded, loaded when the
sysadmin skill is active, searched)? Any size limit?

**Answer:**

**B3.** SSH access: does ARAMIRA.ai have its own SSH key pair? Where is the
public key found (UI, Library path, file in the VM), or how is a key created or
imported? Which user does the agent connect as by default?

**Answer:**

**B4.** API keys and other credentials for target systems: where are they
stored (Library, a vault, environment), how are they protected, and how does
the agent refer to them? Which systems or APIs are supported today?

**Answer:**

**B5.** Are credentials ever allowed in `infra.md` or the Library? If yes, how
are they protected; if no, what enforces it?

**Answer:**

**B6.** Can the agent help write `infra.md` in a conversation (for example a
built-in prompt or skill that interviews the user, like the personality setup)?

**Answer:**

## C. Roles, users and the Library

**C1.** What exactly can `ai-admin` do compared with `ai-user` (list the
resources each role contains)? Can `ai-admin` manage users and assign roles?

**Answer:**

**C2.** Is `default/ai-admin` enough to see and edit the Library, or does it
require `*/ai-admin` (all tenants)?

**Answer:**

**C3.** Exact UI steps to assign a role to an existing user in **Auth & Roles**
(screen names, buttons). Does the user need to sign out and in again for a new
role to take effect?

**Answer:**

**C4.** Library layers: when saving a Library file, the UI may offer a choice of
layer (global vs tenant). Which layer should a user pick for `infra.md` and for
`/Site/` settings, and what is the difference in effect?

**Answer:**

**C5.** List the important Library paths a customer administrator may need to
know (beyond `/Site/` and `/AI/Soul/SOUL.md`), with one line each on what they
control.

**Answer:**

## D. Features in the AI menu

For each of **Conversations**, **Sandboxes**, **Shares**, **Schedules** and
**Maintenance**, answer:

- What it is for, in one or two sentences.
- Who can use it (`ai-user`, `ai-admin`, `superuser`).
- The main actions available (create, edit, delete, run...), with UI labels.
- Limits and anything a user should be careful about.

**D1. Conversations** (also: is there a way to rename, search, share or delete
a conversation? Is history kept forever?)

**Answer:**

**D2. Sandboxes** (what runs in a sandbox, isolation, network access, lifetime)

**Answer:**

**D3. Shares** (what is shared, with whom, links, expiry)

**Answer:**

**D4. Schedules** (what can be scheduled, how results are delivered, time zone)

**Answer:**

**D5. Maintenance** (which tasks, who sees it)

**Answer:**

## E. Setup, OS and platform

**E1.** `tladmin` OS password rules at first console sign-in (minimum length,
complexity), if any are enforced.

**Answer:**

**E2.** How to change the access URL after setup (which `/Site/` file and key,
and what must be restarted).

**Answer:**

**E3.** How to install a trusted TLS certificate (where to put it, which files,
what restarts).

**Answer:**

**E4.** How to configure SMTP so ARAMIRA.ai can send password reset emails.

**Answer:**

**E5.** Procedure to add disk capacity to a running ARAMIRA.ai VM after the
virtual disk is enlarged (partition/LVM/filesystem steps, any service to
restart). Which drives do "SSD data drive" and "HDD data drive" in the Data
storage panel map to?

**Answer:**

**E6.** Does the image contain Hyper-V/Azure drivers and work without the Azure
agent? How is the network interface matched in netplan (`en*`, `eth0`, by MAC)?

**Answer:**

**E7.** Default NTP servers, and whether DNS and NTP servers from DHCP are used.

**Answer:**

**E8.** Confirm the outbound host list in the product config (hosts and ports the
VM contacts), compared with this list: `ai.logman.io`, `docker.teskalabs.com`,
`pcr.teskalabs.com`, `rcr.teskalabs.com`, Docker Hub hosts,
`asabwebui.z16.web.core.windows.net`, `webappsreg(-secondary).z6.web.core.windows.net`,
`libsreg(-secondary).z6.web.core.windows.net`, `lmio.blob.core.windows.net`,
`archive.ubuntu.com`, `security.ubuntu.com`. Is an outbound HTTP proxy
configurable?

**Answer:**

## F. Use cases

**F1.** For investigating a pasted security event (for example a UniFi CEF
event), which data sources can the agent reach out of the box: only the pasted
text, ingested logs, vendor APIs? Can it search past events?

**Answer:**

**F2.** The new **static-site-builder** skill: what it does, how a user invokes
it, what it produces, and where the result ends up (download, Share, hosting).

**Answer:**

**F3.** Suggest 3 prompts that work well on a fresh installation with no data
sources connected, based on the skills that ship with the product.

**Answer:**

## G. Tenants and administration

**G1.** How does an administrator add a new tenant (UI path or command)? Who
may do it (`superuser` only?). What does a new tenant get by default (its own
`facts` share, Library layer, roles)?

**Answer:**

**G2.** How is an existing user given access to a second tenant, and how does a
user switch tenants (the tenant selector in the top bar)?

**Answer:**

**G3.** Which other admin functions exist under **Auth & Roles** and
**Maintenance** (sessions, resources, clients, backups, updates...)? One line
each on what they do and who should use them.

**Answer:**

---

## Other findings

