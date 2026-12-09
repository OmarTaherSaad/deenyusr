"""Build the Arabic and English salah pages from src/salah/salah_source.html.

Every Arabic string in the source page is looked up in translations.json by its exact text
(the n-th time a text appears uses the n-th entry for it). "ar" is the simplified Arabic
(null keeps the source text), "en" the English ("__KEEP__" keeps the Arabic, for words
said in prayer) and "eg" the Egyptian Arabic (null keeps the "ar" text: Quran, hadith, words said in
prayer). EG_DUMP=1 adds a missing "eg" as "__TODO__" instead of failing. Run from anywhere: python3 src/salah/i18n/build.py
"""
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(HERE, '..', 'salah_source.html')
OUT = os.path.join(ROOT, 'public', 'salah')
SITE = 'https://deenyusr.com'
s = open(SRC, encoding='utf-8').read()
TR = json.load(open(os.path.join(HERE, 'translations.json'), encoding='utf-8'))
K = '__KEEP__'
AR = re.compile(r'[\u0600-\u06FF]')

def extract(src):
    """Every Arabic text in the page: JS string literals, HTML text nodes and attribute values."""
    items, pos, regions = [], 0, []
    for m in re.finditer(r'<script>(.*?)</script>', src, re.S):
        regions += [('html', pos, m.start(1)), ('js', m.start(1), m.end(1))]
        pos = m.end(1)
    regions.append(('html', pos, len(src)))
    for kind, a, b in regions:
        seg = src[a:b]
        if kind == 'js':
            for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'', seg):
                t = m.group(1) if m.group(1) is not None else m.group(2)
                if AR.search(t):
                    items.append({'k': 'js', 'a': a + m.start(), 'b': a + m.end(), 'q': seg[m.start()], 't': t})
        else:
            for m in re.finditer(r'>([^<>]*[\u0600-\u06FF][^<>]*)<', seg):
                items.append({'k': 'html', 'a': a + m.start(1), 'b': a + m.end(1), 'q': '', 't': m.group(1)})
            for m in re.finditer(r'(\w[\w-]*)="([^"]*[\u0600-\u06FF][^"]*)"', seg):
                items.append({'k': 'attr', 'a': a + m.start(2), 'b': a + m.end(2), 'q': '', 't': m.group(2)})
    items.sort(key=lambda x: x['a'])
    seen = {}
    for x in items:
        n = seen.get(x['t'], 0); seen[x['t']] = n + 1
        lst = TR.get(x['t'])
        if not lst:
            raise SystemExit('No translation for: ' + x['t'][:80] + '\nAdd it to translations.json')
        x['tr'] = lst[min(n, len(lst) - 1)]
        if x['tr'].get('eg', '__TODO__') == '__TODO__':
            if not os.environ.get('EG_DUMP'):
                raise SystemExit('No Egyptian ("eg") for: ' + x['t'][:80] + '\nAdd it to translations.json')
            x['tr']['eg'] = '__TODO__'
    if os.environ.get('EG_DUMP'):
        json.dump(TR, open(os.path.join(HERE, 'translations.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return items

items = extract(s)
QUNUT_AR = next(x['t'] for x in items if x['t'].startswith('اللَّهُمَّ اهْدِنِي'))
AYAH_AR = next(x['t'] for x in items if x['t'].startswith('اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ'))

# transliteration and meaning for every Arabic phrase said in prayer (English page only)
TL = {
"اللَّهُ أَكْبَرُ": ("Allahu akbar", "Allah is the Greatest."),
"FATIHA": ("Bismillahir-Rahmanir-Rahim (1). Al-hamdu lillahi Rabbil-'alamin (2). Ar-Rahmanir-Rahim (3). Maliki yawmid-din (4). Iyyaka na'budu wa iyyaka nasta'in (5). Ihdinas-siratal-mustaqim (6). Siratal-ladhina an'amta 'alayhim, ghayril-maghdubi 'alayhim wa lad-dallin (7).",
           "In the name of Allah, the Most Merciful, the Most Kind. All praise is for Allah, Lord of all the worlds, the Most Merciful, the Most Kind, Master of the Day of Judgment. You alone we worship, and You alone we ask for help. Guide us to the straight path: the path of those You have blessed, not of those who earned Your anger, nor of those who went astray."),
"TASHAHHUD": ("At-tahiyyatu lillahi was-salawatu wat-tayyibat. As-salamu 'alayka ayyuhan-Nabiyyu wa rahmatullahi wa barakatuh. As-salamu 'alayna wa 'ala 'ibadillahis-salihin. Ash-hadu an la ilaha illallah, wa ash-hadu anna Muhammadan 'abduhu wa rasuluh.",
              "All greetings, prayers and good words are for Allah. Peace be upon you, O Prophet, and the mercy of Allah and His blessings. Peace be upon us and upon the righteous servants of Allah. I bear witness that there is no god but Allah, and I bear witness that Muhammad is His servant and messenger."),
"IBRAHIMIYYA": ("Allahumma salli 'ala Muhammadin wa 'ala ali Muhammad, kama sallayta 'ala Ibrahima wa 'ala ali Ibrahim, innaka Hamidun Majid. Allahumma barik 'ala Muhammadin wa 'ala ali Muhammad, kama barakta 'ala Ibrahima wa 'ala ali Ibrahim, innaka Hamidun Majid.",
                "O Allah, send Your prayers upon Muhammad and the family of Muhammad, as You sent prayers upon Ibrahim and the family of Ibrahim; You are Praiseworthy, Glorious. O Allah, bless Muhammad and the family of Muhammad, as You blessed Ibrahim and the family of Ibrahim; You are Praiseworthy, Glorious."),
"اللَّهُمَّ بَاعِدْ بَيْنِي وَبَيْنَ خَطَايَايَ كَمَا بَاعَدْتَ بَيْنَ الْمَشْرِقِ وَالْمَغْرِبِ، اللَّهُمَّ نَقِّنِي مِنَ الْخَطَايَا كَمَا يُنَقَّى الثَّوْبُ الْأَبْيَضُ مِنَ الدَّنَسِ، اللَّهُمَّ اغْسِلْ خَطَايَايَ بِالْمَاءِ وَالثَّلْجِ وَالْبَرَدِ":
  ("Allahumma ba'id bayni wa bayna khatayaya kama ba'adta baynal-mashriqi wal-maghrib. Allahumma naqqini minal-khataya kama yunaqqath-thawbul-abyadu minad-danas. Allahummaghsil khatayaya bil-ma'i wath-thalji wal-barad.",
   "O Allah, put distance between me and my sins as You put distance between the east and the west. O Allah, clean me of sins as a white garment is cleaned of dirt. O Allah, wash away my sins with water, snow and hail."),
"سُبْحَانَكَ اللَّهُمَّ وَبِحَمْدِكَ، وَتَبَارَكَ اسْمُكَ، وَتَعَالَى جَدُّكَ، وَلَا إِلَٰهَ غَيْرُكَ":
  ("Subhanakallahumma wa bihamdik, wa tabarakasmuk, wa ta'ala jadduk, wa la ilaha ghayruk.", "Glory and praise be to You, O Allah. Blessed is Your name, high is Your majesty, and there is no god but You."),
"أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ": ("A'udhu billahi minash-shaytanir-rajim", "I seek refuge in Allah from Satan, the outcast."),
"بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ": ("Bismillahir-Rahmanir-Rahim", "In the name of Allah, the Most Merciful, the Most Kind."),
"آمِين": ("Amin", "O Allah, answer our prayer."),
"سُبْحَانَ رَبِّيَ الْعَظِيمِ": ("Subhana Rabbiyal-'Azim", "Glory be to my Lord, the Most Great."),
"سُبْحَانَكَ اللَّهُمَّ رَبَّنَا وَبِحَمْدِكَ، اللَّهُمَّ اغْفِرْ لِي": ("Subhanakallahumma Rabbana wa bihamdik, Allahummaghfir li", "Glory and praise be to You, O Allah, our Lord. O Allah, forgive me."),
"سُبُّوحٌ قُدُّوسٌ، رَبُّ الْمَلَائِكَةِ وَالرُّوحِ": ("Subbuhun Quddus, Rabbul-mala'ikati war-ruh", "Perfect and Holy, Lord of the angels and of the Spirit (Jibril)."),
"سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ": ("Sami'allahu liman hamidah", "Allah hears whoever praises Him."),
"رَبَّنَا وَلَكَ الْحَمْدُ": ("Rabbana wa lakal-hamd", "Our Lord, all praise is Yours."),
"حَمْدًا كَثِيرًا طَيِّبًا مُبَارَكًا فِيهِ": ("Hamdan kathiran tayyiban mubarakan fih", "Much praise, good and blessed."),
"مِلْءَ السَّمَاوَاتِ وَمِلْءَ الْأَرْضِ، وَمِلْءَ مَا شِئْتَ مِنْ شَيْءٍ بَعْدُ": ("Mil'as-samawati wa mil'al-ardi wa mil'a ma shi'ta min shay'in ba'd", "Praise that fills the heavens and the earth, and whatever else You will."),
"سُبْحَانَ رَبِّيَ الْأَعْلَى": ("Subhana Rabbiyal-A'la", "Glory be to my Lord, the Most High."),
"رَبِّ اغْفِرْ لِي، رَبِّ اغْفِرْ لِي": ("Rabbighfir li, Rabbighfir li", "My Lord, forgive me. My Lord, forgive me."),
"اللَّهُمَّ اغْفِرْ لِي، وَارْحَمْنِي، وَاجْبُرْنِي، وَاهْدِنِي، وَارْزُقْنِي": ("Allahummaghfir li, warhamni, wajburni, wahdini, warzuqni", "O Allah, forgive me, have mercy on me, mend me, guide me, and provide for me."),
"اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عَذَابِ جَهَنَّمَ، وَمِنْ عَذَابِ الْقَبْرِ، وَمِنْ فِتْنَةِ الْمَحْيَا وَالْمَمَاتِ، وَمِنْ شَرِّ فِتْنَةِ الْمَسِيحِ الدَّجَّالِ":
  ("Allahumma inni a'udhu bika min 'adhabi jahannam, wa min 'adhabil-qabr, wa min fitnatil-mahya wal-mamat, wa min sharri fitnatil-masihid-dajjal", "O Allah, I seek refuge in You from the punishment of Hell, from the punishment of the grave, from the trials of life and death, and from the evil of the trial of the False Messiah (ad-Dajjal)."),
"اللَّهُمَّ إِنِّي ظَلَمْتُ نَفْسِي ظُلْمًا كَثِيرًا، وَلَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ، فَاغْفِرْ لِي مَغْفِرَةً مِنْ عِنْدِكَ، وَارْحَمْنِي، إِنَّكَ أَنْتَ الْغَفُورُ الرَّحِيمُ":
  ("Allahumma inni zalamtu nafsi zulman kathiran, wa la yaghfirudh-dhunuba illa ant, faghfir li maghfiratan min 'indik, warhamni, innaka antal-Ghafurur-Rahim", "O Allah, I have wronged myself greatly, and no one forgives sins but You. So forgive me with forgiveness from You, and have mercy on me. You are the Forgiving, the Merciful."),
"السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ": ("As-salamu 'alaykum wa rahmatullah", "Peace and the mercy of Allah be upon you."),
"أَسْتَغْفِرُ اللَّهَ": ("Astaghfirullah", "I ask Allah for forgiveness."),
"اللَّهُمَّ أَنْتَ السَّلَامُ، وَمِنْكَ السَّلَامُ، تَبَارَكْتَ يَا ذَا الْجَلَالِ وَالْإِكْرَامِ": ("Allahumma antas-salam, wa minkas-salam, tabarakta ya dhal-jalali wal-ikram", "O Allah, You are Peace, and from You comes peace. Blessed are You, Owner of majesty and honor."),
"لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ، اللَّهُمَّ لَا مَانِعَ لِمَا أَعْطَيْتَ، وَلَا مُعْطِيَ لِمَا مَنَعْتَ، وَلَا يَنْفَعُ ذَا الْجَدِّ مِنْكَ الْجَدُّ":
  ("La ilaha illallahu wahdahu la sharika lah, lahul-mulku wa lahul-hamd, wa huwa 'ala kulli shay'in qadir. Allahumma la mani'a lima a'tayt, wa la mu'tiya lima mana't, wa la yanfa'u dhal-jaddi minkal-jadd", "There is no god but Allah alone, with no partner. His is the kingdom and His is the praise, and He has power over everything. O Allah, no one can hold back what You give, no one can give what You hold back, and no one's wealth or status helps him against You."),
"سُبْحَانَ اللَّهِ": ("Subhanallah", "Glory be to Allah."),
"الْحَمْدُ لِلَّهِ": ("Al-hamdu lillah", "All praise is for Allah."),
"لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ": ("La ilaha illallahu wahdahu la sharika lah, lahul-mulku wa lahul-hamd, wa huwa 'ala kulli shay'in qadir", "There is no god but Allah alone, with no partner. His is the kingdom and His is the praise, and He has power over everything."),
"AYAH": ("Allahu la ilaha illa huwal-Hayyul-Qayyum. La ta'khudhuhu sinatun wa la nawm. Lahu ma fis-samawati wa ma fil-ard. Man dhal-ladhi yashfa'u 'indahu illa bi-idhnih. Ya'lamu ma bayna aydihim wa ma khalfahum, wa la yuhituna bi-shay'in min 'ilmihi illa bima sha'. Wasi'a kursiyyuhus-samawati wal-ard, wa la ya'uduhu hifzuhuma, wa huwal-'Aliyyul-'Azim.",
         "Allah: there is no god but Him, the Ever-Living, the Sustainer of all. Neither drowsiness nor sleep overtakes Him. To Him belongs all that is in the heavens and the earth. Who can intercede with Him except by His permission? He knows what is before them and what is behind them, and they grasp nothing of His knowledge except what He wills. His Kursi extends over the heavens and the earth, guarding them does not tire Him, and He is the Most High, the Most Great."),
"سورة الإخلاص، وسورة الفلق، وسورة الناس": ("Qul huwa Allahu ahad... / Qul a'udhu bi Rabbil-falaq... / Qul a'udhu bi Rabbin-nas...", "The last three surahs of the Quran: al-Ikhlas (112), al-Falaq (113) and an-Nas (114)."),
"لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، يُحْيِي وَيُمِيتُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ": ("La ilaha illallahu wahdahu la sharika lah, lahul-mulku wa lahul-hamd, yuhyi wa yumit, wa huwa 'ala kulli shay'in qadir", "There is no god but Allah alone, with no partner. His is the kingdom and His is the praise. He gives life and causes death, and He has power over everything."),
}
QUNUT_TL = ("Allahumma-hdini fiman hadayt, wa 'afini fiman 'afayt, wa tawallani fiman tawallayt, wa barik li fima a'tayt, wa qini sharra ma qadayt, fa innaka taqdi wa la yuqda 'alayk, wa innahu la yadhillu man walayt, tabarakta Rabbana wa ta'alayt.",
            "O Allah, guide me among those You guide, give me well-being among those You give well-being, take care of me among those You take care of, bless me in what You give, and protect me from the evil of what You decree. You decree and nothing is decreed over You. Whoever You take as a friend is never humbled. Blessed and High are You, our Lord.")

def jsq(t, q):
    return q + t.replace('\\', '\\\\').replace(q, '\\' + q) + q

def build(lang):
    out = s
    for x in sorted(items, key=lambda x: -x['a']):
        orig, tr = x['t'], x['tr']
        if lang == 'ar' or (lang == 'eg' and tr['eg'] in (None, '__TODO__')):
            new = tr['ar'] if tr['ar'] is not None else orig
        elif lang == 'eg':
            new = tr['eg']
        else:
            new = orig if tr['en'] == K or tr['en'] == '__QUNUT__' else tr['en']
        if new == orig:
            continue
        if x['k'] == 'js':
            new = jsq(new, x['q'])
        out = out[:x['a']] + new + out[x['b']:]
    return out

ar = build('ar')
en = build('en')
eg = build('eg').replace('<html lang="ar" dir="rtl">', '<html lang="ar-EG" dir="rtl">', 1)
assert '<html lang="ar-EG"' in eg

# site navigation bar, footer and shared assets (src/site/layout.py)
sys.path.insert(0, os.path.join(ROOT, 'src', 'site'))
import layout

def common(h, lang, page='salah', redirect=False):
    h = h.replace('<style>', layout.head(lang, page, redirect) + '<style>', 1)
    h = h.replace('<body>\n', '<body>\n' + layout.nav(lang, page), 1)
    h = h.replace('<main class="wrap">', '<main id="content" class="wrap">', 1)
    h = h.replace('</footer>\n', '</footer>\n' + layout.footer(lang, page), 1)
    return h

# The guide is two pages: the basics, and the reference views moved to /salah/more/.
# Both come from the one source; each keeps its views and tabs and links to the other.
VIEWS = {'salah': ['steps', 'prayers', 'adhkar'], 'salah_more': ['sahw', 'cases', 'jamaah', 'rules']}
OTHER_TAB = {('salah', 'ar'): 'أسئلة شائعة: نسيت؟ تأخرت؟', ('salah', 'en'): 'Common questions: forgot? late?',
             ('salah_more', 'ar'): 'العودة إلى: كيف تصلي', ('salah_more', 'en'): 'Back to how to pray',
             ('salah', 'eg'): 'أسئلة بتتكرر: نسيت؟ اتأخرت؟', ('salah_more', 'eg'): 'ارجع لـ: إزاي تصلي'}

def split(h, lang, page):
    other = 'salah_more' if page == 'salah' else 'salah'
    for v in VIEWS[other]:
        a = h.index('<section class="view" id="v-' + v + '"')
        ends = [i for i in (h.find('\n  <section class="view"', a + 1), h.index('\n</main>', a)) if i > 0]
        h = h[:a] + h[min(ends) + 1:]
        h = re.sub(r'\s*<button class="tab" role="tab" data-view="' + v + '">.*?</button>', '', h, count=1)
    link = '<a class="tab tab-other" href="' + layout.PAGES[other][lang] + '" data-other>' + OTHER_TAB[(page, lang)] + '</a>'
    return h.replace('\n  </nav>\n</header>', '\n    ' + link + '\n  </nav>\n</header>', 1).replace('</style>', '.tab-other{text-decoration:underline;text-underline-offset:3px}\n</style>', 1)

en = en.replace('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">', 1)
assert '<html lang="en" dir="ltr">' in en

# English: show transliteration and meaning under every Arabic phrase said in prayer
tlmap = {}
for k, v in TL.items():
    tlmap[k] = v
js_tl = 'var TL=' + json.dumps({k: list(v) for k, v in tlmap.items() if k not in ('FATIHA', 'TASHAHHUD', 'IBRAHIMIYYA', 'AYAH')}, ensure_ascii=False) + ';'
three = 'TL[FATIHA]=' + json.dumps(list(TL['FATIHA'])) + ';TL[TASHAHHUD]=' + json.dumps(list(TL['TASHAHHUD'])) + ';TL[IBRAHIMIYYA]=' + json.dumps(list(TL['IBRAHIMIYYA'])) + ';\n'
js_tl += 'function tlHtml(t){var v=TL[t];if(!v){for(var k in TL){if(k.length>40&&t.indexOf(k.slice(0,30))===0){v=TL[k];break;}}}return v?\'<p class="tl">\'+esc(v[0])+\'</p><p class="mean"><b>Meaning: </b>\'+esc(v[1])+\'</p>\':"";}\n'
ayah_ar = AYAH_AR
js_tl += 'TL[' + json.dumps(ayah_ar, ensure_ascii=False) + ']=' + json.dumps(list(TL['AYAH'])) + ';\n'
a = en.index('function dhikr(d){')
en = en[:a] + js_tl + en[a:]
b = en.index('var IBRAHIMIYYA=')
b = en.index(';\n', b) + 2
en = en[:b] + three + en[b:]
old = "'<p class=\"ar\">'+esc(d.t)+'</p>"
assert en.count(old) == 1
en = en.replace(old, "'<p class=\"ar\">'+esc(d.t)+'</p>'+tlHtml(d.t)+'", 1)
old2 = "'<p class=\"ar\">'+esc(a.t)+'</p>"
assert en.count(old2) == 1
en = en.replace(old2, "'<p class=\"ar\">'+esc(a.t)+'</p>'+tlHtml(a.t)+'", 1)
# qunut is static html
qa = QUNUT_AR
en = en.replace(qa + '</p>', qa + '</p><p class="tl">' + QUNUT_TL[0] + '</p><p class="mean"><b>Meaning: </b>' + QUNUT_TL[1] + '</p>', 1)
# search: case-insensitive
en = en.replace('function norm(s){return s.replace(', 'function norm(s){return s.toLowerCase().replace(', 1)
EN_CSS = '.hadith{font-family:inherit;font-style:italic}.dhikr .ar{direction:rtl;text-align:right}.dhikr .tl{margin:.5rem 0 0;font-style:italic;font-weight:600;line-height:1.6}.dhikr .mean{margin:.35rem 0 0;color:var(--muted);line-height:1.6}'
en = en.replace('</style>', EN_CSS + '\n</style>', 1)

left = re.findall(r'[\u0600-\u06FF][^<>"]{0,40}', re.sub(r'<p class="ar">.*?</p>', '', en, flags=re.S))

# search engines and sharing
def seo(h, lang, url, page='salah'):
    if page == 'salah_more':
        title, desc = {'ar': ('أسئلة شائعة عن الصلاة: نسيت؟ تأخرت؟ | دين يسر', 'ماذا تفعل إذا نسيت شيئا في صلاتك، أو تأخرت عن الإمام، والحالات الخاصة كالمرض والسفر، وشروط الصلاة وأركانها وواجباتها ومبطلاتها، بالأدلة وأقوال المذاهب.'),
                       'eg': ('أسئلة بتتكرر عن الصلاة: نسيت؟ اتأخرت؟ | دين يسر', 'تعمل إيه لو نسيت حاجة في صلاتك، أو اتأخرت على الإمام، والحالات الخاصة زي المرض والسفر، وشروط الصلاة وأركانها وواجباتها ومبطلاتها، بالأدلة وأقوال المذاهب.'),
                       'en': ('Common Prayer Questions: Forgot? Late? | Deen Yusr', 'Prostration of forgetfulness (sahw) step by step, a calculator for joining the prayer late, special cases like illness and travel, and the conditions, pillars and obligations of prayer, with proofs and the views of the schools.')}[lang]
    elif lang == 'eg':
        title, desc = 'إزاي تصلي زي ما النبي ﷺ صلّى | دين يسر', 'دليل تفاعلي سهل لصفة الصلاة خطوة بخطوة برسوم متحركة، وتقول إيه في كل ركن، وسجود السهو، والمسبوق، والحالات الخاصة، بالأدلة وأقوال المذاهب.'
    elif lang == 'ar':
        title, desc = 'كيف تصلي كما صلّى النبي ﷺ | دين يسر', 'دليل تفاعلي مبسّط لصفة الصلاة خطوة بخطوة مع رسوم متحركة، وماذا تقول في كل ركن، وسجود السهو، والمسبوق، والحالات الخاصة، بالأدلة وأقوال المذاهب.'
    else:
        title, desc = 'How to Pray, the Way the Prophet Prayed | Deen Yusr', 'A simple, interactive step-by-step prayer guide with animations, what to say in each position with transliteration, forgetting (sahw), joining late, and special cases, with proofs and the views of the schools.'
    tags = ('<meta name="description" content="' + desc + '">\n'
            '<link rel="canonical" href="' + url + '">\n'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Deen Yusr">\n'
            '<meta property="og:title" content="' + title + '"><meta property="og:description" content="' + desc + '">\n'
            '<meta property="og:url" content="' + url + '"><meta property="og:locale" content="' + layout.LOCALE[lang] + '">\n'
            '<meta name="theme-color" content="#1E3F7A">\n'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n')
    h = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', h, count=1, flags=re.S)
    return h.replace('</title>', '</title>\n' + tags, 1)

# /salah/ sends visitors who chose English to /salah/en; ar.html never redirects
os.makedirs(os.path.join(OUT, 'more'), exist_ok=True)
pages = []
for page in ('salah', 'salah_more'):
    a, e, g = split(ar, 'ar', page), split(en, 'en', page), split(eg, 'eg', page)
    base = '' if page == 'salah' else 'more/'
    pages += [(base + 'index.html', common(a, 'ar', page, redirect=True), 'ar', page),
              (base + 'en.html', common(e, 'en', page), 'en', page),
              (base + 'eg.html', common(g, 'eg', page), 'eg', page)]
    if page == 'salah':
        pages.append(('ar.html', common(a, 'ar', page), 'ar', page))
for name, html, lang, page in pages:
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(seo(html, lang, SITE + layout.PAGES[page][lang], page))
print('built public/salah: ' + ', '.join(n for n, *_ in pages) + ' (arabic left in en outside prayer text: %d)' % len(left))
