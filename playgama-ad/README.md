# Playgama Ad

Monetize your site with [Playgama Ad](https://wiki.playgama.com/playgama-ad)
from your coding agent. The plugin connects the agent to the Playgama Ad MCP server, so it works with your ad account:
registers the site, sets up ad units, ads.txt and the consent banner, and reads the revenue. Its skill does the work in
your project: wires the ads in, checks the integration and explains revenue changes.

Try:

- "Add Playgama ads to this site."
- "Check that the Playgama ads on my site are set up correctly."
- "Audit the Playgama ads on example.com and tell me what to fix."
- "How did my Playgama ad revenue change last week?"

## What's inside

| Part | What it does |
|---|---|
| **Playgama Ad MCP server** (`playgama-ad`) | Your ad account: its CLID, sites and their integration, ad units, the ads.txt lines to publish and the check of them, consent banner source, banner refresh, and impressions, clicks and net revenue by day and by placement. It also reads Playgama Ad's live documentation |
| **playgama-ad** | Looks at the project, proposes the Playgama Ad SDK or Prebid.js with the `playgama` bidder and follows your choice, registers the site, wires the ads in from the live documentation, checks the integration against a checklist, audits a published site, and reads revenue by a fixed method |

The server's tools:

| Tool | What it does | Changes the account |
|---|---|---|
| `get_ad_account` | Your accounts: CLID, level, sites, ad units, placements, banner refresh | no |
| `get_ad_revenue` | Impressions, clicks and net revenue: totals, by day, by placement | no |
| `get_ad_docs` | The live documentation of Playgama Ad: the list of pages, or one page | no |
| `add_site` | Adds a site; the first one creates your ad account | adds |
| `check_ads_txt` | Fetches a site's ads.txt and compares it with the expected lines | saves the result |
| `create_ad_unit` | Creates an ad unit for a Prebid.js site | adds |
| `switch_site_integration` | Moves a site between the Ad SDK and Prebid.js | replaces |
| `remove_site` | Removes a site, never the last one | removes |
| `set_cmp_source` | Who shows the consent banner on an Ad SDK site of a Level 3 account | replaces |
| `set_ad_refresh` | How often the banners of your Ad SDK sites refresh | replaces |
| `update_ad_unit`, `delete_ad_unit` | Edit or delete an ad unit of a Prebid.js site | replaces, removes |

## Install

**Claude Code:**

```
/plugin marketplace add Playgama/playgama-plugins
/plugin install playgama-ad@playgama-plugins
```

or for one session only, from a clone of this repository: `claude --plugin-dir /path/to/playgama-plugins/playgama-ad`.

**Codex:**

```bash
codex plugin marketplace add Playgama/playgama-plugins
codex plugin add playgama-ad@playgama-plugins
```

**Google Antigravity:** the manifest is in `.antigravity-plugin/` and the server in `mcp_config.json`.

**First use.** Sign in to Playgama once, in the browser that opens, and allow the connection: in Claude Code run
`/mcp` and choose `plugin:playgama-ad:playgama-ad`; in Codex run `codex mcp login playgama-ad`. No Playgama account
yet? Create one on the same page: after you confirm your email, the browser returns you to the connection. There is
no token to copy. A Playgama account without an ad account gets one when the agent adds its first site; in a cabinet
without a publisher account, its Owner gets one the same way. You can see and revoke connected agents at
[ads.playgama.com/agents](https://ads.playgama.com/agents).

## What it needs

- A Playgama account, or an email to create one with.
- A site you can change and deploy, and its domain: ads.txt is published there.

## What it runs and sends

- **The MCP server** at `https://ads.playgama.com/mcp` acts on your own ad account only, after you sign in. Through it
  the agent adds, switches and removes sites, creates, edits and deletes the ad units of Prebid.js sites, sets the
  consent banner source and banner refresh of Ad SDK sites, and asks Playgama to fetch a site's public ads.txt.
  Tools that replace or remove something are marked destructive, so your client asks first. The agent can do what
  your role in the cabinet allows: a Viewer's agent only reads.
- **Terms.** The agent can't accept an integration's terms: the tool answers a link, and you accept in the browser.
- **The skill** runs nothing of its own: it has no scripts and no hooks. It reads Playgama Ad's documentation
  through the MCP server and edits your project's files as any coding task does.

## Licence

The code and texts are licensed under the [Apache License 2.0](../LICENSE). The Playgama names and logos belong to
Playgama and are not covered by that licence: [TRADEMARKS.md](../TRADEMARKS.md) says how you may use them. Changes are
in [CHANGELOG.md](CHANGELOG.md).
