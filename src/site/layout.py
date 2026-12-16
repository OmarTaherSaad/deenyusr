"""Shared layout for every page: page map, UI strings, <head> extras, navigation bar and footer.

Every page links to its twins in the other languages through PAGES, so one language choice carries
across the whole site. Languages: 'ar' (simple Fusha), 'en' and 'eg' (Egyptian Arabic, made from the
Fusha text with each guide's eg.json: see egify). Add a page: add it to PAGES (and NAV if it belongs in the menu) and give it a label in T.
"""
import hashlib, json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PUBLIC = os.path.join(ROOT, 'public')
SITE = 'https://deenyusr.com'

# page id -> its URL in each language
PAGES = {
    'home': {'ar': '/', 'en': '/en', 'eg': '/eg'},
    'wudu': {'ar': '/wudu/', 'en': '/wudu/en', 'eg': '/wudu/eg'},
    'salah': {'ar': '/salah/', 'en': '/salah/en', 'eg': '/salah/eg'},
    'salah_more': {'ar': '/salah/more/', 'en': '/salah/more/en', 'eg': '/salah/more/eg'},
    'siyam': {'ar': '/siyam/', 'en': '/siyam/en', 'eg': '/siyam/eg'},
    'ghusl': {'ar': '/ghusl/', 'en': '/ghusl/en', 'eg': '/ghusl/eg'},
    'tayammum': {'ar': '/tayammum/', 'en': '/tayammum/en', 'eg': '/tayammum/eg'},
}
LANGS = ('ar', 'en', 'eg')
HTML_LANG = {'ar': 'ar', 'en': 'en', 'eg': 'ar-EG'}
LANG_NAME = {'en': 'English', 'ar': 'العربية الفصحى', 'eg': 'العامية المصرية'}  # in this order, each in its own script
LOCALE = {'ar': 'ar_AR', 'en': 'en_US', 'eg': 'ar_EG'}
NAV = ['wudu', 'ghusl', 'tayammum', 'salah', 'siyam']  # home: the brand link; the footer adds it

T = {
    'ar': {
        'brand': 'دين يسر', 'home': 'الرئيسية', 'wudu': 'الوضوء', 'ghusl': 'الغسل', 'tayammum': 'التيمم', 'salah': 'الصلاة', 'siyam': 'الصيام',
        'skip': 'انتقل إلى المحتوى', 'menu': 'القائمة الرئيسية', 'lang': 'اللغة',
        'dark': 'الوضع الليلي', 'light': 'الوضع النهاري',
        'sadaqa': 'صنع بواسطة عمر طاهر سعد، صدقة جارية عنه وعن أموات المسلمين',
        'note': 'للتعلّم وليس فتوى.', 'foot_nav': 'روابط الموقع',
    },
    'en': {
        'brand': 'Deen Yusr', 'home': 'Home', 'wudu': 'Wudu', 'ghusl': 'Ghusl', 'tayammum': 'Tayammum', 'salah': 'Prayer', 'siyam': 'Fasting',
        'skip': 'Skip to content', 'menu': 'Main menu', 'lang': 'Language',
        'dark': 'Dark mode', 'light': 'Light mode',
        'sadaqa': 'Made by Omar Taher Saad, as sadaqa jariya (ongoing charity) for him and for the deceased Muslims',
        'note': 'For learning, not a fatwa.', 'foot_nav': 'Site links',
    },
    'eg': {
        'brand': 'دين يسر', 'home': 'الرئيسية', 'wudu': 'الوضوء', 'ghusl': 'الغسل', 'tayammum': 'التيمم', 'salah': 'الصلاة', 'siyam': 'الصيام',
        'skip': 'روح للمحتوى', 'menu': 'القائمة الرئيسية', 'lang': 'اللغة',
        'dark': 'الوضع الليلي', 'light': 'الوضع النهاري',
        'sadaqa': 'صنع بواسطة عمر طاهر سعد، صدقة جارية عنه وعن أموات المسلمين',
        'note': 'للتعلّم، مش فتوى.', 'foot_nav': 'لينكات الموقع',
    },
}

