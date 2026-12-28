# Changelog

## 0.3.0, the Claude directory edition

- The skill reads Playgama Ad's live documentation through the server's `get_ad_docs` tool. Its own copies for the
  Playgama Ad SDK and Prebid.js are gone.
- Before the user signs in, Claude proposes the integration and prepares the places for the ads. It writes the ad code
  after the sign-in, from the documentation.
- Revenue is described the way the server reports it: by day and by placement, for Ad SDK sites, up to the last day
  counted.

## 0.2.0, the Claude directory edition

The first version for Anthropic's Claude directory. It does what Playgama's full edition does:

- The skill carries its own reference for the Playgama Ad SDK and for the `playgama` bidder in Prebid.js, so the agent
  reads no outside pages to integrate the ads.
- The skill names no web addresses or email addresses. The plugin's description covers Claude only.
- Consent and storage settings of a Prebid.js site are explained to the user, who decides on them.
