"""Build the tayammum guide: public/tayammum/index.html (Arabic, sends visitors who chose English to
/tayammum/en), ar.html and en.html. Content for both languages lives in this file. It reuses the wudu
guide's styles, step cards, poses and player (src/wudu/), so check the wudu guide after editing those.
Run from anywhere: python3 src/tayammum/build.py (src/site/build.py runs it too).
"""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src', 'site'))
from layout import PAGES, PUBLIC, SITE, egify, page

W = runpy.run_path(os.path.join(ROOT, 'src', 'wudu', 'build.py'))  # not __main__: loads without building
e, step_html, CSS = W['e'], W['step_html'], W['CSS']

VERSE = 'فَلَمْ تَجِدُوا مَاءً فَتَيَمَّمُوا صَعِيدًا طَيِّبًا فَامْسَحُوا بِوُجُوهِكُمْ وَأَيْدِيكُم مِّنْهُ'
LINK = 'color:var(--lapis);font-weight:700'

UI = {
    'ar': {
        'title': 'كيف تتيمم إذا لم تجد الماء | دين يسر',
        'desc': 'دليل مبسّط للتيمم مع رسوم متحركة: متى تتيمم بدل الوضوء أو الغسل، وكيف تتيمم خطوة بخطوة، وما يُبطله، بالأدلة وأقوال المذاهب الأربعة.',
        'h1': 'كيف تتيمم',
        'lead': 'التيمم أن تمسح وجهك ويديك بتراب طاهر. تفعله بدل الوضوء أو بدل الغسل، إذا لم تجد الماء أو كان الماء يضرّك.',
        'verse_src': 'سورة المائدة، الآية ٦', 'verse_tr': '',
        'when': 'متى تتيمم؟',
        'when_list': ['إذا لم تجد الماء بعد أن تبحث عنه.', 'إذا كان الماء يضرّك، مثل مرض يزيد بالماء، أو برد شديد ولا تستطيع تسخين الماء.',
                      'تتيمم بتراب أو أرض طاهرة. ويجوز أن تضرب بيديك على جدار عليه غبار.'],
        'when_ev': ['تيمّم عمرو بن العاص رضي الله عنه في ليلة شديدة البرد خوفا على نفسه، فضحك النبي ﷺ ولم يقل شيئا. أبو داود (334).',
                    'تيمّم النبي ﷺ على جدار. البخاري (337)، مسلم (369).'],
        'when_note': 'يجوز التيمم بالتراب فقط عند الشافعية والحنابلة، ويجوز بكل ما هو من الأرض، مثل الرمل والحجر، عند الحنفية والمالكية.',
        'both': 'التيمم يقوم مقام الوضوء ومقام الغسل. الطريقة واحدة، وتختلف النية فقط.',
        'both_ev': 'كان عمار بن ياسر رضي الله عنه جُنُبا ولم يجد الماء، فعلّمه النبي ﷺ التيمم. البخاري (338)، مسلم (368).',
        'steps': 'التيمم خطوة بخطوة',
        'ends': 'ما يُبطل التيمم',
        'ends_list': ['كل ما ينقض الوضوء يُبطل التيمم.', 'إذا وجدت الماء واستطعت استعماله، بطل التيمم. توضأ أو اغتسل.'],
        'ends_ev': '«إن الصعيد الطيب وضوء المسلم وإن لم يجد الماء عشر سنين، فإذا وجد الماء فليُمسّه بشرته». أبو داود (332)، الترمذي (124).',
        'refs': 'الدليل والتفصيل', 'note': 'أقوال المذاهب: ',
        'see': [('wudu', 'دليل الوضوء'), ('ghusl', 'دليل الغسل')], 'see_t': 'تعلّم أيضا: ',
        'next': 'الخطوة التالية: الصلاة', 'next_text': 'تيمّمت؟ تعلّم الصلاة خطوة بخطوة.',
        'go': 'دليل الصلاة',
        'refs_note': 'أقوال المذاهب في هذه الصفحة من الموسوعة الفقهية الكويتية (مادة: تيمم).',
    },
    'en': {
        'title': 'How to Do Tayammum When There Is No Water | Deen Yusr',
        'desc': 'A simple tayammum guide with animations: when to do it in place of wudu or ghusl, how to do it step by step, and what ends it, with proofs and the views of the four schools.',
        'h1': 'How to do tayammum',
        'lead': 'Tayammum means wiping your face and hands with clean earth. You do it in place of wudu or ghusl, when you have no water or water would harm you.',
        'verse_src': 'Surah al-Ma\'idah 5:6',
        'verse_tr': '“and you find no water, then use clean earth and wipe your faces and hands with it.”',
        'when': 'When do you do tayammum?',
        'when_list': ['When you cannot find water after looking for it.', 'When water would harm you, like an illness that water makes worse, or bitter cold when you cannot warm the water.',
                      'Use clean earth or soil. You may also strike a wall that has dust on it.'],
        'when_ev': ['\'Amr ibn al-\'As did tayammum on a bitterly cold night, fearing for himself, and the Prophet ﷺ laughed and said nothing. Abu Dawud (334).',
                    'The Prophet ﷺ did tayammum on a wall. al-Bukhari (337), Muslim (369).'],
        'when_note': 'Only dust may be used for the Shafi\'is and Hanbalis. Anything from the earth, like sand or stone, may be used for the Hanafis and Malikis.',
        'both': 'Tayammum takes the place of wudu and of ghusl. The way is the same; only the intention changes.',
        'both_ev': '\'Ammar ibn Yasir needed ghusl and found no water, so the Prophet ﷺ taught him tayammum. al-Bukhari (338), Muslim (368).',
        'steps': 'Tayammum, step by step',
        'ends': 'What ends tayammum',
        'ends_list': ['Everything that breaks wudu ends tayammum.', 'When you find water and can use it, tayammum ends. Make wudu or ghusl.'],
        'ends_ev': '"Clean earth is the wudu of the Muslim, even if he finds no water for ten years. When he finds water, let him put it on his skin." Abu Dawud (332), at-Tirmidhi (124).',
        'refs': 'Proof and details', 'note': 'The schools: ',
        'see': [('wudu', 'Wudu guide'), ('ghusl', 'Ghusl guide')], 'see_t': 'Also learn: ',
        'next': 'Next step: prayer', 'next_text': 'Done with tayammum? Learn the prayer step by step.',
        'go': 'Prayer guide',
        'refs_note': 'The views of the schools on this page are from al-Mawsu\'a al-Fiqhiyya al-Kuwaitiyya (entry: tayammum).',
    },
}

