# Changelog

## 1.7.4, the Claude directory edition

The plugin is now called Playgama for Game Developers. Nothing else changes.

## 1.7.3, the Claude directory edition

The description and keywords name the games and engines developers search for. The directory refused 1.7.2 for a new
listed name, so the name stays as it was. From the full edition's 1.7.2:

- playgama-publish: before publishing for qualification or sending a catalog update, the agent offers to test the
  build itself in the QA Tool, and asks for permission to publish only after the results or an explicit skip.
- playgama-publish: QA links for play and performance checks on a phone, and several views of one QA session.
- playgama-bridge and playgama-publish: the Bridge startup log can be checked before an upload.
- playgama-publish: a content check that didn't pass waits for a new build; a game that doesn't meet the content
  requirements gets no free boost; a boost waiting for the content check may not start.

## 1.7.1, the Claude directory edition

The directory's text check refused 1.7.0 again, for addresses and for a step it read as an install step. Nothing the
skills do changes:

- No text in this edition names another of its files or a field of its description any more, and the description keeps
  only the plugin's home page, its privacy policy and the Playgama MCP server.
- playgama-bridge no longer spells out how the SDK comes into a game: the agent follows the SDK's getting-started page
  for the game's engine, read through the Playgama MCP server.

## 1.7.0, the Claude directory edition

The directory's text check refused 1.6.1 for commands and web addresses in the plugin's files. This edition says the
same things in words:

- playgama-publish names no commands: the agent packs the zip, serves the build for the QA Tool and uploads with the
  tools the machine already has, from the same rules. It names no addresses either.
- playgama-bridge points to the SDK's pages through the Playgama MCP server only, and leaves how the SDK comes into
  a game to the SDK's own getting-started page.
- The plugin's description covers Claude only, with no commands. What other coding agents read is left out of this
  edition; the main branch keeps it.

1.7.0 as on the main branch: the change touches neither the scripts nor playgama-game-video, which this edition leaves
out. The agent tells Playgama what Playgama lacks, with the Playgama MCP server's new `report_feedback` (server
1.14.0).

- playgama-bridge: before telling the developer that Bridge can't do something, the agent reads the SDK's page, since
  what it remembers of the SDK may be out of date. If Bridge really can't, it proposes the workaround and, in the same
  message, tells the developer in one line that it is sending Playgama feedback about the gap, and why.
- playgama-publish: the same when Playgama has no way to do a step, gets it wrong or makes it needlessly hard, and the
  agent works around it or can't finish. Not for a step only a human takes by design, such as submitting to
  moderation, nor for the developer's code or other services.
- Either skill sends the report right away, without waiting for a reply, and only if the server offers
  `report_feedback`. If the developer declines, the agent doesn't send that report again; if they say not to send
  reports, it sends none. Either way it carries on with the task.

## 1.6.1, the Claude directory edition

1.6.1 as on the main branch: neither change touches the scripts or playgama-game-video, which this edition leaves
out. A game that meets its qualification targets goes to review on its own, and a boost waiting for the content check
isn't polled.

- playgama-publish, the catalog: the Playgama server sends a game that meets its qualification targets to review by
  itself, unless the developer chose Don't move to catalog on its card in the console. The agent reads that choice as
  `verdictHandoverOff` in `get_qualification_state` and says which applies; it can't change it. Meeting the targets is
  not a place in the catalog: moderation decides. Otherwise the developer submits in the console, as before.
- playgama-publish, qualification traffic: a run with `awaitingScreening: true` starts by itself after the game's
  content check. The agent tells the developer and doesn't poll it.

## 1.6.0, the Claude directory edition

1.6.0 without the scripts and without playgama-game-video, as in the 1.5.1 edition below. Qualification instead of the
sandbox, and screenshots and a trailer from the agent.

- The Playgama MCP server renamed its sandbox tools (server 1.13.0): `publish_sandbox` is now `publish_for_qualification`,
  `get_sandbox_state` is `get_qualification_state`, `get_sandbox_share` is `get_qualification_share`,
  `get_sandbox_traffic` is `get_qualification_traffic`, `start_sandbox_traffic` is `start_qualification_traffic`, and the
  launch path's step `sandbox` is `qualification`. playgama-publish names the new tools, and its section 7 is "Publish
  for qualification". The server still accepts the former names; if a client still lists them, the skill says they are
  the same tools.
- playgama-bridge: publishing for qualification takes Bridge 2.2.0 or newer. The catalog descriptions for Claude Code and
  Codex and the plugin's description say qualification instead of the sandbox.
- playgama-publish offers screenshots and a short horizontal trailer after the covers: the launch path has an optional
  media step, and each file goes through `start_media_upload`, an upload and `confirm_media_upload`. The developer may
  skip them, and the step never holds the path. With no video skill in this edition, the agent takes the screenshots
  from the running game as for the covers, and records a trailer only when the developer asks.
- Screenshots reach the catalog with an update or a submit sent after their upload, each once, at the end of the game's
  gallery. The trailer reaches it only with a submit that a moderator publishes, up to 100 MiB, and only while the
  catalog game shows no video.
- One picture is left in this edition: the listing icon, in the place the directory reads it from by default. The
  directory refused 1.6.0 for "images or fonts that can't be checked". The main branch keeps both pictures as they were.

## 1.5.1, the Claude directory edition

The `claude-directory` branch, which Anthropic's Claude directory follows. Since about 2026-11-05 the directory takes
files other than text, JSON and images only from organizations it has verified, and it refused 1.5.1 for the skills'
scripts. This edition is 1.5.1 without them:

- playgama-publish has no scripts. The agent checks the build's files, packs the zip, serves the build for the QA Tool
  and makes the covers with the tools already on the developer's machine, from the same rules.
- The video skill, playgama-game-video, isn't in it: it is made of scripts. It stays in the main branch and in
  Playgama/gamedev-skills.

## Earlier versions

1.5.1 and earlier shipped the scripts and the video skill, which this edition leaves out. Their changes are in the
changelog on the main branch.
