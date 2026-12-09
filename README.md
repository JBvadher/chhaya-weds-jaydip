# Chhaya weds Jaydip

Wedding invitation website for Chhaya and Jaydip, 27 and 28 January 2027, Jalaram Mandir Party Plot, Harij, Gujarat.

- English: https://jbvadher.github.io/chhaya-weds-jaydip/
- Gujarati: https://jbvadher.github.io/chhaya-weds-jaydip/gu/

Bells hang along the top by default. Add `?top=lamps`, `?top=lights` or `?top=none` to either link to try another decoration.

Visitor counts: https://jbvadher.github.io/chhaya-weds-jaydip/count opens the Umami dashboard (sign-in needed). The browser that opens it stops being counted, so your own visits don't add up. The counting code runs only on the live site. Taps on "Give your blessings" appear under Events as "Blessings (every tap)" and "Blessings (people)" (the first tap from each phone).

The total number of blessings also shows under the button for everyone. It is kept in a free public counter, Abacus (`chhaya-weds-jaydip/blessings` at abacus.jasoncameron.dev). Taps are sent only from the live site; if the counter can't be reached, the line hides.

GitHub Pages publishes the site from the `gh-pages` branch. To update the live site, push to both branches: `git push origin main main:gh-pages`.

| File | What it is |
| --- | --- |
| `index.html` | The English site, with fonts and graphics built in |
| `gu/index.html` | The Gujarati site, same design |
| `song.mp3` | Background music, starts when a guest opens the invitation |
| `og-image.jpg`, `gu/og-image.jpg` | Preview images shown when a link is shared on WhatsApp |
| `chhaya-weds-jaydip.ics`, `gu/chhaya-weds-jaydip.ics` | Calendar files with both wedding days |
| `apple-touch-icon.png` | JC monogram icon used when the site is saved to a phone's home screen |
| `count/index.html` | Opens the visitor counts on Umami |
