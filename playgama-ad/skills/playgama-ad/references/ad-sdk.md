# The Playgama Ad SDK

What a site needs to show ads through the Playgama Ad SDK. Written from Playgama's documentation of SDK v0.3 on
24 December 2026.

## Loading and initialization

- The page loads the script at the site's `sdk_script_url`, exactly as `get_ad_account` answers it. The CLID is already
  in that URL: don't build the URL yourself and don't change its version.
- The SDK is the global `window.pgAds`. Call `init()` once, before any request, and wait for its promise. Its one
  option, `gameId`, names the current game; `setGameId(id)` changes it later without a second `init()`.
- When the script may load after the site's own code, queue the start instead of polling for the global:

```js
window.pgAdsCallbacks = window.pgAdsCallbacks || [];
window.pgAdsCallbacks.push(async () => {
  await window.pgAds.init();
});
```

- `preload()` is only for a page that holds an iframe of its own origin in which the SDK is initialized: the parent
  page calls it before it adds the iframe. Every other page skips it.
- A site that still loads v0.2 passes the CLID to `init({ clid })` instead. Leave its version alone unless the user
  asks to change it.

## Requests

| Method | What it shows | What it takes |
|---|---|---|
| `requestOutOfPageAd(type)` | a full-screen ad | `interstitial_preroll`, `interstitial` or `rewarded` |
| `requestPageAd(options)` | a banner in an element | `el` (the element's id), `type` (a placement of the account), `sizes` (such as `[[300, 250], 'fluid']`), and optionally `refresh` in seconds |
| `requestVideoPageAd(options)` | a video in an element | `el` and `type`. The element needs a fixed width and height; no `sizes`, no `refresh` |
| `requestStickyBanner()` | a banner at the bottom of the page with its own close button | nothing. Playgama turns the placement on for each platform; the promise rejects where it is off |

Each returns a promise of an ad object with a `state`, `addEventListener(event, callback)` and, for a full-screen ad,
`show()`. The states are `loading`, `ready`, `showing`, `empty` and `closed`.

| Event | When |
|---|---|
| `ready` | the full-screen ad has loaded: call `show()` now. Before that `show()` throws |
| `rendered` | the ad is in the page |
| `viewable` | the ad is in view |
| `empty` | there is no ad this time |
| `rewarded` | a rewarded ad was watched to the end: give the reward here and nowhere else |
| `closed` | the ad was closed or has finished: resume the content |

A sticky banner's object also has `destroy()`. Asking for it again while it is there answers the same object, and an
`empty` on a refresh can leave the earlier ad in view.

## A rewarded ad, whole

```js
const ad = await window.pgAds.requestOutOfPageAd('rewarded');
ad.addEventListener('ready', () => {
  pauseContent();
  ad.show();
});
ad.addEventListener('rewarded', giveReward);
ad.addEventListener('closed', resumeContent);
ad.addEventListener('empty', showNoAdMessage);
```

An interstitial is the same without `rewarded`. A banner needs no `show()`: it renders into its element by itself.

## Automatic interstitials

Playgama can turn on a `web_interstitial` placement that the SDK shows by itself: on the first move to another page of
the site, on a return to the tab, or after a time without activity, at least two minutes apart. The top-level page
loads the SDK and calls `init()` once; the site requests nothing. The placement and its triggers are set by Playgama,
so the user asks Playgama Ad support for them.

## Banner refresh

The SDK refreshes banners itself, only while they are in view and the tab is active. Never add a timer, a loop of
requests or a slot reload of your own. Playgama recommends 60 to 90 seconds.
