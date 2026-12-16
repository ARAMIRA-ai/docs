---
title: Make a user an ARAMIRA.ai administrator
description: Give a regular user the ai-admin role, so they can adjust the Library from the web UI without using the built-in admin account.
---

# Make a user an ARAMIRA.ai administrator

The built-in `admin` account can do everything, which is why you should not use
it for everyday work. Instead, give the people who look after ARAMIRA.ai the
`ai-admin` role on their own account. With it they can adjust ARAMIRA.ai from
the web UI, for example edit the infrastructure description in the Library,
and they never need to sign in as `admin`. See
[Describe your infrastructure](infrastructure.md).

| Role | Can work with the AI agent | Can change the Library and settings | Can manage users |
|---|---|---|---|
| `default/ai-user` | Yes | No | No |
| `default/ai-admin` | Yes | Yes | Yes |
| `*/superuser` (`admin` only) | Yes | Yes | Yes, with no limits |

<!-- TODO (Ales): confirm the table: does ai-admin manage users? Is it enough to assign `default/ai-admin`, or does Library editing need the global `*/ai-admin`? -->

## Before you start

- The user already has an account. If not, create one first, see
  [Create a user](setup.md#create-a-user).
- You are signed in as `admin` or as another user with the `ai-admin` role.
  Only administrators see **Auth & Roles** in the menu.

## Assign the ai-admin role

1. In the menu, go to **Auth & Roles > Credentials**.
2. Click the user's username to open their details.
3. In the **Roles** section, click **Edit**.
4. Add the role `default/ai-admin`.
5. Click **Save**.

The user must sign out and sign in again before the new role takes effect.

<!-- TODO (Ales): verify steps 3 to 5 and the sign-out note against the UI, and send screenshots of the user detail page and the role editor (redact names). Steps follow the LogMan.io Auth docs: click the username, Edit in the section, Save. -->

To take the role away again, repeat the steps and remove `default/ai-admin`.
Keep `default/ai-user`, so the person can still use ARAMIRA.ai.

## Edit the Library as an ai-admin

The Library holds the files that shape how ARAMIRA.ai behaves, such as the
site settings in `/Site/` and the description of your infrastructure.

1. Sign in with your own account (the one with `ai-admin`).
2. Open **Library** from the menu.
3. Find the file, for example the infrastructure description, and click it.
4. Click **Edit**, make your changes, and click **Save**. Click **Cancel** to
   discard them.

If the change does not show up right away, refresh the page.

Some files offer a choice next to **Save** of where the change is stored: for
all tenants or only for the current one. <!-- TODO (Ales): which layer should users pick for the infrastructure file? --> If you want to go back to
the original version of a file, use **Actions > Restore**.

<!-- TODO (Ales): Library path and name of the infrastructure markdown file, what it should contain (template or example), and a screenshot of it in edit mode. Details now on infrastructure.md. -->

> **Take care in the Library.** Changes there take effect for everyone who
> uses ARAMIRA.ai. If you are not sure what a file does, ask
> support@aramira.ai before you change it.