MARK = ('<svg class="mark" viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="6">'
        '<rect x="22" y="22" width="56" height="56" rx="3"/><rect x="22" y="22" width="56" height="56" rx="3" transform="rotate(45 50 50)"/>'
        '</g><circle cx="50" cy="50" r="10" fill="currentColor"/></svg>')
MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="currentColor"/></svg>'
SUN = ('<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round">'
       '<path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></g></svg>')

ASSETS = ['site.css', 'site.js', 'og.png']

# Google Analytics 4 measurement ID ("G-XXXXXXXXXX"). Empty = no analytics on the site.
GA_ID = 'G-4QQN4MY03R'


def _ver(name):
    return hashlib.sha1(open(os.path.join(HERE, name), 'rb').read()).hexdigest()[:8]


def write_assets():
    os.makedirs(os.path.join(PUBLIC, 'assets'), exist_ok=True)
    for a in ASSETS:
        shutil.copyfile(os.path.join(HERE, a), os.path.join(PUBLIC, 'assets', a))


def others(lang):
    return [l for l in LANGS if l != lang]


def switch(lang, page):
    """Links to this page in the other two languages (footer)."""
    return ''.join('<a href="' + PAGES[page or 'home'][o] + '" hreflang="' + HTML_LANG[o] + '" lang="' + HTML_LANG[o] + '">'
                   + LANG_NAME[o] + '</a>' for o in LANG_NAME if o != lang)


def lang_select(lang, page):
    """Nav dropdown of all three languages, the current one selected; picking one opens that page."""
    return ('<select class="lang-switch" autocomplete="off" aria-label="' + T[lang]['lang'] + '" onchange="location.href=this.value">'
            + ''.join('<option value="' + PAGES[page or 'home'][o] + '" lang="' + HTML_LANG[o] + '"' + (' selected' if o == lang else '') + '>'
                      + LANG_NAME[o] + '</option>' for o in LANG_NAME) + '</select>')


_AR = re.compile('[\u0600-\u06FF]')
TODO = '__TODO__'


