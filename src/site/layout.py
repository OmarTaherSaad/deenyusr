"""Shared layout for every page: page map, UI strings, <head> extras, navigation bar and footer.

Every page links to its other-language twin through PAGES, so one language choice carries across
the whole site. Add a page: add it to PAGES (and NAV if it belongs in the menu) and give it a label in T.
"""
import hashlib, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PUBLIC = os.path.join(ROOT, 'public')
SITE = 'https://deenyusr.com'

# page id -> its URL in each language
PAGES = {
    'home': {'ar': '/', 'en': '/en'},
    'salah': {'ar': '/salah/', 'en': '/salah/en'},
}
NAV = ['home', 'salah']

T = {
    'ar': {
        'brand': 'دين يسر', 'home': 'الرئيسية', 'salah': 'دليل الصلاة',
        'skip': 'انتقل إلى المحتوى', 'menu': 'القائمة الرئيسية', 'other': 'English',
        'dark': 'الوضع الليلي', 'light': 'الوضع النهاري',
        'sadaqa': 'صُنع هذا الموقع صدقةً عن عمر طاهر سعد',
        'note': 'للتعلّم وليس فتوى.', 'foot_nav': 'روابط الموقع',
    },
    'en': {
        'brand': 'Deen Yusr', 'home': 'Home', 'salah': 'Prayer guide',
        'skip': 'Skip to content', 'menu': 'Main menu', 'other': 'العربية',
        'dark': 'Dark mode', 'light': 'Light mode',
        'sadaqa': 'Made as a sadaqa on behalf of Omar Taher Saad',
        'note': 'For learning, not a fatwa.', 'foot_nav': 'Site links',
    },
}

MARK = ('<svg class="mark" viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="6">'
        '<rect x="22" y="22" width="56" height="56" rx="3"/><rect x="22" y="22" width="56" height="56" rx="3" transform="rotate(45 50 50)"/>'
        '</g><circle cx="50" cy="50" r="10" fill="currentColor"/></svg>')
MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="currentColor"/></svg>'
SUN = ('<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round">'
       '<path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></g></svg>')

ASSETS = ['site.css', 'site.js']


def _ver(name):
    return hashlib.sha1(open(os.path.join(HERE, name), 'rb').read()).hexdigest()[:8]


def write_assets():
    os.makedirs(os.path.join(PUBLIC, 'assets'), exist_ok=True)
    for a in ASSETS:
        shutil.copyfile(os.path.join(HERE, a), os.path.join(PUBLIC, 'assets', a))


def other(lang):
    return 'en' if lang == 'ar' else 'ar'


def head(lang, page=None, redirect=False):
    """Tags for <head>: shared CSS/JS, saved theme applied before paint, and on Arabic entry pages
    a redirect to English for visitors who chose English (or whose browser is not Arabic)."""
    h = ('<link rel="stylesheet" href="/assets/site.css?v=' + _ver('site.css') + '">\n'
         '<script src="/assets/site.js?v=' + _ver('site.js') + '" defer></script>\n'
         '<script>try{var t=localStorage.getItem("theme")||localStorage.getItem("salah-theme");'
         'if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>\n')
    if redirect:
        # only when arriving from outside the site: in-site links always mean what they say
        h += ('<script>(function(){if(/bot|crawl|spider|slurp/i.test(navigator.userAgent))return;'
              'try{if(document.referrer&&new URL(document.referrer).host===location.host)return}catch(e){}'
              'var p=null;try{p=localStorage.getItem("lang")||localStorage.getItem("salahLang")}catch(e){}'
              'var n=(navigator.language||"").toLowerCase();'
              'if(p==="en"||(!p&&n&&n.indexOf("ar")!==0))location.replace("' + PAGES[page]['en'] + '"+location.search+location.hash)})()</script>\n')
    if page:
        for l in ('ar', 'en'):
            h += '<link rel="alternate" hreflang="' + l + '" href="' + SITE + PAGES[page][l] + '">\n'
        h += '<link rel="alternate" hreflang="x-default" href="' + SITE + PAGES[page]['ar'] + '">\n'
    return h


def nav(lang, page):
    t, o = T[lang], other(lang)
    links = ''.join('<li><a href="' + PAGES[p][lang] + '"' + (' aria-current="page"' if p == page else '') + '>' + t[p] + '</a></li>' for p in NAV)
    alt = PAGES[page][o] if page else PAGES['home'][o]
    return ('<a class="skip" href="#content">' + t['skip'] + '</a>\n'
            '<nav class="site-nav" aria-label="' + t['menu'] + '"><div class="site-nav-in">'
            '<a class="brand" href="' + PAGES['home'][lang] + '">' + MARK + '<span>' + t['brand'] + '</span></a>'
            '<ul class="nav-links">' + links + '</ul>'
            '<div class="nav-tools">'
            '<a class="lang-switch" href="' + alt + '" hreflang="' + o + '" lang="' + o + '">' + t['other'] + '</a>'
            '<button class="theme-toggle" id="themeBtn" type="button" data-dark="' + t['dark'] + '" data-light="' + t['light'] + '" aria-label="' + t['dark'] + '" title="' + t['dark'] + '">' + MOON + SUN + '</button>'
            '</div></div></nav>\n')


def footer(lang, page):
    t, o = T[lang], other(lang)
    links = ''.join('<li><a href="' + PAGES[p][lang] + '">' + t[p] + '</a></li>' for p in NAV)
    alt = PAGES[page][o] if page else PAGES['home'][o]
    links += '<li><a href="' + alt + '" hreflang="' + o + '" lang="' + o + '">' + t['other'] + '</a></li>'
    return ('<footer class="site-foot"><div class="site-foot-in">'
            '<p class="sadaqa">' + MARK + '<span>' + t['sadaqa'] + '</span></p>'
            '<ul class="foot-links" aria-label="' + t['foot_nav'] + '">' + links + '</ul>'
            '<p class="foot-note">' + t['note'] + '</p>'
            '</div></footer>\n')
