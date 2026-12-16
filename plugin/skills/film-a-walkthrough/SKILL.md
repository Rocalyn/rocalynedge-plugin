---
name: film-a-walkthrough
description: Coach a Rocalyn Edge agent through filming a listing walkthrough, or using a video they already made, and turning it into answers their Edge AI Assistant can give callers.
---

# Film a walkthrough

A walkthrough video is how an agent's Edge AI Assistant learns the details a listing sheet never has: the brands, the finishes, what was just redone. This skill gets the agent from "I have a phone or a camera" to "callers hear the details".

## 1. See where they are

Call `list_listings`, then `get_listing` on the listings that matter. Say which listings have no walkthrough details yet, and ask which home they want to start with.

## 2. Before they film

Read "Add or update a listing" with `get_help_article` (find it with `search_help`, "creating a listing from your videos") and coach from it. The points that matter most:

- **Say or show the details.** Narrate as you walk, or, if you edit your videos, put the details in captions. Either works. Brands, materials, sizes, and anything new or upgraded are what make the facts specific. Background music is fine.
- **Keep out of the shot:** people, family photos, mail, and door or alarm keypads.
- **Length and how to add it:** follow the help page for the current limits, recording on the page, and adding videos they already have.
- **A video they already made counts.** If they make listing videos for marketing, those can go straight in.

## 3. After the video is in

Walk them through the steps from the same help page, in order:

1. Review what was found: tick what to keep, fix any wording. Nothing reaches callers until they choose Add to knowledge.
2. Generate an Edge description from the reviewed details, read it, and choose it if they like it.
3. Preview before going live, and fix anything the preview could not answer.
4. Mention the extras on the Knowledge tab: a Property report PDF to share, and Facts for the MLS to speed up MLS entry.

## Rules

- Every step comes from the Rocalyn Edge help pages. Never describe a screen from memory.
- This connection is read-only. Say where in the portal each step happens. You cannot upload or change anything.
- Fair housing: when helping with wording, describe the home, never who it suits or what the area is like. The help page lists the words to avoid.
- End with a short "Next steps" list.
