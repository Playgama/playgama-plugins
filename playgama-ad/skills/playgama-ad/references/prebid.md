# The playgama bidder in Prebid.js

What a site's own Prebid.js needs to sell to Playgama. Written from Prebid's page about the bidder on 24 December 2026.

- **The adapter.** The site's Prebid.js build must include the `playgamaBidAdapter` module, added the way the site adds
  its other bidders' modules. An old Prebid.js may not have the module yet; then the upgrade comes first, and it is
  the user's call.
- **The bid.** Add one `playgama` bid to each ad unit that should sell to Playgama:

```js
{
  bidder: 'playgama',
  params: { publisherId: CLID, adUnitId: AD_UNIT_ID }
}
```

  `publisherId` is the account's CLID and `adUnitId` the unit's `ad_unit_id`, both from the tools. The optional `env`
  is for Playgama's own tests: leave it out.
- **Media types.** Banner and video, and an ad unit may offer both.
- **Consent in the EU.** Playgama has no vendor id in the IAB list yet, so where TCF applies Prebid's `tcfControl`
  module blocks the bidder by default. It runs there only when the site adds `playgama` to that module's
  `vendorExceptions`. This changes how the site treats consent, so explain it and let the user decide.
- **Storage.** The adapter keeps Playgama's user id in the first-party cookie `_pgid` for 90 days, only when the site
  allows it with `storageAllowed: true` in the `playgama` part of `pbjs.bidderSettings`. This too is the user's
  decision, and their privacy notice should say so.
- **Renderers.** Outstream video and interstitial bids are drawn by Playgama's own scripts, loaded when such a bid
  wins. A site with a content security policy has to allow them.