# seq: animation in src/wudu/player.js; cam: 'up' frames the head, 'mid' the chest and hands, '' the whole body
STEPS = [
    {'seq': 'intend', 'cam': '', 'badge': 'fard',
     'ar': {'t': 'انوِ التيمم',
            'do': ['انوِ بقلبك أنك تتيمم بدل الوضوء، أو بدل الغسل.'],
            'ev': ['«إنما الأعمال بالنيات». البخاري (1)، مسلم (1907).'],
            'note': 'النية فرض في التيمم عند المذاهب الأربعة، حتى عند الحنفية الذين يجعلونها سنة في الوضوء.'},
     'en': {'t': 'Intend tayammum',
            'do': ['Intend in your heart that you are doing tayammum in place of wudu, or in place of ghusl.'],
            'ev': ['"Actions are only by intentions." al-Bukhari (1), Muslim (1907).'],
            'note': 'The intention is required for tayammum in all four schools, even for the Hanafis, who make it Sunnah in wudu.'}},
    {'seq': 'strike', 'cam': '', 'badge': 'diff',
     'ar': {'t': 'اضرب بكفيك الأرض',
            'do': ['اضرب بباطن كفيك على الأرض أو الجدار مرة واحدة.', 'ثم انفخ فيهما نفخا خفيفا حتى يقلّ التراب.'],
            'ev': ['قال النبي ﷺ لعمار رضي الله عنه: «إنما كان يكفيك هكذا»، فضرب بكفيه الأرض ونفخ فيهما، ثم مسح بهما وجهه وكفيه. البخاري (338)، مسلم (368).'],
            'note': 'تكفي ضربة واحدة للوجه والكفين عند المالكية والحنابلة. وعند الحنفية والشافعية ضربتان: واحدة للوجه، وواحدة لليدين إلى المرفقين.'},
     'en': {'t': 'Strike the earth with your palms',
            'do': ['Strike the ground or a wall once with the inside of your palms.', 'Then blow on them lightly so there is less dust.'],
            'ev': ['The Prophet ﷺ said to \'Ammar: "This would have been enough for you," and he struck the ground with his palms, blew on them, then wiped his face and hands with them. al-Bukhari (338), Muslim (368).'],
            'note': 'One strike for the face and hands is enough for the Malikis and Hanbalis. For the Hanafis and Shafi\'is there are two strikes: one for the face, and one for the arms up to the elbows.'}},
    {'seq': 'wipeFace', 'cam': 'up', 'badge': 'fard',
     'ar': {'t': 'امسح وجهك',
            'do': ['امسح وجهك كله بكفيك مرة واحدة.'],
            'ev': ['﴿فَامْسَحُوا بِوُجُوهِكُمْ وَأَيْدِيكُم مِّنْهُ﴾ المائدة: ٦.']},
     'en': {'t': 'Wipe your face',
            'do': ['Wipe your whole face with your palms, once.'],
            'ev': ['"Wipe your faces and your hands with it." al-Ma\'idah 5:6.']}},
    {'seq': 'wipeHands', 'cam': 'mid', 'badge': 'diff',
     'ar': {'t': 'امسح كفيك',
            'do': ['امسح ظهر كفك اليمنى بباطن اليسرى.', 'ثم امسح ظهر كفك اليسرى بباطن اليمنى.'],
            'ev': ['في حديث عمار: ثم مسح بهما وجهه وكفيه. البخاري (338)، مسلم (368).'],
            'note': 'يجب مسح الكفين إلى الرسغين عند المالكية والحنابلة، ويُسنّ عند المالكية أن تكمل إلى المرفقين. ويجب مسح اليدين إلى المرفقين عند الحنفية والشافعية.'},
     'en': {'t': 'Wipe your hands',
            'do': ['Wipe the back of your right hand with the inside of your left.', 'Then wipe the back of your left hand with the inside of your right.'],
            'ev': ['In the hadith of \'Ammar: then he wiped his face and hands with them. al-Bukhari (338), Muslim (368).'],
            'note': 'Wiping the hands up to the wrists is required for the Malikis and Hanbalis, and the Malikis recommend going on to the elbows. Wiping up to the elbows is required for the Hanafis and Shafi\'is.'}},
]


