---
name: weekly-call-recap
description: Recap a Rocalyn Edge agent's calls for the week and put their callbacks in order, most urgent first.
---

# Weekly call recap

Give the agent their week on one screen, with the callbacks in the order they should make them.

## 1. Read the week

Call `list_calls` with `window_days` 7, and `get_call_analytics` with `window_days` 7.

## 2. The callbacks, in order

Leave out wrong numbers, business or vendor calls, and test calls. Then list the rest in this order:

1. showings a caller asked for that were not booked
2. messages left for the agent
3. questions the Edge AI Assistant passed to the agent to answer
4. everyone else who asked about a listing

For each, one line: the caller's name (or number), which home, what they asked for, and the next step. Use `get_call` for the notes when a line needs more. If Edge tagged the call as serious, you may say "Edge rated this caller serious: high". Make no other judgment of a caller.

## 3. The week at a glance

Two or three lines from the analytics: how many calls, the busiest listings, how callers said they found the agent, and showings booked.

## 4. Next

Offer to carry any caller forward with the `build-the-relationship` skill, or to write a seller update for a listing with the `seller-update` skill.

## Rules

- Rocalyn Edge is read-only from here.
- Never guess account details. Call a tool.
- End with a short "Next steps" list.
