# Help and What's New

    python3 pages/build.py && python3 i18n/build.py

- `STAGE` in `content.py` is "basic" (one short Help page) or "full" (guides and
  What's New). Switch to "full" when 1.1.16 is live.
- These also write `sitemap.xml`, `robots.txt` and `llms.txt`. Change `UPDATED` in
  `content.py` when the text changes.
- The app links to `/help/` and `/<folder>/help/`. Don't move those addresses.
- English text: `content.py`. Look: `site.css`. Translations: `tr/<folder>.txt`.
- Button and setting names in the translations are the app's own (from its
  `Localizable.xcstrings`). If a label changes in the app, change it here too.
- Voice filing ("to the Groceries list") only works in English, so that example
  stays in English in every language.

## To review: screenshots in other languages

The pictures are in English on every page (decided December 2026, to save time),
and the translated guides say so under the pictures. Check the Cloudflare
analytics for these pages a month or two after they go live. If a language gets
real traffic on its `/<folder>/help/` pages, make its screenshots, starting with
the most visited guides, and remove the note for that language.

The translations have not been checked by native speakers.
