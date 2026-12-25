---
title: Set up ARAMIRA.ai
description: The one-time setup wizard, first sign-in, connecting AI models and creating users.
---

# Set up ARAMIRA.ai

The address shown on the VM's console is used by two kinds of people, at two
different times: first the administrator, once, to set ARAMIRA.ai up, and then
every user, every day. Keep these apart. Do not share the address until setup
is finished.

| Phase | Who | Address | What happens |
|---|---|---|---|
| 1 | Administrator | `http://<address>/` | One-time setup wizard |
| 2 | Administrator | `https://<access URL>/` | Connect AI models, create users, set up the agent |
| 3 | Users | `https://<access URL>/` | Day-to-day use with their own accounts |

After phase 1, `http://<address>/` only redirects to `https://<access URL>/`.

## Before you start

- The VM is running and you have its address. See the guide for your
  platform: [VirtualBox](../install/virtualbox.md),
  [Proxmox VE](../install/proxmox.md), [QEMU/KVM](../install/qemu-kvm.md) or
  [Microsoft Azure](../install/azure.md).
- The address is stable, or will be made stable before users get it. ARAMIRA.ai
  records the address you set up with as its access URL. See
  [Network address and names](network-and-names.md).
- You have an ARAMIRA.ai key, which connects the VM to our hosted AI models.
  Create one on the **ARAMIRA.ai keys** page of the
  [ARAMIRA.ai portal](https://www.aramira.ai/portal/). The portal shows the key
  only once, so copy it and keep it safe until you paste it in. The hosted
  models may be used only inside ARAMIRA.ai.

Use a private (incognito) browser window for the wizard. See
[Why a private window](#why-a-private-window) below.

## Phase 1 - Run the setup wizard

Open `http://<address>/`. Note **http**, not https: the wizard is served over
plain HTTP because the VM has no usable certificate yet.

If you see an error or a blank page, ARAMIRA.ai is probably still starting. The
first boot takes several minutes. Wait and reload.

The wizard opens with the **Initial setup** screen:

![The Initial setup screen of the setup wizard](images/initial-setup.png)

Fill it in:

1. **Administrator password** and **Confirm password.** This is the password of
   **`admin`**, ARAMIRA.ai's administrator account, which you use to sign in from
   now on. It must be at least 8 characters long. The bar under the field shows
   how strong it is.
2. **Access URL.** The address at which everyone will open ARAMIRA.ai. It is
   prefilled with the VM's current IP address.
   - Enter a hostname or IP address that your users' browsers can resolve and
     reach. If ARAMIRA.ai has a DNS name, enter the full name, including the
     domain (for example `aramira.example.com`, not just `aramira`).
   - Do not type `https://`, it is added automatically. Do not add a path
     (such as `/aramira`).
   - The line under the field shows the resulting address, for example
     **Will be accessed at `https://10.17.175.249`**.

   ARAMIRA.ai uses this address for its links, redirects and certificate. If you
   plan to give ARAMIRA.ai a DNS name or a fixed address, set that up first (see
   [Network address and names](network-and-names.md)) and enter it here.
3. Click **Apply**.

> **Note:** `admin` is not the same account as `tladmin`, the operating system
> account you use on the VM console. Their passwords are set separately and are
> not linked. See [Console access](network-and-names.md#console-access).

After you click **Apply**, the wizard shows **Setup complete**:

![The Setup complete screen of the setup wizard](images/setup-complete.png)

The wizard takes you to `https://<access URL>` automatically after about 30
seconds, or click **Continue** to go there right away. If nothing happens, wait
a moment and click **Continue** again: the web server is restarting with its new
configuration.

### Accept the self-signed certificate

Out of the box, ARAMIRA.ai uses a self-signed certificate, so your browser warns
that the connection is not private or not secure. This is expected. The
connection is still encrypted; the browser only cannot confirm who issued the
certificate. Confirm that the address is your ARAMIRA.ai access URL, then allow
the connection.

In Chrome the warning looks like this, with the error code
`NET::ERR_CERT_AUTHORITY_INVALID`:

![Chrome's "Your connection is not private" warning for ARAMIRA.ai's self-signed certificate](images/certificate-warning-chrome.png)

Click **Advanced**, then the **Proceed to …** link. Other browsers work
similarly:

| Browser | Warning | What to click |
|---|---|---|
| Chrome, Edge | "Your connection is not private" | **Advanced**, then **Proceed to &lt;address&gt; (unsafe)** / **Continue to &lt;address&gt; (unsafe)** |
| Firefox | "Warning: Potential Security Risk Ahead" | **Advanced…**, then **Accept the Risk and Continue** |
| Safari | "This Connection Is Not Private" | **Show Details**, then **visit this website**, then **Visit Website** (macOS may ask for your password) |

Your users will see the same warning until a trusted certificate is installed.
See [Certificates](network-and-names.md#certificates).

### Sign in as admin

ARAMIRA.ai then shows its **Login** screen:

![ARAMIRA.ai's Login screen](images/login.png)

1. In **Username, email or phone**, enter `admin`.
2. Click **Enter**.
3. The screen now asks for the **Password**. Enter the password you set in
   the wizard and click **Enter**.

![ARAMIRA.ai's Login screen asking for the password](images/login-password.png)

If you typed the wrong user name, click **Start again**.

Everything the wizard sets, such as the access URL and the certificate, is
stored in ARAMIRA.ai's **Library**, in the `/Site/` folder, and can be changed there
later.

The wizard runs only once. From now on `http://<address>/` redirects to
`https://<access URL>/`.

## Phase 2 - Complete the Get started checklist

After signing in you are in **Mission Control**, ARAMIRA.ai's main screen. `admin`
has the `*/superuser` role, with no limits. Do not use it for everyday work:
create a personal account with the `default/ai-admin` role for yourself, and
keep `admin` for emergencies.

If you are not already signed in, open `https://<access URL>/` and sign in as
`admin`. If the browser warns about the certificate again,
[accept it](#accept-the-self-signed-certificate) as before.

The **Get started** panel lists three tasks. Do them in order: the second and
third become available once the first is done.

![Mission Control with the Get started checklist](images/mission-control-get-started.png)

1. **Connect AI models.** Click the row. In the **Connect AI models** dialog,
   paste the ARAMIRA.ai key you created in the portal into the **API key**
   field, and click **Save and continue**. Until you do, ARAMIRA.ai has no AI
   model to work with.

   ![The Connect AI models dialog](images/connect-ai-models.png)

   If you lost the key, create a new one on the **ARAMIRA.ai keys** page of
   the portal. If you need help, email
   [support@aramira.ai](mailto:support@aramira.ai).
2. **Create user(s).** Add the people who will sign in to ARAMIRA.ai. Until you do,
   nobody but `admin` can sign in. See [Create a user](#create-a-user) below.
3. **Set up the agent personality.** A short conversation in which you tell
   the agent who you are and how it should behave. See
   [Set up the agent personality](#set-up-the-agent-personality) below.

The counter in the panel's corner (for example **0 of 3 complete**) shows your
progress.


### Create a user

Create one account for each person, including one for yourself, so that you
do not need `admin` for everyday work.

1. Click **Create user(s)** in the Get started panel, or go to **Auth & Roles >
   Credentials** and create new credentials.
2. Fill in **Create new credentials**:
   - **Username** (required): only lower-case letters, numbers, dash and
     underscore, for example `jdoe`.
   - **Email** and **Phone** (optional). The user can sign in with any of
     the three.
3. Click **Create credentials**.

![The Create new credentials form](images/create-credentials.png)

ARAMIRA.ai confirms with **User created successfully** and shows a password reset
link for the new user:

![User created successfully, with the password reset link](images/user-created.png)

4. Click **Copy** and send the link to the user yourself, for example by email
   or chat. Out of the box ARAMIRA.ai cannot send email, because no outgoing mail
   server (SMTP) is configured. The user opens the link, chooses their own
   password, and can then sign in at the access URL.
5. Click **Continue**.

The link lets whoever has it set the user's password, so send it only to that
user.

6. **Give the user a role**, so they can use ARAMIRA.ai. For most people that is
   `default/ai-user`. Roles are assigned in the **Auth & Roles** section of the
   menu, which only administrators see. See [Roles and tenants](#roles-and-tenants)
   and, for the click path, [Make a user an ARAMIRA.ai administrator](ai-admin.md#assign-the-ai-admin-role).

<!-- TODO: link the SMTP configuration how-to once it exists. -->

### Roles and tenants

A **tenant** is a separate space in ARAMIRA.ai. Two tenants exist from the start:

| Tenant | Use |
|---|---|
| `default` | The shared space where your team works. Use this one. |
| `system` | Internal tenant for management and administration. Do not use it for everyday work. |

A **role** decides what a user can do. A role is written as `tenant/role`;
`*/` means the role applies in every tenant.

| Role | Who it is for | What it allows |
|---|---|---|
| `*/superuser` | The built-in `admin` account | Everything, with no limits. Not recommended for everyday work. |
| `*/ai-admin` | ARAMIRA.ai administrators | Configure the AI models, invite and manage users, and use ARAMIRA.ai |
| `*/ai-user` | Everyone else | Work with the AI agent in day-to-day use |

Assign roles for the `default` tenant: `default/ai-user` for a regular user,
`default/ai-admin` for someone who also administers ARAMIRA.ai.

The **Data storage** panel on the same screen shows how full ARAMIRA.ai's disks are.
Watch it, and add disk capacity before it runs low (see the
[requirements](../install/index.md#virtual-machine)).

### Set up the agent personality

Click **Set up the agent personality** in the Get started panel. ARAMIRA.ai opens a
conversation with the AI agent, which explains the process and then interviews
you:

![The agent personality conversation](images/agent-personality.png)

The conversation takes 5 to 8 short rounds of one to three questions each:

| Phase | What the agent asks about |
|---|---|
| 1. Hello | Your preferred language |
| 2. You | Your name and role, what to call the agent, whether it should act as an assistant or a partner, your time zone |
| 3. Personality | Communication style, whether it should push back, how much autonomy it gets |
| 4. Depth | How it should handle its own mistakes, what you are working toward, hard limits |

Answer in your own words. At the end the agent shows you the draft of its
personality file. Correct anything you like; only after you confirm does it save
the file to your Library as `/AI/Soul/SOUL.md`. The new personality takes effect
from the next conversation.

The file holds personality only: tone, traits and how the agent behaves. Facts
the agent should remember are kept separately. The file is always written in
English, whatever language you use in the conversation; your preferred
language is recorded inside it.

The personality is personal: it applies only to the user who set it up. Each
user can set up their own agent personality in the same way, and run the
conversation again later to change it.

Regular users see the **Get started** panel too, with just one task: **Set
up the agent personality**. Tell your users to do it after their first sign-in.

## Phase 3 - Hand over to users

Give users the access URL, `https://<access URL>/`, and their password reset
link. After they set their password and sign in, they set up their own agent
personality from the Get started panel.

Then continue with [First steps with ARAMIRA.ai](first-steps.md).

## Why a private window

Once a browser has visited `https://<address>/`, it may remember to use HTTPS for
that address for a long time and silently turn every `http://` link into
`https://`. That browser can then never reach the setup wizard. A private
window, or a browser that has not visited the address before, avoids this.

## Check from the command line

From a machine on the users' network, not from the hypervisor host:

```bash
curl -sS  -o /dev/null -w "http  %{http_code} -> %{redirect_url}\n" "http://<address>/"
curl -skS -o /dev/null -w "https %{http_code}\n"                   "https://<address>/"
```

Before setup, `http` answers `200` with the wizard. After setup, `http` answers
with a redirect to `https`, and `https` answers `200`.

If this works on the hypervisor host but not from another machine, the VM is on
a network that only the host can reach. Move it to a bridged network.
