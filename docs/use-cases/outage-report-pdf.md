---
title: Write an outage report as a PDF
description: Turn an investigation in ARAMIRA.ai into a report you can send to management or a customer.
---

# Write an outage report as a PDF

## The prompt

An example prompt, at the end of a conversation in which you investigated an
outage:

```text
Write this up as an outage report for the management: what happened, the
impact, the cause, what we did and what we will do to prevent it. Give me a
PDF.
```

## Why it is useful

After an outage, the investigation is done but the report is still to write.
ARAMIRA.ai already has everything in the conversation: the timeline, the
evidence and the fix. It turns that into a clear document in a minute, and
you only review it.

## What a good answer covers

### 1. Use what is already known

The agent builds the report from the conversation: the alert, the times, the
commands and their output, the cause and the fix. Where something is missing,
for example the business impact, it asks you instead of guessing.

### 2. Structure

A typical outage report:

1. **Summary** in three sentences.
2. **Timeline**: detection, response, recovery, with times and time zone.
3. **Impact**: which services and users, and for how long.
4. **Root cause**, in plain language for a non-technical reader.
5. **What we did** to restore the service.
6. **Actions** to prevent it happening again, with owners and dates.

### 3. Deliver the file

The agent writes the report in Markdown and converts it to PDF in its
sandbox, and gives you the file to download. Ask for Word (`.docx`) instead if
you want to edit it, or for a short slide deck for a meeting.

<!-- TODO: Assumptions to confirm with Ales before publishing:
  - The example prompt is a draft by Claude; replace it with a real one.
  - Skills: convert-markdown-to-pdf, docx, pptx. Confirm how the user gets the
    file: download from the conversation's sandbox or artifacts?
  - Ideally replace this sketch with a real (redacted) answer from ARAMIRA.ai.
-->
