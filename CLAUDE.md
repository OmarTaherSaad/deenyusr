# CLAUDE.md

Static trilingual (simple Fusha Arabic, Egyptian Arabic, English) site for deenyusr.com: simple Islamic guides for youth. No backend.

## Rules for this repo

- Never edit generated files by hand: `public/index.html`, `public/en.html`, `public/eg.html`, `public/404.html`, `public/sitemap.xml`, `public/assets/*`, `public/salah/**/*.html`, `public/wudu/*.html`, `public/siyam/*.html`, `public/ghusl/*.html`, `public/tayammum/*.html`. Run `python3 src/site/build.py` (builds every guide) and commit `src/` and `public/` together (CI rejects a stale `public/`).
- Navigation bar, footer, theme toggle and language switch are shared: `src/site/layout.py` (page map `PAGES`, UI strings `T`), `src/site/site.css`, `src/site/site.js`. A new page goes in `PAGES` with its Arabic, English and Egyptian URL so the language switch and the saved language (`localStorage.lang`) work on it. Home page content: `src/site/build.py`.
- Salah content: edit `src/salah/salah_source.html` and `src/salah/i18n/translations.json`. The source holds all 7 tabs; `src/salah/i18n/build.py` (`VIEWS`) splits them into the main guide (`/salah/`: steps, five prayers, adhkar) and `/salah/more/` (sahw, cases, jama'ah, rules). JS that touches a view's elements must sit behind `if(ON("view"))`, since each page drops the other page's sections. Old `#view` links redirect to the right page.
- Wudu guide: content for both languages, sources and school notes are in `src/wudu/build.py`; its poses are `src/wudu/poses.js` and its looping player `src/wudu/player.js`. It reuses the salah rig (`src/salah/figure/rig.js`), so check both guides after editing the rig.
- Ghusl guide: content and sources in `src/ghusl/build.py`. Text only, no figure: ghusl is done without clothes, so never draw the figure for it. It loads `src/wudu/build.py` as a module for its CSS and step cards.
- Tayammum guide: content and sources in `src/tayammum/build.py`. It loads `src/wudu/build.py` for its CSS, step cards and scripts; its animations (`strike`, `wipeFace`, `wipeHands`) live in the wudu `poses.js` and `player.js`. Linked from the wudu and ghusl guides.
- Fasting guide: content for both languages and sources are in `src/siyam/build.py` (no figure).
- Figure/animation code lives in `src/salah/figure/`. After editing it, run `python3 src/salah/figure/inject.py`, then `python3 src/site/build.py`.
- Every Arabic string in the source needs an entry in `translations.json` (keyed by the exact Arabic text; the n-th occurrence of a text uses the n-th entry). The build fails and names missing ones.
- Egyptian Arabic (`eg`, `<html lang="ar-EG">`, URLs `/eg`, `/wudu/eg`, ...) is made from the Fusha text: each guide's `eg.json` (`src/<guide>/eg.json`, home in `src/site/eg.json`) maps every Fusha string to its Egyptian text, and salah entries in `translations.json` carry an `"eg"` field. `null` keeps the Fusha text: use it for Quran, hadith, adhkar and citation lines. The build fails on any string without an Egyptian entry; `EG_DUMP=1 python3 src/site/build.py` adds the missing ones as `"__TODO__"`. Egyptian changes the dialect only, never a ruling or which school says what.
- Arabic on the site is simple Modern Standard Arabic (Fusha) for young readers. English is plain and short. Words said in prayer stay in Arabic on the English page with transliteration and meaning (the `TL` table in `build.py`).
- Religious content: keep Quran and hadith text verbatim, cite the source (al-Bukhari as in Fath al-Bari, Muslim as numbered by 'Abd al-Baqi), and note where the four schools differ instead of presenting one view as agreed. Do not add rulings without a verifiable source.
- The figure is a clean-shaven cartoon man in a dusty-blue thobe and white kufi, side view, facing the qiblah (screen right). Keep hands and joints anatomically possible.
- Hosting is Hostinger shared hosting (Apache/LiteSpeed). `public/` is the web root; `.htaccess` handles HTTPS, host, clean URLs and headers. Deployment: the workflow publishes `public/` to the `hostinger` branch, which Hostinger Git pulls into `public_html`.

## Check before committing

- `python3 src/site/build.py` runs clean.
- Open `public/salah/ar.html` and `public/salah/en.html`: no console errors, the language switch and nav work, the step animation plays. Links are extensionless, so serve `public/` with a server that maps `/x` to `x.html`.
