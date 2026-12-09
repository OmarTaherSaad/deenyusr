# Deen Yusr · دين يسر

Simple, interactive Islamic guides for young people, in Arabic and English. Live at **https://deenyusr.com**.

The site is plain static HTML (no server code, no database), so it runs on any shared hosting.

| Page | URL |
|---|---|
| Home, Arabic (sends visitors who chose English, or non-Arabic browsers, to `/en`) | `/` |
| Home, English | `/en` |
| How to pray, Arabic (same redirect, to `/salah/en`) | `/salah/` |
| How to pray, Arabic, never redirects | `/salah/ar` |
| How to pray, English | `/salah/en` |
| Prayer rulings (forgetting, special cases, group prayer, rules), Arabic / English | `/salah/more/`, `/salah/more/en` |

Every page shares one navigation bar (with language switch and dark mode) and one footer. The language of the last page read is saved site-wide, and the redirects above only happen when a visitor arrives from outside the site.

## Layout

```
public/                  what goes online (the web root)
  index.html, en.html    home page (built)
  assets/                site.css, site.js (built)
  salah/                 built pages: index.html, ar.html, en.html, more/ (do not edit by hand)
  .htaccess              HTTPS, one host, clean URLs, cache and security headers
  404.html, sitemap.xml  built; favicon.svg, robots.txt by hand
src/site/
  build.py               builds the whole site (home, 404, sitemap, assets, then the salah guide)
  layout.py              page map (Arabic and English URL of each page), nav bar, footer, UI strings
  site.css, site.js      shared styles and script (theme, saved language)
src/salah/
  salah_source.html      the salah page source (original Arabic, all logic, styles, animation)
  i18n/translations.json simplified Arabic and English for every Arabic string in the source
  i18n/build.py          builds public/salah/ from the source and the translations
  figure/                the animated figure (rig, poses, close-up insets, engine)
  figure/inject.py       re-embeds figure/ into salah_source.html
.github/workflows/deploy.yml   checks the build, then publishes public/ to the `hostinger` branch
```

## Changing content

1. Edit `src/salah/salah_source.html` (or `src/salah/figure/*.js`, then run `python3 src/salah/figure/inject.py`).
2. Add or update the matching entries in `src/salah/i18n/translations.json`. Each Arabic text maps to a list of `{"ar": ..., "en": ...}`. `"ar": null` keeps the source Arabic, `"en": "__KEEP__"` keeps the Arabic on the English page (words said in prayer, which get transliteration and meaning from `build.py`). The build stops and names any text with no entry.
3. Run `python3 src/site/build.py`.
4. Serve `public/` and open `/salah/en` and `/salah/ar`, then commit `src/` and `public/` together.

CI fails if `public/` does not match a fresh build.

## Deploying to Hostinger

### Option A: Hostinger Git (recommended)

1. Push this repo to GitHub. The first push to `main` runs the workflow, which creates the `hostinger` branch holding only the contents of `public/`.
2. In Hostinger: **Websites → deenyusr.com → Manage site → Advanced → Git**.
3. Click **Connect with GitHub**, authorize, and allow the Hostinger app on this repository (private repos work through this connection).
4. Pick the repository, set **Branch** to `hostinger`, keep **Root directory** as `public_html`, then **Deploy**. Deploying overwrites files already in `public_html`, so remove Hostinger's default page first if you want a clean folder.
5. Keep **Auto-deployment** on: every push to `main` rebuilds the `hostinger` branch, and Hostinger redeploys it.

Hostinger's guide: https://www.hostinger.com/support/1583302-how-to-deploy-a-git-repository-in-hostinger/

### Option B: upload by hand

Upload everything inside `public/` (including the hidden `.htaccess`) into `public_html` with hPanel's File Manager or FTP.

### After the first deploy

- hPanel → **Security → SSL**: make sure the free SSL is active for `deenyusr.com` and `www.deenyusr.com`. `.htaccess` redirects everything to `https://deenyusr.com`, so the site needs SSL before that redirect works.
- Submit `https://deenyusr.com/sitemap.xml` in Google Search Console.

## Notes

- Fonts load from Google Fonts. Everything else is in the pages.
- The content is for learning and is not a fatwa. Rulings follow the evidence cited on each step, with the main differences between the four schools noted.
