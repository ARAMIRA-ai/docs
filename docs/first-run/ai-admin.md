---
title: Make a user an ARAMIRA.ai administrator
description: Give a regular user the ai-admin role, so they can look after ARAMIRA.ai without the built-in admin account.
---

# Make a user an ARAMIRA.ai administrator

The built-in `admin` account can do everything, which is why you should not use
it for everyday work. Instead, give the people who look after ARAMIRA.ai the
`ai-admin` role on their own account. With it they can connect AI models and
adjust ARAMIRA.ai from the Library, for example its skills, and they never
need to sign in as `admin`.

## What each role allows

| | `ai-user` | `ai-admin` | `superuser` (the `admin` account) |
|---|---|---|---|
| Use the AI menu: conversations, sandboxes, shares, schedules | Yes | Together with `ai-user` | Yes |
| Connect AI models and enter the ARAMIRA.ai key | No | Yes | Yes |
| See and edit skills in the Library | No | Yes | Yes |
| Change site settings in the Library (`/Site/`) | No | No | Yes |
| Create users and assign roles (**Auth & Roles**) | No | No | Yes |

Give an administrator **both** `ai-user` and `ai-admin`: `ai-user` opens the AI
menu, `ai-admin` adds the administration on top of it.

User management stays with `admin`. If someone else should create users and
assign roles, they need the user-management permissions of **Auth & Roles**;
ask support@aramira.ai before you hand those out.

<!-- TODO (Ales): confirm on a live install which resources the */ai-admin role actually has. The installer may create it with the authz:tenant/role resources (user management in the tenant) instead of only ai:admin. Update the table if so. -->

## Before you start

- The user already has an account. If not, create one first, see
  [Create a user](setup.md#create-a-user).
- You are signed in as `admin`. Only administrators see **Auth & Roles** in
  the menu.

## Assign the ai-admin role

1. In the menu, go to **Auth & Roles > Credentials**. You see the list of
   users.
2. Click the user's row to open their details.
3. In the **Roles** card, click **Edit**.
4. Open **Assign a new role**, and in **Select role to assign ...** choose
   `ai-admin`. Check that the user also has `ai-user`; add it the same way if
   not.
5. Click **Save**. The message *Roles updated successfully* confirms it.

The user does not need to sign out. They reload the page in the browser (F5),
and the new menu items, such as **Library**, appear.

To take the role away again, open the same **Roles** card, click **Edit**,
remove `ai-admin`, and click **Save**. Keep `ai-user`, so the person can still
use ARAMIRA.ai.

## What an ai-admin can change in the Library

<!-- TODO (product): shipped r.json lacks asab:library:access in */ai-admin; Ales 18 Dec: this is a bug to be fixed. Docs assume ai-admin sees the Library. -->

What you can change depends on the folder:

| Folder | Who can change it |
|---|---|
| `/AI/Skills/`, `/AI/Soul/` | `ai-admin` and `superuser` |
| `/Site/` (site and model settings) | Only `superuser` |
| Everything else under `/AI/` | Nobody from the web UI |

### Edit a Library file

1. Sign in with your own account.
2. Open **Library** from the menu.
3. Find the file and click it.
4. Click **Edit**, make your changes, and click **Save**. Click **Cancel** to
   discard them.

If the change does not show up right away, refresh the page. If you want to go
back to the original version of a file, click **...** next to it and choose **Restore**.

> **Your changes start as personal.** **Save** stores a change on your
> personal layer, which only you see. Files the whole team relies on, such as
> the description of your infrastructure, belong on the **tenant** layer:
> click **...** next to the file and choose **Promote**. See
> [Share infra.md with your team](infrastructure.md#share-inframd-with-your-team).

> **Take care in the Library.** The Library shapes how ARAMIRA.ai behaves.
> If you are not sure what a file does, ask support@aramira.ai before you
> change it.
