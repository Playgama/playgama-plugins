# Changelog

## Unreleased

- playgama-publish and playgama-bridge: follow the archive check's retry instructions on NOT_CHECKED,
  even if the check did not detect Bridge.
- playgama-publish, in a chat app: when the upload can't leave the sandbox, the agent gives the developer the files and
  the link to the game's form, asks them to press Save Changes and leaves the form alone until they have. Needs the
  server with `consoleUrl`.

## 1.7.2

The plugin is listed as "Playgama for Game Developers", and its description and keywords name the games and engines
developers search for (HTML5 and web games, Godot, Unity WebGL, Phaser and others). Its technical name stays
`playgama-developer-cabinet`, so installs keep working.

- playgama-bridge and playgama-publish: explain how to check Bridge startup before uploading a build.

- playgama-publish: offer a headless QA link for mobile play and performance checks on local and uploaded builds.

- playgama-publish: a content check that didn't pass (`contentCheck: LOAD_FAILED` in `get_qualification_state`, a
  reviewer couldn't get to gameplay in the live build) — the agent checks the build in the QA Tool, helps fix it and
  publishes a new one; a boost waiting for the check waits for that build. Needs the server with `contentCheck`.
- playgama-publish, qualification traffic: a boost waiting for the content check no longer surely starts after it.
  The check can leave the game without free traffic; then the run ends FAILED and the bonus comes back. The agent
  tells the developer the boost may not start.
- playgama-publish: a game that doesn't meet the content requirements (`contentCheck: BAD_CONTENT_QUALITY` in
  `get_qualification_state`) — the agent relays `contentCheckMessage`, offers no free boost and doesn't answer it with
  a new build. Needs the server with `contentCheckMessage`.

## 1.7.0

The agent tells Playgama what Playgama lacks, with the Playgama MCP server's new `report_feedback` (server 1.14.0).

- playgama-bridge: before telling the developer that Bridge can't do something, the agent reads the SDK's page, since
  what it remembers of the SDK may be out of date. If Bridge really can't, it proposes the workaround and, in the same
  message, tells the developer in one line that it is sending Playgama feedback about the gap, and why.
- playgama-publish: the same when Playgama has no way to do a step, gets it wrong or makes it needlessly hard, and the
  agent works around it or can't finish. Not for a step only a human takes by design, such as submitting to
  moderation, nor for the developer's code or other services.
- Either skill sends the report right away, without waiting for a reply, and only if the server offers
  `report_feedback`. If the developer declines, the agent doesn't send that report again; if they say not to send
  reports, it sends none. Either way it carries on with the task.

## 1.6.1

A game that meets its qualification targets goes to review on its own, and a boost waiting for the content check isn't
polled.

- playgama-publish, the catalog: the Playgama server sends a game that meets its qualification targets to review by
  itself, unless the developer chose Don't move to catalog on its card in the console. The agent reads that choice as
  `verdictHandoverOff` in `get_qualification_state` and says which applies; it can't change it. Meeting the targets is
  not a place in the catalog: moderation decides. Otherwise the developer submits in the console, as before.
- playgama-publish, qualification traffic: a run with `awaitingScreening: true` starts by itself after the game's
  content check. The agent tells the developer and doesn't poll it.

## 1.6.0

Qualification instead of the sandbox, and screenshots and a trailer from the agent.

- The Playgama MCP server renamed its sandbox tools (server 1.13.0): `publish_sandbox` is now `publish_for_qualification`,
  `get_sandbox_state` is `get_qualification_state`, `get_sandbox_share` is `get_qualification_share`,
  `get_sandbox_traffic` is `get_qualification_traffic`, `start_sandbox_traffic` is `start_qualification_traffic`, and the
  launch path's step `sandbox` is `qualification`. playgama-publish names the new tools, and its section 7 is "Publish
  for qualification". The server still accepts the former names; if a client still lists them, the skill says they are
  the same tools.
- playgama-bridge and `precheck.mjs`: publishing for qualification takes Bridge 2.2.0 or newer. playgama-game-video's
  example of an agent's steps calls `publish_for_qualification`. The catalog descriptions for Claude Code and Codex and
  the README say qualification instead of the sandbox.