def egify(path):
    """Returns (eg, done). eg(x) copies Fusha content x (str, or dicts/lists/tuples of them) with every
    Arabic string swapped for its Egyptian text from the JSON table at path ({fusha: egyptian}).
    null keeps the Fusha text: Quran, hadith, words said in prayer, citations.
    done() fails the build naming any string missing from the table; with EG_DUMP=1 it adds them as
    "__TODO__" instead, for the translator."""
    table = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    missing = []

    def eg(x):
        if isinstance(x, str):
            if not _AR.search(x):
                return x
            v = table.get(x, TODO)
            if v == TODO:
                if x not in missing:
                    missing.append(x)
                return x
            return x if v is None else v
        if isinstance(x, dict):
            return {k: eg(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)):
            return type(x)(eg(v) for v in x)
        return x

    def done():
        if not missing:
            return
        if os.environ.get('EG_DUMP'):
            table.update({m: TODO for m in missing if m not in table})
            json.dump(table, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            open(path, 'a', encoding='utf-8').write('\n')
            print('%s: %d strings to translate' % (os.path.relpath(path, ROOT), len(missing)))
            return
        raise SystemExit('No Egyptian text in %s for %d strings, first: %s' % (os.path.relpath(path, ROOT), len(missing), missing[0][:80]))
    return eg, done


def head(lang, page=None, redirect=False):
    """Tags for <head>: shared CSS/JS, saved theme applied before paint, and on Arabic entry pages
    a redirect to English for visitors who chose English. Arabic is the default for everyone else."""
    h = ('<link rel="stylesheet" href="/assets/site.css?v=' + _ver('site.css') + '">\n'
         '<script src="/assets/site.js?v=' + _ver('site.js') + '" defer></script>\n'
         '<script>try{var t=localStorage.getItem("theme")||localStorage.getItem("salah-theme");'
         'if(t!=="dark"&&t!=="light")t=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";'
         'document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>\n')
    if GA_ID:  # only on the real site, so local and preview visits do not count
        h += ('<script>if(/(^|\\.)deenyusr\\.com$/.test(location.hostname)){var g=document.createElement("script");g.async=1;'
              'g.src="https://www.googletagmanager.com/gtag/js?id=' + GA_ID + '";document.head.appendChild(g);'
              'window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
              'gtag("js",new Date());gtag("config","' + GA_ID + '")}</script>\n')
    if redirect:
        # only when arriving from outside the site: in-site links always mean what they say
        h += ('<script>(function(){if(/bot|crawl|spider|slurp/i.test(navigator.userAgent))return;'
              'try{if(document.referrer&&new URL(document.referrer).host===location.host)return}catch(e){}'
              'var p=null;try{p=localStorage.getItem("lang")||localStorage.getItem("salahLang")}catch(e){}'
              'var u=' + json.dumps({l: PAGES[page][l] for l in ('en', 'eg')}) + '[p];if(u)location.replace(u+location.search+location.hash)})()</script>\n')
    if page:
        for l in LANGS:
            h += '<link rel="alternate" hreflang="' + HTML_LANG[l] + '" href="' + SITE + PAGES[page][l] + '">\n'
        h += '<link rel="alternate" hreflang="x-default" href="' + SITE + PAGES[page]['ar'] + '">\n'
    return h


def nav(lang, page):
    t = T[lang]
    links = ''.join('<li><a href="' + PAGES[p][lang] + '"' + (' aria-current="page"' if p == (page or '').split('_')[0] else '') + '>' + t[p] + '</a></li>' for p in NAV)
    return ('<a class="skip" href="#content">' + t['skip'] + '</a>\n'
            '<nav class="site-nav" aria-label="' + t['menu'] + '"><div class="site-nav-in">'
            '<a class="brand" href="' + PAGES['home'][lang] + '" aria-label="' + t['brand'] + '">' + MARK + '<span>' + t['brand'] + '</span></a>'
            '<ul class="nav-links">' + links + '</ul>'
            '<div class="nav-tools">'
            + lang_select(lang, page) +
            '<button class="theme-toggle" id="themeBtn" type="button" data-dark="' + t['dark'] + '" data-light="' + t['light'] + '" aria-label="' + t['dark'] + '" title="' + t['dark'] + '">' + MOON + SUN + '</button>'
            '</div></div></nav>\n')


def footer(lang, page):
    t = T[lang]
    links = ''.join('<li><a href="' + PAGES[p][lang] + '">' + t[p] + '</a></li>' for p in ['home'] + NAV)
    links += ''.join('<li>' + a + '</li>' for a in re.findall(r'<a .*?</a>', switch(lang, page)))
    return ('<footer class="site-foot"><div class="site-foot-in">'
            '<p class="sadaqa">' + MARK + '<span>' + t['sadaqa'] + '</span></p>'
            '<ul class="foot-links" aria-label="' + t['foot_nav'] + '">' + links + '</ul>'
            '<p class="foot-note">' + t['note'] + '</p>'
            '</div></footer>\n')


FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;700&family=Scheherazade+New:wght@700&display=swap" rel="stylesheet">\n')


def page(lang, title, desc, url, body, page_id=None, redirect=False, extra_head='', robots='', fonts=None):
    dir_ = 'ltr' if lang == 'en' else 'rtl'
    meta = ('<meta name="description" content="' + desc + '">\n'
            '<link rel="canonical" href="' + url + '">\n'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Deen Yusr">\n'
            '<meta property="og:title" content="' + title + '"><meta property="og:description" content="' + desc + '">\n'
            '<meta property="og:url" content="' + url + '"><meta property="og:locale" content="' + LOCALE[lang] + '">\n'
            '<meta property="og:image" content="' + SITE + '/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image">\n') if url else robots
    return ('<!doctype html>\n<html lang="' + HTML_LANG[lang] + '" dir="' + dir_ + '">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>' + title + '</title>\n' + meta +
            '<meta name="theme-color" content="#1E3F7A">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            + (fonts or FONTS) + head(lang, page_id, redirect) + extra_head + '</head>\n<body>\n'
            + nav(lang, page_id) + body + footer(lang, page_id) + '</body>\n</html>\n')
