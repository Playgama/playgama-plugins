# Updating a game live in the catalog

An update of a game already live in Playgama's catalog can skip moderation: every catalog player gets the new build,
and no moderator checks it first.

1. `get_submission_state` with the `archiveId` and `reviewType: AUTO` says whether the update would be refused and why;
   fix that first.
2. Ask the developer once, naming the game, the build and that every catalog player gets it with no moderator
   checking it, and **go on only on their explicit yes to this update**.
3. `send_playgama_catalog_update` takes the build and a required `updateNote`, written as for qualification, and
   answers a `releaseId`. Follow the PLAYGAMA publication with that `releaseId` in `get_publications` until it is PUBLISHED.
   FAILED means players keep the previous build: tell the developer.

What the catalog takes from the form with an update, and what it leaves out, is in the tool's own description.
Do not name a trailer or videos in the `updateNote`: an update without moderation does not carry them, and an update
for them alone changes nothing players see.
