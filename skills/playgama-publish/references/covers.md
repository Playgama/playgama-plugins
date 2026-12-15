# Covers from the game itself

Qualification and moderation both need all three: square 800x800, portrait 1080x1920, landscape 1920x1080, PNG or JPEG,
exactly those pixels, 10 MB at most. Make them from the game: screenshots of real play, never generated art or another
game's pictures. Take the screenshots with a headless browser while the game runs. A portrait cover cut from a wide
shot loses a lot, so take a second screenshot in a tall window if the game supports it.

```bash
node scripts/covers.mjs --shot shots/wide.png --portrait shots/tall.png --title "Coin Town" \
  --font <the game's title font> --out covers
```

Run it from a folder where the npm package puppeteer is installed, with the screenshot paths given from that folder:
the script looks for puppeteer beside itself and in the folder it runs from. With puppeteer-core instead, set `CHROME`
to a Chrome or Chromium binary, e.g. `CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`. Leave out
`--font` when the game uses a system font.

It fills each frame with the screenshot (`--focus 0.5,0.4` chooses what to keep), puts the title on it in the game's own
font, at the bottom, or at the top with `--title-at top` when the player or the action sits at the bottom, and prints
the cover slot, format and `contentSize` for each file.

Show the developer the covers before uploading. Then, for each one: `start_cover_upload`, PUT the file,
`confirm_cover_upload`. A new cover replaces the one in its slot.
