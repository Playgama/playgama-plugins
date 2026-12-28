# Playgama Ad

Monetize your own website or web game with [Playgama Ad](https://wiki.playgama.com/playgama-ad) from Claude. The plugin
connects Claude to the Playgama Ad MCP server, so it works with your ad account: it registers the site, sets up ad
units, ads.txt and the consent banner, and reads the revenue. Its skill does the work in your project: it adds the ads,
checks the integration and explains revenue changes.

The plugin is a tool for site owners. It shows no ads in Claude and promotes nothing: the ads appear only on your site,
where you decide to put them.

Try:

- "Add Playgama ads to this site."
- "Check that the Playgama ads on my site are set up correctly."
- "Audit the Playgama ads on example.com and tell me what to fix."
- "How did my Playgama ad revenue change last week?"

## What's inside

| Part | What it does |
|---|---|
| **Playgama Ad MCP server** | Your ad account: its sites and their integration, ad units, the ads.txt lines to publish and the check of them, the consent banner source, banner refresh, and impressions, clicks and net revenue of your Ad SDK sites by day and by placement. It also reads Playgama Ad's live documentation |
| **playgama-ad** | Looks at the project, proposes the Playgama Ad SDK or Prebid.js and follows your choice, registers the site, adds the ads, checks the integration against a checklist, audits a published site, and reads revenue by a fixed method |

The server's tools:

| Tool | What it does | Changes the account |
|---|---|---|
| `get_ad_account` | Your accounts: client id, level, sites, ad units, placements, banner refresh | no |
| `get_ad_revenue` | Impressions, clicks and net revenue of Ad SDK sites: totals, by day, by placement | no |
| `get_ad_docs` | The live documentation of Playgama Ad: the list of pages, or one page | no |
| `add_site` | Adds a site; the first one creates your ad account | adds |
| `check_ads_txt` | Fetches a site's ads.txt and compares it with the expected lines | saves the result |
| `create_ad_unit` | Creates an ad unit for a Prebid.js site | adds |
| `switch_site_integration` | Moves a site between the Ad SDK and Prebid.js | replaces |
| `remove_site` | Removes a site, never the last one | removes |
| `set_cmp_source` | Who shows the consent banner on an Ad SDK site of a Level 3 account | replaces |
| `set_ad_refresh` | How often the banners of your Ad SDK sites refresh | replaces |
| `update_ad_unit`, `delete_ad_unit` | Edit or delete an ad unit of a Prebid.js site | replaces, removes |

## First use

Add the plugin from Claude's plugin directory. The first time Claude uses a Playgama Ad tool, sign in to your Playgama
account in the browser that opens and allow the connection. No account yet? Create one on the same page. An account
without an ad account gets one when Claude adds its first site. You can see and end these connections at
[ads.playgama.com/agents](https://ads.playgama.com/agents).

## What it needs

- A Playgama account, or an email to create one with.
- A site you own, can change and deploy, and its domain: ads.txt is published there.

## What it runs and sends

- **The MCP server** at `https://ads.playgama.com/mcp` acts on your own ad account only, after you sign in. Through it
  Claude adds, switches and removes sites, creates, edits and deletes ad units, sets the consent banner source and
  banner refresh, and asks Playgama to fetch a site's public ads.txt. Tools that replace or remove something are marked
  destructive, so Claude asks first. Claude can do only what your role in the account allows.
- **Terms.** Claude can't accept an integration's terms: the tool answers a link, and you accept in the browser.
- **Money.** The plugin reads revenue figures. It buys nothing and moves no money.
- **On your machine** the skill brings no code of its own. Claude reads Playgama Ad's documentation through the server,
  edits your project's files, as in any coding task, and opens your site in a browser to check the ads.

## Support

[Contact Playgama Ad support](https://wiki.playgama.com/playgama-ad/resources/contact-and-support), or read the
[documentation](https://wiki.playgama.com/playgama-ad).

## Licence

The code and texts are licensed under the Apache License 2.0. The Playgama names and logos belong to Playgama and are
not covered by that licence.