- playgama-publish offers screenshots and a short horizontal trailer after the covers: the launch path has an optional
  media step, and each file goes through `start_media_upload`, an upload and `confirm_media_upload`. The developer may
  skip them, and the step never holds the path.
- Screenshots reach the catalog with an update or a submit sent after their upload, each once, at the end of the game's
  gallery. The trailer reaches it only with a submit that a moderator publishes, up to 100 MiB, and only while the
  catalog game shows no video.

## 1.5.1

No `.mcp.json` any more: Antigravity's strict check flags that file, and its plugin directory takes no warnings.

- Claude Code reads the Playgama MCP server from `.claude-plugin/plugin.json` (`mcpServers`), Codex from
  `codex-mcp.json` (`.codex-plugin/plugin.json` names it) and Antigravity from `mcp_config.json`. The server, its address
  and its name `playgama` are the same in all three.

## 1.5.0

Google Antigravity.

- The plugin installs in Antigravity with its own manifest, `.antigravity-plugin/plugin.json` (name, logo, suggested
  prompts), and `mcp_config.json`, the file Antigravity reads the Playgama MCP server from. Claude Code and Codex keep
  reading `.mcp.json`.
- In Antigravity the plugin is named `playgama`. Antigravity names a tool `mcp_<plugin>_<server>_<tool>` and drops any
  name longer than 64 characters: under `playgama-developer-cabinet` it dropped six of the 37 tools, the game analytics
  among them. Claude Code, Codex and OpenAI keep `playgama-developer-cabinet`.
- `assets/logo-antigravity.png` is the same logo with the transparent margin Antigravity asks for.
- Signing in from Antigravity works since the Playgama server accepts its callback (2026-11-06). The README and
  playgama-publish say how to sign in there, and which `agent` and `model` Antigravity with Gemini Flash is.

## 1.4.7

From Anthropic's Software Directory Policy, which doesn't let software extract data from Claude's chat history (1.G).

- The video skill no longer sends the agent to read its stored chats. It asks the developer for the prompts and moments
  they want to show.

## 1.4.6

From the portal's expanded report on 1.4.5.

- The video skill's Windows draft voice sets its three variables one by one instead of copying the whole environment for
  its script.
- `precheck.mjs` no longer spells the wiki's address, and its search for Bridge storage calls no longer reads like a shell
  pipe.
- The maintainers' tools (the OpenAI build and the rename script) left this repository. They named the manifest, which
  names the listing's icon, and the portal held the plugin for that chain.
- The video skill's `.gitignore` no longer mentions voice keys.

## 1.4.5

From the checks in Anthropic's submission portal, and the skill changes merged since 1.4.4.

- The video skill here no longer calls paid text-to-speech services or reads their keys: the directory holds any version
  that reads a credential from the user's machine. It makes a free draft voice with the system's own speech and lays
  out any takes saved under its names, such as the developer's recordings. The same skill in Playgama/gamedev-skills
  still calls those services.
- The video template's placeholder fonts are no longer in the plugin. `new-video.mjs` downloads them from jsDelivr with
  GSAP, each at an exact version and checked by hash.
- `new-video.mjs` no longer installs puppeteer and `doctor.mjs` no longer runs HyperFrames' own check. Both print the
  command instead, so nothing is downloaded and run without the developer seeing it. Every printed command pins its
  version.
- The Windows draft voice is a readable script in the skill, `draft-voice.ps1`, instead of a command built in code. It
  needs PowerShell to allow local scripts (execution policy RemoteSigned).
- playgama-publish describes the upload and the puppeteer install in words instead of command lines.
- The video skill's README shows its logo with Markdown image syntax, and its templates name no bundled picture.
- playgama-publish and playgama-bridge, from PRs merged after 1.4.4 without a version bump, which this one delivers:
  publications followed through `get_publications`, categories through `get_game_categories` before the sandbox, updates
  of a live catalog game through `send_playgama_catalog_update`, one or two public posts for the share bonus, the
  numbered game requirements, the SDK's required steps and `get_game_guides`.

## 1.4.4

From an audit of the skills against the live Playgama tools.

- playgama-publish follows a sandbox publication the way `publish_sandbox` now describes it: `get_publications`,
  read after its `retryAfterSeconds`, until PUBLISHED or FAILED, and a FAILED one is told to the developer. It also
  presents a free traffic boost without a dollar amount, as the traffic tools ask.
