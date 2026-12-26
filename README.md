# Chhaya weds Jaydip

Wedding invitation website for Chhaya and Jaydip, 27 and 28 January 2027, Jalaram Mandir Party Plot, Harij, Gujarat.

## Versions

| Version | English | Gujarati |
| --- | --- | --- |
| Main (bride's side) | https://jbvadher.github.io/chhaya-weds-jaydip/ | https://jbvadher.github.io/chhaya-weds-jaydip/gu/ |
| Groom's side | https://jbvadher.github.io/chhaya-weds-jaydip/groom/ | https://jbvadher.github.io/chhaya-weds-jaydip/groom/gu/ |

Both versions are built from the same source, so a design or wording change made there reaches both. The groom's version differs only in text:

- Day 2 starts with Jaan Prasthan ("The groom's jaan sets off with music") instead of Jaan Aagman
- Breakfast on day 2 is at 7:30 AM instead of 7:00 AM
- The bride's family name is spelt Shindhav (Gujarati: શિંધવ) instead of Sendhav
- The couple cards show hometowns: Chhaya, Tuvad, now living in Surat; Jaydip, Bhupgadh, now living in Anand

Each version has its own share link and calendar files. Visitor counts in Umami list the two versions as separate pages. The blessing total under the button is shared: it counts blessings from both.

Bells hang along the top by default. Add `?top=lamps`, `?top=lights` or `?top=none` to any link to try another decoration.

## Counts

Visitor counts: https://jbvadher.github.io/chhaya-weds-jaydip/count opens the Umami dashboard (sign-in needed). The browser that opens it stops being counted, so your own visits don't add up. The counting code runs only on the live site. Taps on "Give your blessings" appear under Events as "Blessings (every tap)" and "Blessings (people)" (the first tap from each phone).

The total number of blessings also shows under the button for everyone. It is kept in a free public counter, Abacus (`chhaya-weds-jaydip/blessings` at abacus.jasoncameron.dev). Taps are sent only from the live site; if the counter can't be reached, the line hides.

## Editing and publishing

The pages are built from `source/`; edit there, not the built pages.

| File | What it holds |
| --- | --- |
| `source/site.html` | The page: design, English wording, schedule and script, shared by every version |
| `source/gu.py` | The Gujarati wording, applied to make each Gujarati page |
| `source/versions.py` | What differs in each version, such as the groom's text above |
| `source/build.py` | Builds every version: pages with their fonts built in, and calendar files |

To rebuild after an edit (needs Python 3 with `pip install fonttools brotli`, Node.js, and the fonts from `cd source && npm install`):

```
python3 source/build.py
```

The same source always builds the same files, so `git diff` after a build shows exactly what an edit changed. Each change is its own commit, so any earlier version can be looked at or restored from the history.

GitHub Pages publishes the site from the `gh-pages` branch. To update the live site, push to both branches: `git push origin main main:gh-pages`.

## Files

| File | What it is |
| --- | --- |
| `index.html`, `gu/index.html` | The main version, English and Gujarati, with fonts and graphics built in |
| `groom/index.html`, `groom/gu/index.html` | The groom's version, English and Gujarati |
| `song.mp3` | Background music, starts when a guest opens the invitation (shared by both versions) |
| `og-image.jpg`, `gu/og-image.jpg` | Preview images shown when a link is shared on WhatsApp (shared by both versions) |
| `chhaya-weds-jaydip.ics` in each page's folder | Calendar file with both wedding days, matching that page's schedule |
| `apple-touch-icon.png` | JC monogram icon used when the site is saved to a phone's home screen |
| `count/index.html` | Opens the visitor counts on Umami |
