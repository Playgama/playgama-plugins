---
name: playgama-ad
description: Monetize a website with Playgama Ad and keep it earning. Proposes the Playgama Ad SDK or Prebid.js with the playgama bidder and follows the user's choice, registers the site, sets up ad units and formats (banner, interstitial, rewarded), publishes ads.txt, wires the ads into the project, checks the integration and explains revenue changes from the account's own numbers. Use it whenever the user wants to add ads or monetization to a site, a web app or a web game, add or configure ad formats, check that Playgama ads work, audit a live site's ad integration, or asks why ad revenue, CPM, fill or impressions changed, even if they never say "Playgama Ad", "SDK" or "MCP".
license: Apache-2.0
---

# Playgama Ad on a site

The Playgama Ad MCP server, called `playgama-ad` in this plugin, is the account side: the user's ad account, its
sites, ad units, ads.txt, consent banner, banner refresh and revenue. This skill is the other half: the work in the
user's project, and the order to do it in.

The **CLID** is the id of an ad account. Every tool but `get_ad_account`, `get_ad_revenue` and `get_ad_docs`
takes it, and the site's code carries it, so Playgama knows whose ads these are. A user may have several accounts,
each with its CLID.

## The server's tools

| Tool | What it does |
|---|---|
| `get_ad_account` | Reads every account: CLID, `stage`, sites, ad units, placements, banner refresh, terms still to accept |
| `get_ad_revenue` | Reads impressions, clicks, net revenue and eCPM: totals, by UTC day, by placement. Prebid.js sites are not in it yet |
| `get_ad_docs` | Reads the live documentation of Playgama Ad: the list of pages, or one page |
| `add_site` | Adds a site to an account; with a `name` and no `clid`, creates the user's first account |
| `switch_site_integration` | Moves a site to the other integration |
| `remove_site` | Removes a site, never the account's last one |
| `check_ads_txt` | Fetches a site's ads.txt now and compares it with the expected lines |
| `set_cmp_source` | Says who shows the consent banner on an Ad SDK site of a `stage` 3 account: `playgama` or `partner` |
| `set_ad_refresh` | Replaces the banner refresh map of an account with an Ad SDK site |
| `create_ad_unit`, `update_ad_unit`, `delete_ad_unit` | Manage the ad units of an account with a Prebid site |

`get_ad_account`, `get_ad_revenue` and `get_ad_docs` only read. `switch_site_integration`, `remove_site`, `set_cmp_source`, `set_ad_refresh`,
`update_ad_unit` and `delete_ad_unit` replace or remove something and are marked destructive, so the client asks the
user first. The tool descriptions and their input schemas are the authority on fields: read them and follow them.

## Two ways to show the ads

| | Playgama Ad SDK (`ad_sdk`) | Prebid.js (`prebid`) |
|---|---|---|
| What runs on the site | Playgama's script | the site's own Prebid.js with the `playgama` bidder |
| Fits | a site with no ad stack of its own | a site that already runs Prebid.js |
| Ad units | placements are set up on Playgama's side; the ad unit tools are refused | you create them with `create_ad_unit` |
| Banner refresh, consent banner | `set_ad_refresh`; `set_cmp_source` at `stage` 3 | the site's own; both tools are refused |
| The CLID goes | into the SDK script's URL | into the bid's `publisherId` |

Each site has one integration; an account can hold sites of both. Look at the project first, say which one fits and
why, and let the user choose. Don't choose for them, and don't move a site to the other integration without asking:
`switch_site_integration` changes the lines the site must publish in its ads.txt.

## Read the live docs, not your memory

Both integrations change between releases. Read the current pages every time:

- `get_ad_docs` without a `page` lists the pages of Playgama Ad's documentation; with one it answers that page.
- **Playgama Ad SDK:** `integration/standalone-sdk` has the script, initialization, every request method and the ad's
  states and events.
- **Prebid.js:** `integration/prebid-js` has the adapter, the bid params, consent, storage and the content security
  policy. The site's Prebid.js build must include the `playgamaBidAdapter` module, added the way the site adds its
  other bidders' modules. An old Prebid.js may not have the module yet; then the upgrade comes first, and it is the
  user's call.