- `serve.mjs` sends a folder asked for without its closing slash on to the slash, so that page's relative paths load.

## 1.4.3

From the checks in Anthropic's submission portal.

- The plugin's listing carries an icon and its links: documentation, support, privacy policy and terms (`icon`,
  `documentationUrl`, `supportUrl`, `privacyPolicyUrl`, `termsOfServiceUrl`). The portal had warned that the
  privacy policy URL was missing.
- playgama-publish serves the build for the QA Tool with its own `scripts/serve.mjs` instead of a package it downloaded
  and ran. It serves on 127.0.0.1 only, moves to the next port when one is busy, sends
  pre-compressed `.br` and `.gz` files with their encoding, and `--isolate` adds the cross-origin isolation headers
  that a threaded export needs.
- TRADEMARKS.md and NOTICE describe the logo files, the sting and the fonts in words instead of file paths, and the
  Codex manifest no longer points at the logo picture. The portal held the plugin for files that name a bundled
  picture or font.
- The video skill's Windows draft voice creates its speech synthesizer with `::new()`.

## 1.4.2

- Codex now reads the plugin from its own manifest format, in the `.codex-plugin` folder, instead of the Agent Plugins
  manifest at the root. For a plugin in the Agent Plugins format, Codex shows only as many MCP
  tools as fit in 8,000 bytes each and 64,000 bytes in all. Playgama's 33 tools take about 227,000, so Codex hid five
  of them: `update_application_form`, `start_cover_upload`, `start_sandbox_traffic`, `replace_in_app_products` and
  `update_leaderboard`. Without the form and the covers a game couldn't reach its sandbox. In its own format Codex
  shows all 33.

## 1.4.1

From a full test run, in which an agent with only this plugin made a game, uploaded it and published its sandbox.

- playgama-publish names the fixed values `create_application` takes: `js` for a game without an engine,
  `claude-code` and `claude-opus`, and `modelId`. The test's first call failed on a free-text engine.
- It says that `get_launch_steps` answers once the game exists, so the game is found or created first.
- `covers.mjs --title-at top` puts the title at the top, off the player when the action sits at the bottom.
- The skill says where to run `covers.mjs`: in the folder where puppeteer is installed, with `CHROME` set for
  puppeteer-core. It also says `--font` is only for a game with a font of its own.
- playgama-bridge spells the engine the way `get_bridge_sdk_docs` does (`Plain JS`). The tool ignores an unknown name
  without an error.

## 1.4.0

Named and described like Playgama's plugin in OpenAI's directory, so both catalogs show "Playgama for Developers"
and the plugin has one name everywhere: `playgama-developer-cabinet` in Claude Code, ChatGPT and Codex alike. That
name is the OpenAI plugin's id, which a new version can't change. Its MCP server is called `playgama`, as in the OpenAI
plugin; this folder's marketplace is `playgama-plugins`. The texts say developer console, the English word for the
cabinet. The version follows the OpenAI plugin, whose 1.4.0 adds these same three skills. The README opens with the
listing's own words.

## 0.1.1: test build

- The video skill's sting preview is an animated WebP picture instead of an MP4, and its bundled pictures are named
  in plain text, as the plugin directories ask.
- playgama-publish no longer depends on the MCP server's name: the OpenAI plugin calls it `playgama`.
- A maintainers' tool builds the next version of Playgama's OpenAI plugin from its live ZIP plus these skills.
- The README says how to keep the plugin updated in Claude Code.

## 0.1.0: test build

The first build of Playgama's plugin for AI coding agents, under placeholder names.

- Connects the Playgama MCP server (`playgama-developer-console`) in Claude Code (`.mcp.json`) and in clients that
  read the Agent Plugins format, Codex among them.
- `playgama-publish`: the way from a project to a playable sandbox link, with three scripts: `precheck.mjs` checks a
  build against the game checklist, `pack.mjs` makes the zip and prints its exact size, `covers.mjs` renders the three
  covers from screenshots of the game.
- `playgama-bridge`: integrating the Bridge SDK in any engine from the live documentation.
- `playgama-game-video`: the video skill as released in Playgama/gamedev-skills 1.1.0.
