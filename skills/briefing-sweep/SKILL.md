---
name: briefing-sweep
description: Sweep mail for a daily briefing by arrival time and open-item topic across every connected mailbox, so read mail is never missed. Use when preparing a morning briefing or checking whether anything arrived on a pending item.
---

# Briefing Sweep

The failure mode this skill prevents: a triage view that lists unread mail only. Anything the user already opened disappears from the sweep — including the message they were waiting for. Coverage is defined by arrival time and open items, never by read state.

## Sweep by arrival time, not by unread state

- Start each sweep from the time the last sweep ended and cover every message that arrived since then, read or unread.
- Never run an unfiltered triage as the sweep; that form lists unread mail only and hides messages the user already opened.
- For each open item the user is waiting on — an appeal, a renewal, a bill, a delivery — run a separate search by topic, sender, and date across the whole period, and read the newest match in full before reporting its status.
- Search every connected mailbox for the same period and topic. Name each account checked and any account that could not be checked.
- State the period the sweep covers in plain words, such as "messages that arrived since yesterday morning", and say when a search returned only part of the matches.

## Report what the sweep found

- Lead with items that need a reply or a decision and items whose status changed since the last sweep. Keep routine mail out of the lead.
- Treat a read message as still open until its outcome is confirmed. Being read is not being handled.
- When a pending item has no new message, say so plainly with the date of the last message found, instead of leaving the item out.
- Keep a short list of open items with their last known date, and search each one by topic at the next sweep instead of relying on unread mail to surface it.
- Drafting, replying, and sending belong to the general email workflow; this skill covers the completeness of the sweep itself.

## When a thread will not turn up

Try subject variants, the sender's other addresses, a wider date range, archived mail, and the other linked accounts — in that order — before reporting "nothing found".
