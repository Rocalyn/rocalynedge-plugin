---
name: build-the-relationship
description: Take a Rocalyn Edge lead to the agent's next step - into their CRM, a follow-up written from what the caller actually asked, and the next move toward a showing, a listing or a house hunt.
---

# Build the relationship

Rocalyn Edge answered the call. Now the agent takes it from there. This skill turns each new caller into the agent's next step: the caller's story, the agent's CRM, a follow-up in the agent's own voice, and the move toward a showing, a listing appointment or a house hunt. You are the hub: you read from Edge, and with the agent's OK you carry the next step into the other tools they have connected.

## 1. Which leads

Ask whether they want this week's new callers or one person. For this week, call `list_calls` with `window_days` 7. For one person, find them with `list_contacts`. Skip wrong numbers, business or vendor calls, and calls where the caller left no way to reach them.

## 2. The caller's story

For each caller, call `list_calls` and `list_texts` with their phone number, and `get_call` for the notes of their latest call. Give a short brief:

- who they are, and how they found the agent
- every call, newest first, in a line each
- what the Edge AI Assistant told them, and what it said the agent would follow up on. Each of those is a promise to keep.
- any showing they asked for, and whether it was booked

## 3. Into their CRM

Ask where they keep their leads, then take the route that fits. Ask before adding anything anywhere.

- **HubSpot:** Rocalyn Edge's own HubSpot sync already adds the contact, a call note and, when the call earned one, a deal, within seconds of the call. Tell them, and don't copy it again. If they use HubSpot but haven't connected it to Edge, explain the sync from the "Connect your CRM (HubSpot)" help page.
- **A CRM connected to this chat as its own plugin or app:** offer to create or update the contact there with a short call note. Do it only after the agent says yes, and show what you will add first.
- **A CRM with no connection here:** give a ready-to-paste record for each caller: name, phone, email, lead source "Rocalyn Edge", what they wanted, and the next step.

## 4. The next business step

Choose it only from what the caller asked about the home and what they asked for:

- asked to see a home: confirm or arrange the showing
- asked about buying more broadly: offer to set up a search on the features they asked about
- sounds like they want to sell: a listing appointment
- anything else: a callback

Never infer anything about who the caller is. Edge's notes leave out protected-class details on purpose. Do not guess at them, and do not tailor anything to them.

## 5. The message

Write one message per person, in the agent's voice, as an email or a text, whichever the agent prefers. Base it on the call summary and notes. Answer what the caller asked, including the questions the Edge AI Assistant passed to the agent, and name the home and the next step. Keep it short and personal. No promotion, and no message to anyone about something they did not ask about.

## 6. Sending, only with the agent's OK

- **Email:** if the agent's email is connected to this chat, show each message, then send it or save it as a draft once the agent approves. One approval may cover a batch, but show every message in it first.
- **Text:** only through a texting tool the agent has connected, and only after the agent confirms the person agreed to texts from that number. Rocalyn Edge does not share texting consent records, so you cannot see whether someone asked not to be texted. Say that once, and suggest a call when the agent is unsure.
- If nothing is connected, leave the messages ready to copy.

Never send anything the agent has not seen and approved. Never send the same message to many people.

## 7. Close the loop

Where the CRM route allows it, offer a one-line note back on the contact, for example "Emailed Dec 16: confirmed Saturday showing at 614 Harborview Court."

Then mention, once, that the agent can let callers who ask for them reach their phone during the call. Explain it from the "Let callers reach you live" help page if they want it.

## Rules

- Rocalyn Edge is read-only from here. You cannot change anything in the Edge account.
- Never guess account details. Call a tool.
- End with a short "Next steps" list per caller: what to do, in which app, with the details. The agent may carry it out by hand, or hand it to another tool they use.
