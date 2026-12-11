# Playgama for Developers

Publish and monetize web games on [Playgama](https://playgama.com) with Claude. The plugin connects Claude to the
Playgama MCP server, so it can take your game from a local build to a public link: create the game and fill in its
form, upload the build and covers, publish it for qualification at a playable link and bring its first players. Its
two skills cover the work on your machine around that: checking and packing the build, and integrating the Bridge SDK.

Try:

- "Publish this game to Playgama and give me a public link I can share."
- "Upload the new build of my game and tell me when the analysis is done."
- "Show the moderation comments on my game and fix the form."

This is the edition in Anthropic's Claude directory: the MCP server and two skills, with no scripts. The repository's
main branch adds the build scripts and a skill that makes a trailer of the game.

## What's inside

| Part | What it does |
|---|---|
| **Playgama MCP server** | Playgama's own tools: your games and their forms, build uploads and the build check, covers, publishing for qualification, sharing, traffic, leaderboards, in-app products, the QA Tool and your game's analytics |
| **playgama-publish** | Takes the game from your project to a playable link: checks the build against Playgama's game checklist, packs it, makes the three covers from the game itself, fills in the form, uploads, publishes and shares it |
| **playgama-bridge** | Integrates the Playgama Bridge SDK in any engine from Playgama's live documentation, with the steps every game must do |

## First use

Add the plugin from Claude's plugin directory. The first time Claude uses a Playgama tool, sign in to your Playgama
developer account in the browser that opens and allow the connection. You can see and end these connections at
[developer.playgama.com/mcp](https://developer.playgama.com/mcp).

## What it needs

- A Playgama developer account, and a game in a web build (anything that runs from an `index.html`).
- A zip tool and an HTTP client on your machine, as most systems have.
- For the covers, a headless browser Claude can drive.

## What it runs and sends

- **The MCP server** at `https://developer.playgama.com/api/mcp` acts on your own organization's games only, after you
  sign in. Through it Claude saves your game's form, uploads builds and covers, publishes the game for qualification
  and starts traffic campaigns. The skills tell it to ask you before anything public: publishing, starting traffic.
- **Uploads**: the build's zip and the covers go by HTTPS to the one-hour upload links the server gives.
- **On your machine** the skills bring no code of their own. Claude reads the build's files, packs the zip, serves the
  build on this computer only for the QA Tool and takes the covers' screenshots in a local headless browser, telling
  you what it runs.

## Licence

The code and texts are licensed under the [Apache License 2.0](LICENSE). The Playgama and Playgama AI names and logos
belong to Playgama and are not covered by that licence: [TRADEMARKS.md](TRADEMARKS.md) says how you may use them.
[NOTICE](NOTICE) lists the copyright. Changes are in [CHANGELOG.md](CHANGELOG.md).
