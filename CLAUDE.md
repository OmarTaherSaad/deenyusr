# CLAUDE.md

Static bilingual (Arabic/English) site for deenyusr.com: simple Islamic guides for youth. No backend.

## Rules for this repo

- Never edit `public/salah/*.html` by hand. They are generated. Edit `src/salah/salah_source.html` and `src/salah/i18n/translations.json`, then run `python3 src/salah/i18n/build.py`, and commit `src/` and `public/` together (CI rejects a stale `public/`).
- Figure/animation code lives in `src/salah/figure/`. After editing it, run `python3 src/salah/figure/inject.py`, then the build.
- Every Arabic string in the source needs an entry in `translations.json` (keyed by the exact Arabic text; the n-th occurrence of a text uses the n-th entry). The build fails and names missing ones.
- Arabic on the site is simple Modern Standard Arabic (Fusha) for young readers. English is plain and short. Words said in prayer stay in Arabic on the English page with transliteration and meaning (the `TL` table in `build.py`).
- Religious content: keep Quran and hadith text verbatim, cite the source (al-Bukhari as in Fath al-Bari, Muslim as numbered by 'Abd al-Baqi), and note where the four schools differ instead of presenting one view as agreed. Do not add rulings without a verifiable source.
- The figure is a clean-shaven cartoon man in a dusty-blue thobe and white kufi, side view, facing the qiblah (screen right). Keep hands and joints anatomically possible.
- Hosting is Hostinger shared hosting (Apache/LiteSpeed). `public/` is the web root; `.htaccess` handles HTTPS, host, clean URLs and headers. Deployment: the workflow publishes `public/` to the `hostinger` branch, which Hostinger Git pulls into `public_html`.

## Check before committing

- `python3 src/salah/i18n/build.py` runs clean.
- Open `public/salah/ar.html` and `public/salah/en.html`: no console errors, the language switch works, the step animation plays.
