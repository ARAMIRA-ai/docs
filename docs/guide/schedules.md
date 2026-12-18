---
title: Schedules
description: Let the agent do work later or repeatedly, with scheduled tasks.
---

# Schedules

Menu: **AI > Schedules**

A scheduled task gives the agent instructions to carry out later, once or
repeatedly, for example *"Every weekday at 9:00, check the disk space on all
hosts in infra.md and summarize anything above 80 %."* Every user with the
`ai-user` role can use schedules.

## Two ways to schedule

- **Ask the agent in a conversation**, for example *"Remind me in 30 minutes
  to check the backup"* or *"Check this again tomorrow at 8:00"*. The agent
  creates the task and it runs in the same conversation. The agent can create
  one-off tasks and a fixed number of repeats, but not endless repeating
  tasks, and at most 5 runs per conversation.
- **Create it yourself** in **AI > Schedules**. Only here can you create a
  task that repeats without end.

## Create a scheduled task

1. Go to **AI > Schedules** (the page is called **Scheduled Tasks**) and click
   **New Scheduled Task**.
2. Optionally enter a **Title**.
3. Choose the **Schedule**:

    | Option | Example | Runs |
    |---|---|---|
    | In a number of minutes | `60` | Once, 60 minutes from now |
    | At a specific date and time | `2027-01-15 08:00` | Once, at that time |
    | Recurring (crontab) | `0 9 * * 1-5` | Every weekday at 9:00, until you cancel it |
    | Repeat a fixed number of times | 4 times, every 30 minutes | 4 times |

    Crontab has five fields: minute, hour, day of month, month, day of week.

4. Check the **Timezone**. It is set to your browser's time zone; use names
   such as `Europe/Prague`.
5. Optionally choose the **Model**, **Tools** and **Skills** for the task.
6. Write the **Instructions**: the prompt the agent receives each time the
   task runs.
7. Click **Create**.

Tasks start within about a minute of their time.

## Where the results go

Each run adds the instructions as a new message to the task's conversation,
and the agent answers there. A task created in **AI > Schedules** gets its
own conversation on its first run. Open the conversation to read the results.

ARAMIRA.ai does not send results by email or chat yet.

## Change or cancel a task

Click a task in the list to see its status, next and last run, and its
conversation. While a task is **Scheduled** you can edit it and click
**Save**. Click **Cancel job** to stop it.

## Good to know

- **Visible to the whole organisation.** Every user with `ai-user` sees all
  scheduled tasks and can change or cancel them.
- **Tasks survive a restart** of the VM. A task that was due while the VM was
  down runs as soon as it is back.
- **Finished tasks disappear** from the list two days after their last run.
  The conversation with the results stays.