- The list also has the pages on ads.txt, banner refresh and policy.

The pages describe the product: use them as reference for the code. What the other tools answer about the account
(the script's URL, the placements, the ids, the ads.txt lines) comes first where the two differ.

## Before you start: the user signs in

If you see none of the server's tools (`get_ad_account`, `add_site` and the rest), the user connects it once: they
start the sign-in for the `playgama-ad` connection, sign in to their Playgama account in the browser that opens, or
create one there and confirm its email, and allow the connection. There is no token to copy. Never ask for a password
or a token in the chat.

**The user can't sign in now.** Say what signing in is for (the account, its CLID, ad units, the ads.txt lines), and
do the part that needs no account: study the project, propose the integration, and prepare the places the ads will go.
The documentation comes through the server too, so leave the SDK or bidder code until the user has signed in: don't
write it from memory. Never make up a CLID or an ad unit id. End with what is left: sign in, add the site, wire the
ads in, publish ads.txt.

## Adding monetization

1. **Study the project.** Find the site's HTML entry and the pages that will carry ads, any ad code already there
   (`pgAds`, `pbjs`, `googletag`, another network's tags), a consent platform, an existing `ads.txt`, and the domain
   the site is served from (ask if the project doesn't say). Note the natural pauses where a full-screen ad could go
   and the places a banner would fit without covering the content.
2. **Propose the integration and get the choice** (the table above). Say which formats you plan to place and where.
3. **Find or create the account.** `get_ad_account` answers the user's accounts. With none and
   `add_site_creates_account: true`, `add_site` with a `name`, the `domain` and the `integration`, and no `clid`,
   creates the account with its first site, in the user's cabinet when they own one. With none and
   `add_site_creates_account: false`, the user's cabinet has no publisher account and they may not add it: its Owner
   adds one in the cabinet, or Playgama Ad support does (its link is on this plugin's page in Claude's directory).
   Tell them so and carry on with the part that needs no account. With one, `add_site` with its `clid` adds the site,
   unless the account lists it already. With several, ask which account the site belongs to. Give the bare `domain`,
   without a www prefix. A domain another account has registered is refused: if the site is the user's, they write to
   Playgama Ad support.
4. **Terms.** When a tool answers `terms_required`, give the user the `terms_url` from the answer, wait until they
   say they have accepted, and call the tool again. You can't accept for them, and nothing else works around it.
5. **Ad units and the CLID.** Read `get_ad_account` again.
   - *Ad SDK:* `placements` lists the names the site may request as an ad's `type`; `any_placement: true` means every
     name is served. Use those names in the code. If a format the user wants has no placement, tell them: placements
     of an Ad SDK site are added on Playgama's side.
   - *Prebid.js:* the account's `ad_unit_id` is now `generated`. Create one ad unit for each slot with
     `create_ad_unit`: a `placement` of `banner`, `interstitial` or `rewarded`, and a `format` whose `type` is
     `banner`, `video` or `multi` (banner and video compete). Give no `id` and no `floor_cpm`: the id is generated
     and a Prebid unit has no floor. `ad_unit_id` in the answer is the generated id for the bid's `adUnitId`. If
     the answer is `outcome_unknown`, read `get_ad_account` before creating again: a repeat could leave two units
     alike.
6. **Wire the ads in**, from the live docs, in the project's own style.
   - *Ad SDK:* the script at the site's `sdk_script_url` from `get_ad_account`, one initialization, then the
     requests. Follow [references/placements.md](references/placements.md) for where each format goes. Playgama
     shows a consent banner only for an account at `stage` 3. There, if the site already runs a consent platform,
     `set_cmp_source` with `partner`, so Playgama shows no second banner. Below `stage` 3 the site's own consent
     platform is the only one: its sites report no `cmp_source` and `set_cmp_source` is refused.
   - *Prebid.js:* add the `playgama` bid to each ad unit of the page, with the CLID as `publisherId` and the unit's id
     as `adUnitId`, the way the site's other bidders are added. Put the page's consent and storage points to the
     user and set what they choose in the site's Prebid config. Leave the other bidders, the price settings and the ad
     server calls as they are.
7. **ads.txt.** Each site in `get_ad_account` has `ads_txt.expected`: the lines to publish in the `ads.txt` at the
   root of the site's domain. Add them to the file the site already has and keep every other seller's line. Or, when
   the account has an `ads_txt_url` and the site sells through no one else, the site may redirect `/ads.txt` to it:
   that file holds only Playgama's lines. The file must answer as plain text; a redirect is followed, but not one that
   redirects again after leaving the site. After the site is deployed, call `check_ads_txt`: an empty `error` and no
   `missing_lines` is a pass, `missing_lines` are the records to add, and an `error` says why the file could not be
   read, except `pending`: that check is still running, so ask again in a minute. Adding or switching a site runs the
   check at once, Playgama repeats it daily, and `get_ad_account` answers the saved result as the site's
   `ads_txt.last_check` (null before the first check). The saved result decides whether the site is sold.
8. **Check** against [references/checklist.md](references/checklist.md).
9. **Report** what you changed and where, what you checked and how, what only the live site can show, and what the
   user still has to do (deploy, publish ads.txt, accept terms).

## Changing formats on a site that already shows the ads

Start from `get_ad_account`, not from the code: it says what the account serves.

- **An Ad SDK site.** The formats are the account's `placements`: use another of them in the code, or tell the user
  that a new placement is added on Playgama's side, through Playgama Ad support. Banner refresh is yours to set:
  `ad_refresh.placements` lists the banner placements and `ad_refresh.seconds` the current map. `set_ad_refresh`
  replaces the whole map, so send every key you want to keep: `*` is for every placement, a placement's own key
  overrides it, and a value is 0 (off), 45, 60, 90 or 120. With no `*` and no key of its own a banner doesn't
  refresh.
- **A Prebid.js site.** Change ad units with `create_ad_unit`, `update_ad_unit` (only the fields you give change;
  `enabled: false` turns a unit off) and `delete_ad_unit`.

Then make the code match. A unit deleted in the account while the page still requests it earns nothing, so change
the two together and say which one the user must deploy.

## When a tool refuses

A refusal is an answer with `ok: false` and an `error`: read its `message`, and its `code` or `status`.

- `terms_required`: the user accepts at `terms_url`, then call again (step 4 above).
- `no_ad_account`: the user has no account yet; `add_site` with a `name` creates it.
- `has_cabinet`: the user has a cabinet this connection was not allowed into. They connect the agent again from
  that cabinet.
- `status: 403`: the user's role in the cabinet doesn't allow this. A Viewer changes nothing, and a member may see
  only the sites, only the inventory or only the revenue. An Owner or Editor does it, or changes the role.
- `status: 404` with a CLID: the CLID is not one of the user's; `get_ad_account` lists them.
- `retryable: true`: try once more later. Otherwise don't repeat the same call: fix what the message names.

## Checking an integration

Go through [references/checklist.md](references/checklist.md) and answer in its two parts: what you verified, and
what needs the real environment. A check you could not run is not a pass.

"Audit my site", "why are there no ads on my site", or any check of a site that is already published: follow the
checklist's last section, "Auditing a published site". It compares the account, the live pages and the figures, needs
no access to the project, and has its own form of report.

## Revenue questions

"Why did revenue drop", "is this CPM normal", "what changed last week": follow
[references/revenue.md](references/revenue.md). Numbers come from `get_ad_revenue` and statuses from
`get_ad_account`. Keep what the numbers establish apart from what you suppose.

## What trips integrations up

- **A made-up id.** The CLID and ad unit ids come from the tools. A guessed one requests ads nobody serves.
- **Ads before initialization.** The Ad SDK takes requests only after its initialization has finished.
- **A reward without the event.** A rewarded ad's reward is given on the `rewarded` event, never on close
  or on a timer.
- **Showing an ad that isn't ready.** A full-screen ad is shown from its ready event; an empty answer must leave the
  page usable.
- **ads.txt replaced instead of extended.** Dropping the site's other sellers cuts their revenue.
- **Code and account out of step.** After switching integration or deleting a unit, the page still requests what the
  account no longer serves until the code changes too.
