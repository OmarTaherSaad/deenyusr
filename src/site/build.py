"""Build the whole site into public/: shared assets, home pages (Arabic and English), 404, sitemap,
then the salah, wudu, ghusl, tayammum and fasting guides. Run from anywhere: python3 src/site/build.py
"""
import os, runpy, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import HTML_LANG, LANGS, PAGES, PUBLIC, SITE, T, egify, page, write_assets, MARK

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
        'w_title': 'كيف تتوضأ',
        'w_text': 'الوضوء قبل الصلاة خطوة بخطوة مع رسوم متحركة، وما ينقض الوضوء.',
        'g_title': 'كيف تغتسل',
        'g_text': 'متى يجب عليك الغسل، وكيف تغتسل خطوة بخطوة.',
        't_title': 'كيف تتيمم',
        't_text': 'إذا لم تجد الماء: امسح وجهك ويديك بالتراب بدل الوضوء أو الغسل، مع رسوم متحركة.',
        's_title': 'كيف تصوم رمضان',
        's_text': 'يوم الصائم من السحور إلى الإفطار، وما يفطّر وما لا يفطّر، وليلة القدر وزكاة الفطر.',
        'go': 'ابدأ الدليل', 'soon': 'شروح أخرى قريبا', 'soon_text': 'نعمل على شروح جديدة، إن شاء الله.',
    },
    'en': {
        'title': 'Deen Yusr | Simple Islamic guides for young people',
        'desc': 'Deen Yusr: simple, interactive Islamic guides for young people, in Arabic and English.',
        'tagline': 'Simple, interactive Islamic guides for young people',
        'verse_tr': '“The religion is ease.”', 'src': 'al-Bukhari (39)',
        'c_title': 'How to pray, the way the Prophet ﷺ prayed',
        'c_text': 'Step by step with animations: what to do, what to say, forgetting, group prayer and special cases.',
        'w_title': 'How to make wudu',
        'w_text': 'Washing before prayer, step by step with animations, and what breaks wudu.',
        'g_title': 'How to do ghusl',
        'g_text': 'When you need ghusl, and how to do it step by step.',
        't_title': 'How to do tayammum',
        't_text': 'No water? Wipe your face and hands with clean earth in place of wudu or ghusl, with animations.',
        's_title': 'How to fast in Ramadan',
        's_text': 'The fasting day from suhur to iftar, what breaks the fast and what does not, Laylat al-Qadr and Zakat al-Fitr.',
        'go': 'Start the guide', 'soon': 'More guides soon', 'soon_text': 'New guides are on the way, in sha Allah.',
    },
}


eg, eg_done = egify(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eg.json'))
HOME['eg'] = eg(HOME['ar'])
eg_done()


def home(lang):
    h = HOME[lang]
    tr = '<p class="verse-tr">' + h['verse_tr'] + '</p>\n' if h['verse_tr'] else ''
    body = ('<header class="intro wrap">\n  ' + MARK + '\n'
            '  <h1>' + T[lang]['brand'] + '</h1>\n  <p class="tagline">' + h['tagline'] + '</p>\n'
            '  <p class="verse" lang="ar">«إِنَّ الدِّينَ يُسْرٌ»</p>\n  ' + tr +
            '  <p class="src">' + h['src'] + '</p>\n</header>\n'
            '<main id="content" class="wrap">\n  <div class="cards">\n'
            '    <a class="card" href="' + PAGES['wudu'][lang] + '">\n'
            '      <h2>' + h['w_title'] + '</h2>\n      <p>' + h['w_text'] + '</p>\n'
            '      <span class="go">' + h['go'] + '</span>\n    </a>\n'
            '    <a class="card" href="' + PAGES['ghusl'][lang] + '">\n'
            '      <h2>' + h['g_title'] + '</h2>\n      <p>' + h['g_text'] + '</p>\n'
            '      <span class="go">' + h['go'] + '</span>\n    </a>\n'
            '    <a class="card" href="' + PAGES['tayammum'][lang] + '">\n'
            '      <h2>' + h['t_title'] + '</h2>\n      <p>' + h['t_text'] + '</p>\n'
            '      <span class="go">' + h['go'] + '</span>\n    </a>\n'
            '    <a class="card" href="' + PAGES['salah'][lang] + '">\n'
            '      <h2>' + h['c_title'] + '</h2>\n      <p>' + h['c_text'] + '</p>\n'
            '      <span class="go">' + h['go'] + '</span>\n    </a>\n'
            '    <a class="card" href="' + PAGES['siyam'][lang] + '">\n'
            '      <h2>' + h['s_title'] + '</h2>\n      <p>' + h['s_text'] + '</p>\n'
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