def body(lang):
    u = UI[lang]
    tr = '<p class="verse-tr">' + u['verse_tr'] + '</p>' if u['verse_tr'] else ''
    ul = lambda xs: '<ul>' + ''.join('<li>' + e(x) + '</li>' for x in xs) + '</ul>'
    see = ' · '.join('<a href="' + PAGES[p][lang] + '" style="' + LINK + '">' + t + '</a>' for p, t in u['see'])
    return ('<header class="hero wrap"><h1>' + u['h1'] + '</h1><p class="lead">' + u['lead'] + '</p>'
            '<p class="verse" lang="ar">﴿' + VERSE + '﴾</p>' + tr + '<p class="src">' + u['verse_src'] + '</p></header>\n'
            '<main id="content" class="wrap">\n'
            '<h2 class="sec" id="when">' + u['when'] + '</h2><div class="card">' + ul(u['when_list']) +
            '<div class="tip">' + e(u['both']) + '<p class="src">' + e(u['both_ev']) + '</p></div>'
            '<details><summary>' + u['refs'] + '</summary>' + ''.join('<p class="ev">' + e(x) + '</p>' for x in u['when_ev'])
            + '<p class="note"><b>' + u['note'] + '</b>' + e(u['when_note']) + '</p></details></div>\n'
            '<h2 class="sec" id="steps">' + u['steps'] + '</h2>\n' + ''.join(step_html(i, s, lang) for i, s in enumerate(STEPS)) +
            '<h2 class="sec" id="ends">' + u['ends'] + '</h2><div class="card">' + ul(u['ends_list'])
            + '<p class="ev">' + e(u['ends_ev']) + '</p><p style="margin:12px 0 0">' + u['see_t'] + see + '</p></div>\n'
            '<a class="card next" href="' + PAGES['salah'][lang] + '"><h2 class="sec" style="margin:0">' + u['next'] + '</h2><p style="margin:6px 0 0">' + u['next_text'] + '</p>'
            '<span class="go">' + u['go'] + '</span></a>\n'
            '<p class="small">' + u['refs_note'] + '</p>\n</main>\n' + W['scripts']())


# Egyptian Arabic: the Fusha content with each string swapped through eg.json (layout.egify)
eg, eg_done = egify(os.path.join(HERE, 'eg.json'))
UI['eg'] = eg(UI['ar'])
for s in STEPS:
    s['eg'] = eg(s['ar'])
eg_done()

out = os.path.join(PUBLIC, 'tayammum')
os.makedirs(out, exist_ok=True)
for name, lang, redirect in (('index.html', 'ar', True), ('ar.html', 'ar', False), ('en.html', 'en', False), ('eg.html', 'eg', False)):
    u = UI[lang]
    open(os.path.join(out, name), 'w', encoding='utf-8').write(
        page(lang, u['title'], u['desc'], SITE + PAGES['tayammum'][lang], body(lang), 'tayammum', redirect=redirect, extra_head=CSS))
print('built public/tayammum: index.html, ar.html, en.html, eg.html')
