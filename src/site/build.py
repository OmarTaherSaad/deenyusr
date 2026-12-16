"""Build the whole site into public/: shared assets, home pages (Arabic and English), 404, sitemap,
then the salah, wudu, ghusl, tayammum and fasting guides. Run from anywhere: python3 src/site/build.py
"""
import os, runpy, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import HTML_LANG, LANGS, PAGES, PUBLIC, SITE, T, egify, page, write_assets, MARK

# the hero verse is one line: fetch only its glyphs instead of the whole Scheherazade font
VERSE = '«إِنَّ الدِّينَ يُسْرٌ»'
FONTS_HOME = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
              '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
              '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;700&display=swap" rel="stylesheet">\n'
              '<link href="https://fonts.googleapis.com/css2?family=Scheherazade+New:wght@700&text=' + quote(VERSE) + '&display=swap" rel="stylesheet">\n')

HOME_CSS = r'''<style>
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
.intro{display:grid;grid-template-columns:1fr auto;align-items:center;gap:8px 20px;padding-block:28px 12px}
.intro-text{min-width:0}
.intro h1{margin:0 0 4px;font-size:clamp(1.9rem,7vw,2.8rem);line-height:1.2;color:var(--lapis)}
.intro .tagline{margin:0;color:var(--muted);font-size:1.05rem}
.verse{font-family:"Scheherazade New",serif;font-size:1.5rem;line-height:1.8;margin:10px 0 0}
.verse-tr{margin:0;color:var(--muted);font-style:italic}
.src{color:var(--muted);font-size:.85rem;margin:2px 0 0}
.wfig{width:132px}
.wfig svg{display:block;width:100%;height:auto;aspect-ratio:1;border-radius:14px;background:var(--surface2)}
.wfig button{display:block;margin:6px auto 0;min-height:32px;font:inherit;font-size:.78rem;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:0 12px;cursor:pointer}
@media (pointer:coarse){.wfig button{min-height:36px}}
@media (min-width:640px){.intro{padding-block:40px 16px}.wfig{width:210px}}
main{padding-bottom:48px}
h2.sec{margin:26px 0 10px;font-size:1.05rem;color:var(--muted);font-weight:700}
.start,.more{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.card{position:relative;display:block;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:20px 52px 20px 24px;padding-inline:24px 56px;color:inherit;text-decoration:none;transition:border-color .2s,transform .2s,box-shadow .2s}
.card::after{content:"\2190";position:absolute;inset-inline-end:20px;top:50%;transform:translateY(-50%);color:var(--lapis);font-size:1.5rem;line-height:1}
:root[dir="ltr"] .card::after{content:"\2192"}
a.card:hover{border-color:var(--lapis);transform:translateY(-2px);box-shadow:0 6px 20px rgba(20,32,57,.08)}
.card h3{margin:0;font-size:1.3rem;line-height:1.35;color:var(--lapis)}
.card p{margin:6px 0 0;color:var(--muted);max-width:60ch}
.start .card{display:flex;align-items:center;gap:16px;padding-block:24px}
.n{flex:none;width:44px;height:44px;border-radius:50%;background:var(--lapis);color:var(--surface);display:grid;place-items:center;font-weight:700;font-size:1.2rem}
.more .card{padding-block:16px}
.more h3{font-size:1.15rem}
@media (min-width:640px){.more{grid-template-columns:repeat(3,1fr)}.more .card{padding:18px 20px 52px}.more .card::after{inset-inline-end:18px;top:auto;bottom:16px;transform:none}}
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
        'w_title': 'كيف تتوضأ',
        'w_text': 'الوضوء قبل الصلاة خطوة بخطوة مع رسوم متحركة، وما ينقض الوضوء.',
        'g_title': 'كيف تغتسل',
        'g_text': 'متى يجب عليك الغسل، وكيف تغتسل خطوة بخطوة.',
        't_title': 'كيف تتيمم',
        't_text': 'إذا لم تجد الماء: امسح وجهك ويديك بالتراب بدل الوضوء أو الغسل، مع رسوم متحركة.',
        's_title': 'كيف تصوم رمضان',
        's_text': 'يوم الصائم من السحور إلى الإفطار، وما يفطّر وما لا يفطّر، وليلة القدر وزكاة الفطر.',
        'start': 'ابدأ من هنا', 'more': 'شروح أخرى',
    },
    'en': {
        'title': 'Deen Yusr | Simple Islamic guides for young people',
        'desc': 'Deen Yusr: simple, interactive Islamic guides for young people, in Arabic and English.',
        'tagline': 'Simple, interactive Islamic guides for young people',
        'verse_tr': '“The religion is ease.”', 'src': 'al-Bukhari (39)',
        'c_title': 'How to pray, the way the Prophet ﷺ prayed',
        'c_text': 'Step by step with animations: what to do, what to say, forgetting (sahw), group prayer and special cases.',
        'w_title': 'How to make wudu',
        'w_text': 'Washing before prayer, step by step with animations, and what breaks wudu.',
        'g_title': 'How to do ghusl',
        'g_text': 'When you need ghusl (the full-body wash), and how to do it step by step.',
        't_title': 'How to do tayammum',
        't_text': 'No water? Wipe your face and hands with clean earth in place of wudu or ghusl, with animations.',
        's_title': 'How to fast in Ramadan',
        's_text': 'The fasting day from suhur to iftar, what breaks the fast and what does not, Laylat al-Qadr and Zakat al-Fitr.',
        'start': 'Start here', 'more': 'More guides',
    },
}


W = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'wudu', 'build.py'))  # not __main__: loads without building

eg, eg_done = egify(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eg.json'))
HOME['eg'] = eg(HOME['ar'])
eg_done()


def card(h, lang, pid, key, num=None):
    n = '<span class="n" aria-hidden="true">' + str(num).translate(W['AR_DIGITS']) + '</span>' if num and lang != 'en' else (
        '<span class="n" aria-hidden="true">' + str(num) + '</span>' if num else '')
    inner = '<h3 id="t-' + pid + '">' + h[key + '_title'] + '</h3><p id="d-' + pid + '">' + h[key + '_text'] + '</p>'
    return ('<a class="card" href="' + PAGES[pid][lang] + '" aria-labelledby="t-' + pid + '" aria-describedby="d-' + pid + '">'
            + (n + '<div>' + inner + '</div>' if n else inner) + '</a>')


def home(lang):
    h = HOME[lang]
    u = W['UI'][lang]
    label = next(st[lang]['t'] for st in W['STEPS'] if st['seq'] == 'face')
    tr = '<p class="verse-tr">' + h['verse_tr'] + '</p>' if h['verse_tr'] else ''
    fig = ('<div class="wfig" data-seq="face" data-cam="up" data-label="' + label + '">'
           '<button type="button" aria-pressed="false" data-pause="' + u['pause'] + '" data-play="' + u['play'] + '">' + u['pause'] + '</button></div>')
    body = ('<header class="intro wrap">\n  <div class="intro-text">\n    <h1>' + T[lang]['brand'] + '</h1>\n    <p class="tagline">' + h['tagline'] + '</p>\n'
            '    <p class="verse" lang="ar">' + VERSE + '</p>' + tr + '\n    <p class="src">' + h['src'] + '</p>\n  </div>\n  ' + fig + '\n</header>\n'
            '<main id="content" class="wrap">\n'
            '  <h2 class="sec">' + h['start'] + '</h2>\n  <ol class="start">\n'
            '    <li>' + card(h, lang, 'wudu', 'w', 1) + '</li>\n'
            '    <li>' + card(h, lang, 'salah', 'c', 2) + '</li>\n  </ol>\n'
            '  <h2 class="sec">' + h['more'] + '</h2>\n  <ul class="more">\n'
            '    <li>' + card(h, lang, 'ghusl', 'g') + '</li>\n'
            '    <li>' + card(h, lang, 'tayammum', 't') + '</li>\n'
            '    <li>' + card(h, lang, 'siyam', 's') + '</li>\n  </ul>\n'
            '</main>\n' + W['scripts']())
    return page(lang, h['title'], h['desc'], SITE + PAGES['home'][lang], body, 'home', redirect=(lang == 'ar'), extra_head=HOME_CSS, fonts=FONTS_HOME)


NOT_FOUND = ('<main id="content" style="min-height:55vh;display:grid;place-items:center;text-align:center;padding:40px 16px">\n<div>\n'
             '<h1 style="color:var(--lapis);margin:0 0 8px">الصفحة غير موجودة</h1>\n'
             '<p lang="en" dir="ltr" style="color:var(--muted);margin:0 0 16px">This page does not exist.</p>\n'
             '<p><a href="/" style="color:var(--lapis);font-weight:700">الرئيسية</a> · <a href="/en" lang="en" style="color:var(--lapis);font-weight:700">Home</a> · <a href="/eg" lang="ar-EG" style="color:var(--lapis);font-weight:700">الرئيسية بالمصري</a></p>\n'
             '</div>\n</main>\n')


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in PAGES.values():
        for l in LANGS:
            out.append('  <url>\n    <loc>' + SITE + p[l] + '</loc>')
            for l2 in LANGS:
                out.append('    <xhtml:link rel="alternate" hreflang="' + HTML_LANG[l2] + '" href="' + SITE + p[l2] + '"/>')
            out.append('  </url>')
    return '\n'.join(out + ['</urlset>', ''])


def write(rel, text):
    open(os.path.join(PUBLIC, rel), 'w', encoding='utf-8').write(text)


write_assets()
write('index.html', home('ar'))
write('en.html', home('en'))
write('eg.html', home('eg'))
write('404.html', page('ar', 'الصفحة غير موجودة | Page not found', '', '', NOT_FOUND, robots='<meta name="robots" content="noindex">\n'))
write('sitemap.xml', sitemap())
print('built public: assets/, index.html, en.html, eg.html, 404.html, sitemap.xml')
for b in (('salah', 'i18n', 'build.py'), ('wudu', 'build.py'), ('ghusl', 'build.py'), ('tayammum', 'build.py'), ('siyam', 'build.py')):
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', *b), run_name='__main__')
