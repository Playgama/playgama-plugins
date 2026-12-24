# Changelog

## 0.3.0

The skill reads the documentation through the Playgama Ad MCP server.

- `get_ad_docs` lists the pages of the live documentation and reads one, for the Ad SDK and Prebid.js. The skill no
  longer sends the agent to external sites for it.
- Before the user signs in, the agent proposes the integration and prepares the places for the ads; it writes the ad
  code after the sign-in, from the documentation.

## 0.2.0

The skill audits a site that is already published, without access to its project.

- "Audit my site" or "why are there no ads on my site": the agent compares the account, the live pages and the
  figures, and reports what is broken and who fixes it, what works and what it could not verify. It clicks no ads and
  changes nothing without the user's agreement; only the ads.txt check result is saved.
- The skill no longer tells the agent to move a site from an older Ad SDK version to the current one.

## 0.1.0

The first version.

- The Playgama Ad MCP server, `playgama-ad`, at `https://ads.playgama.com/mcp`. Claude Code reads it from
  `.claude-plugin/plugin.json`, Codex from `codex-mcp.json` and Antigravity from `mcp_config.json`.
- The `playgama-ad` skill: the Playgama Ad SDK or Prebid.js by the user's choice, the site and its ad units, ads.txt,
  the integration checklist and the method for revenue questions.
