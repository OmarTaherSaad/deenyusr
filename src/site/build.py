"""Build the whole site into public/: shared assets, home pages (Arabic and English), 404, sitemap,
then the salah guide (src/salah/i18n/build.py). Run from anywhere: python3 src/site/build.py
"""
import os, runpy, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PAGES, PUBLIC, SITE, T, head, nav, footer, write_assets, MARK

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;700&family=Scheherazade+New:wght@700&display=swap" rel="stylesheet">\n')

HOME_CSS = '''<style>
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
.intro{padding:48px 0 28px;text-align:center}
.intro .mark{width:64px;height:64px;color:var(--lapis)}
.intro h1{margin:10px 0 4px;font-size:clamp(2rem,7vw,2.8rem);line-height:1.2;color:var(--lapis)}
.intro .tagline{margin:0;color:var(--muted);font-size:1.05rem}
.verse{font-family:"Scheherazade New",serif;font-size:1.6rem;margin:22px 0 0}
.verse-tr{margin:2px 0 0;color:var(--muted);font-style:italic}
.src{color:var(--muted);font-size:.85rem;margin:2px 0 0}
main{padding-bottom:48px}
.cards{display:grid;gap:14px;margin:12px 0 0}
.card{position:relative;display:block;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:22px 24px;color:inherit;text-decoration:none;transition:border-color .2s,transform .2s,box-shadow .2s}
a.card:hover{border-color:var(--lapis);transform:translateY(-2px);box-shadow:0 6px 20px rgba(20,32,57,.08)}
.card h2{margin:0;font-size:1.35rem;color:var(--lapis)}
.card p{margin:6px 0 0;color:var(--muted)}
.card .go{display:inline-block;margin-top:14px;background:var(--lapis);color:var(--surface);border-radius:999px;padding:6px 18px;font-weight:700}
.soon{border-style:dashed}
.soon h2{color:var(--muted)}
@media (prefers-reduced-motion:reduce){.card{transition:none}a.card:hover{transform:none}}
</style>
'''

HOME = {
    'ar': {
        'title': 'دين يسر | شروح إسلامية مبسّطة للشباب',
        'desc': 'دين يسر: شروح إسلامية مبسّطة وتفاعلية للشباب، بالعربية والإنجليزية.',
        'tagline': 'شروح إسلامية مبسّطة وتفاعلية للشباب',
        'verse_tr': '', 'src': 'رواه البخاري (39)',
        'c_title': 'كيف تصلي كما صلّى النبي ﷺ',
        'c_text': 'خطوة بخطوة مع رسوم متحركة: ماذا تفعل، وماذا تقول، والسهو، وصلاة الجماعة، والحالات الخاصة.',
        'go': 'ابدأ الدليل', 'soon': 'شروح أخرى قريبا', 'soon_text': 'نعمل على شروح جديدة، إن شاء الله.',
        'locale': 'ar_AR',
    },
    'en': {
        'title': 'Deen Yusr | Simple Islamic guides for young people',
        'desc': 'Deen Yusr: simple, interactive Islamic guides for young people, in Arabic and English.',
        'tagline': 'Simple, interactive Islamic guides for young people',
        'verse_tr': '“The religion is ease.”', 'src': 'al-Bukhari (39)',
        'c_title': 'How to pray, the way the Prophet ﷺ prayed',
        'c_text': 'Step by step with animations: what to do, what to say, forgetting, group prayer and special cases.',
        'go': 'Start the guide', 'soon': 'More guides soon', 'soon_text': 'New guides are on the way, in sha Allah.',
        'locale': 'en_US',
    },
}


def page(lang, title, desc, url, body, page_id=None, redirect=False, extra_head='', robots=''):
    dir_ = 'rtl' if lang == 'ar' else 'ltr'
    meta = ('<meta name="description" content="' + desc + '">\n'
            '<link rel="canonical" href="' + url + '">\n'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Deen Yusr">\n'
            '<meta property="og:title" content="' + title + '"><meta property="og:description" content="' + desc + '">\n'
            '<meta property="og:url" content="' + url + '"><meta property="og:locale" content="' + HOME[lang]['locale'] + '">\n') if url else robots
    return ('<!doctype html>\n<html lang="' + lang + '" dir="' + dir_ + '">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>' + title + '</title>\n' + meta +
            '<meta name="theme-color" content="#1E3F7A">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            + FONTS + head(lang, page_id, redirect) + extra_head + '</head>\n<body>\n'
            + nav(lang, page_id) + body + footer(lang, page_id) + '</body>\n</html>\n')


def home(lang):
    h = HOME[lang]
    tr = '<p class="verse-tr">' + h['verse_tr'] + '</p>\n' if h['verse_tr'] else ''
    body = ('<header class="intro wrap">\n  ' + MARK + '\n'
            '  <h1>' + T[lang]['brand'] + '</h1>\n  <p class="tagline">' + h['tagline'] + '</p>\n'
            '  <p class="verse" lang="ar">«إِنَّ الدِّينَ يُسْرٌ»</p>\n  ' + tr +
            '  <p class="src">' + h['src'] + '</p>\n</header>\n'
            '<main id="content" class="wrap">\n  <div class="cards">\n'
            '    <a class="card" href="' + PAGES['salah'][lang] + '">\n'
            '      <h2>' + h['c_title'] + '</h2>\n      <p>' + h['c_text'] + '</p>\n'
            '      <span class="go">' + h['go'] + '</span>\n    </a>\n'
            '    <div class="card soon">\n      <h2>' + h['soon'] + '</h2>\n      <p>' + h['soon_text'] + '</p>\n    </div>\n'
            '  </div>\n</main>\n')
    return page(lang, h['title'], h['desc'], SITE + PAGES['home'][lang], body, 'home', redirect=(lang == 'ar'), extra_head=HOME_CSS)


NOT_FOUND = ('<main id="content" style="min-height:55vh;display:grid;place-items:center;text-align:center;padding:40px 16px">\n<div>\n'
             '<h1 style="color:var(--lapis);margin:0 0 8px">الصفحة غير موجودة</h1>\n'
             '<p lang="en" dir="ltr" style="color:var(--muted);margin:0 0 16px">This page does not exist.</p>\n'
             '<p><a href="/" style="color:var(--lapis);font-weight:700">الرئيسية</a> · <a href="/en" lang="en" style="color:var(--lapis);font-weight:700">Home</a></p>\n'
             '</div>\n</main>\n')


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in PAGES.values():
        for l in ('ar', 'en'):
            out.append('  <url>\n    <loc>' + SITE + p[l] + '</loc>')
            for l2 in ('ar', 'en'):
                out.append('    <xhtml:link rel="alternate" hreflang="' + l2 + '" href="' + SITE + p[l2] + '"/>')
            out.append('  </url>')
    return '\n'.join(out + ['</urlset>', ''])


def write(rel, text):
    open(os.path.join(PUBLIC, rel), 'w', encoding='utf-8').write(text)


write_assets()
write('index.html', home('ar'))
write('en.html', home('en'))
write('404.html', page('ar', 'الصفحة غير موجودة | Page not found', '', '', NOT_FOUND, robots='<meta name="robots" content="noindex">\n'))
write('sitemap.xml', sitemap())
print('built public: assets/, index.html, en.html, 404.html, sitemap.xml')
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'salah', 'i18n', 'build.py'), run_name='__main__')
