---
name: connect-calendar
description: Walk a Rocalyn Edge agent through connecting their Google or Microsoft calendar so their Edge AI Assistant can book showings into it during calls.
---

# Connect your calendar

With a calendar connected, the agent's Edge AI Assistant offers callers only times the agent is actually free, and puts the showing straight into the agent's calendar.

## 1. Check where they are

Call `get_schedule`. It shows whether a calendar is connected, whether it needs attention, and whether the Edge AI Assistant is set to book appointments.

- **Connected and booking:** say so, with how many showings it booked in the last 30 days, then help them check their hours and booking rules (step 3).
- **Connected but needs attention:** read the help page's "If the connection stops working" section and walk them through reconnecting.
- **Connected but not booking:** the last step below is the one left.
- **Not connected:** start at step 2.

## 2. Connect

Read "Connect your calendar" with `get_help_article` (find it with `search_help`, "connect your calendar") and walk them through its quick answer, one step at a time:

1. Connect Google or Microsoft, and approve on the provider's own page.
2. Choose which calendars block their time, and where new appointments go.
3. Set weekly hours and booking rules on the Schedule page, then look at Review.
4. Set their Edge AI Assistant's scheduling to book through the calendar.

## 3. The things people miss

Say these plainly, from the help page:

- A new all-day event such as "Vacation" is usually marked Free, and Free time does not block bookings. Set it to Busy or Out of office.
- A brokerage-managed Microsoft 365 account may need the brokerage to approve the connection first.
- The caller hears the day and time read back. No calendar invitation goes to the caller.

## 4. Check it worked

Call `get_schedule` again, and tell them whether the calendar now shows as connected and set to book. Suggest a test call from the portal to hear a booking end to end.

## Rules

- Every step comes from the Rocalyn Edge help pages. Never describe a screen from memory.
- This connection is read-only. You cannot connect anything for them. Say where in the portal each step happens.
- The calendar provider's sign-in and consent screens are the agent's to complete.
- End with a short "Next steps" list.
