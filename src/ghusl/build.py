"""Build the ghusl guide: public/ghusl/index.html (Arabic, sends visitors who chose English to /ghusl/en),
ar.html and en.html. Content for both languages lives in this file. It reuses the wudu guide's styles and
step cards (src/wudu/build.py). No figure: ghusl is done without clothes, so the steps are text only.
Run from anywhere: python3 src/ghusl/build.py (src/site/build.py runs it too).
"""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src', 'site'))
from layout import PAGES, PUBLIC, SITE, egify, page

W = runpy.run_path(os.path.join(ROOT, 'src', 'wudu', 'build.py'))  # not __main__: loads without building
e, step_html, CSS = W['e'], W['step_html'], W['CSS']

VERSE = 'وَإِن كُنتُمْ جُنُبًا فَاطَّهَّرُوا'
LINK = 'color:var(--lapis);font-weight:700'

UI = {
    'ar': {
        'title': 'كيف تغتسل: الغسل خطوة بخطوة | دين يسر',
        'desc': 'دليل مبسّط للغسل: متى يجب، وكيف تغتسل خطوة بخطوة كما اغتسل النبي ﷺ، بالأدلة وأقوال المذاهب الأربعة.',
        'h1': 'كيف تغتسل',
        'lead': 'الغسل أن تغسل جسمك كله بالماء بنية الطهارة. وبعض الأشياء تجعل الغسل واجبا عليك قبل أن تصلي.',
        'verse_src': 'سورة المائدة، الآية ٦', 'verse_tr': '',
        'when': 'متى يجب الغسل؟',
        'when_lead': 'إذا حدث لك شيء من هذه الأشياء، فاغتسل قبل أن تصلي. ويُسمّى الشخص في هذه الحالة «جُنُبا».',
        'agreed': 'باتفاق المذاهب', 'differ': 'فيه خلاف',
        'friday': 'غسل يوم الجمعة سنة عند المذاهب الأربعة: «إذا جاء أحدكم الجمعة فليغتسل». البخاري (877)، مسلم (844).',
        'ghusl': 'الغسل خطوة بخطوة',
        'ghusl_min': 'أقل غسل صحيح: أن تنوي، ثم يصل الماء إلى جسمك كله وشعرك. والخطوات التالية هي الغسل الكامل، كما اغتسل النبي ﷺ.',
        'ghusl_note': 'المضمضة والاستنشاق فرض في الغسل عند الحنفية والحنابلة، وسنة عند المالكية والشافعية. ودلك الجسم باليد فرض عند المالكية، وسنة عند غيرهم.',
        'braids': 'الفتاة ذات الضفائر لا يلزمها أن تفكّها في غسل الجنابة. يكفي أن يصل الماء إلى جذور الشعر. مسلم (330).',
        'tay': 'لا تجد الماء، أو الماء يضرّك؟ تعلّم التيمم.',
        'note': 'أقوال المذاهب: ',
        'next': 'الخطوة التالية: الصلاة', 'next_text': 'اغتسلت؟ تعلّم الصلاة خطوة بخطوة.',
        'go': 'دليل الصلاة',
        'refs_note': 'أقوال المذاهب في هذه الصفحة من الموسوعة الفقهية الكويتية (مادة: غسل).',
    },
    'en': {
        'title': 'How to Do Ghusl, Step by Step | Deen Yusr',
        'desc': 'A simple ghusl guide: when it is required, and how to do it step by step the way the Prophet ﷺ did, with proofs and the views of the four schools.',
        'h1': 'How to do ghusl',
        'lead': 'Ghusl means washing your whole body with water, with the intention of becoming pure. Some things make ghusl a must before you pray.',
        'verse_src': 'Surah al-Ma\'idah 5:6',
        'verse_tr': '“And if you are in a state of janabah, then purify yourselves.”',
        'when': 'When do you need ghusl?',
        'when_lead': 'If any of these happens to you, do ghusl before you pray. Being in this state is called janabah.',
        'agreed': 'All schools agree', 'differ': 'The schools differ',
        'friday': 'Ghusl on Friday is Sunnah in the four schools: "When one of you comes to the Friday prayer, let him do ghusl." al-Bukhari (877), Muslim (844).',
        'ghusl': 'Ghusl, step by step',
        'ghusl_min': 'The least ghusl that counts: intend, then make water reach your whole body and hair. The steps below are the complete ghusl, the way the Prophet ﷺ did it.',
        'ghusl_note': 'Rinsing the mouth and nose is required in ghusl for the Hanafis and Hanbalis, and Sunnah for the Malikis and Shafi\'is. Rubbing the body with the hand is required for the Malikis, and Sunnah for the others.',
        'braids': 'A girl with braids does not have to undo them for ghusl after janabah. It is enough that water reaches the roots of the hair. Muslim (330).',
        'tay': 'No water, or water would harm you? Learn tayammum.',
        'note': 'The schools: ',
        'next': 'Next step: prayer', 'next_text': 'Done with ghusl? Learn the prayer step by step.',
        'go': 'Prayer guide',
        'refs_note': 'The views of the schools on this page are from al-Mawsu\'a al-Fiqhiyya al-Kuwaitiyya (entry: ghusl).',
    },
}

WHEN = {
    'ar': [
        ('agreed', 'خروج المني، مثل الاحتلام في النوم، للفتى والفتاة.', 'سألت أم سُليم: هل على المرأة من غسل إذا احتلمت؟ فقال النبي ﷺ: «نعم، إذا رأت الماء». البخاري (282)، مسلم (313).'),
        ('agreed', 'الجماع (العلاقة بين الزوجين)، ولو لم يخرج شيء.', '«إذا جلس بين شُعَبها الأربع ثم جهدها فقد وجب الغسل». البخاري (291)، مسلم (348).'),
        ('agreed', 'انتهاء الحيض، أو انتهاء الدم بعد الولادة.', '«فإذا أدبرت فاغسلي عنك الدم وصلّي». البخاري (228)، مسلم (333).'),
        ('differ', 'الدخول في الإسلام.', 'أسلم قيس بن عاصم فأمره النبي ﷺ أن يغتسل. أبو داود (355)، الترمذي (605). والغسل هنا واجب عند المالكية والحنابلة، ومستحب عند الحنفية والشافعية.'),
    ],
    'en': [
        ('agreed', 'Release of semen, like a wet dream, for boys and girls.', 'Umm Sulaym asked: does a woman have to do ghusl if she has a wet dream? The Prophet ﷺ said: "Yes, if she sees the fluid." al-Bukhari (282), Muslim (313).'),
        ('agreed', 'Intercourse between husband and wife, even if nothing comes out.', '"When he sits between her four limbs and exerts himself, ghusl becomes required." al-Bukhari (291), Muslim (348).'),
        ('agreed', 'The end of a period, or the end of bleeding after birth.', '"When it ends, wash the blood off yourself and pray." al-Bukhari (228), Muslim (333).'),
        ('differ', 'Becoming Muslim.', 'Qays ibn \'Asim became Muslim and the Prophet ﷺ told him to do ghusl. Abu Dawud (355), at-Tirmidhi (605). Here ghusl is required for the Malikis and Hanbalis, and recommended for the Hanafis and Shafi\'is.'),
    ],
}

# text-only steps: no 'seq', so step_html draws no figure; 'link' adds a link to that page under the step
GHUSL = [
    {'badge': 'diff', 'say': 'bismillah',
     'ar': {'t': 'النية والتسمية',
            'do': ['انوِ بقلبك أنك تغتسل لتصبح طاهرا. لا تحتاج أن تقولها بلسانك.', 'قل: «بسم الله».'],
            'ev': ['«إنما الأعمال بالنيات». البخاري (1)، مسلم (1907).'],
            'note': 'النية لازمة لصحة الغسل عند المالكية والشافعية والحنابلة، وهي سنة عند الحنفية.'},
     'en': {'t': 'Intention and "Bismillah"',
            'do': ['Intend in your heart that you are doing ghusl to become pure. You do not need to say it out loud.', 'Say "Bismillah".'],
            'ev': ['"Actions are only by intentions." al-Bukhari (1), Muslim (1907).'],
            'note': 'The intention is needed for ghusl to count for the Malikis, Shafi\'is and Hanbalis, and is Sunnah for the Hanafis.'}},
    {'badge': 'sunna',
     'ar': {'t': 'اغسل كفيك، ثم العورة',
            'do': ['اغسل كفيك ثلاث مرات.', 'ثم اغسل عورتك وأي وسخ على جسمك بيدك اليسرى.'],
            'ev': ['قالت عائشة رضي الله عنها: كان النبي ﷺ إذا اغتسل من الجنابة بدأ فغسل يديه. البخاري (248)، مسلم (316).',
                   'وقالت ميمونة رضي الله عنها: ثم أفرغ بيمينه على شماله فغسل فرجه. البخاري (249)، مسلم (317).']},
     'en': {'t': 'Wash your hands, then your private parts',
            'do': ['Wash your hands three times.', 'Then wash your private parts, and any dirt on your body, with your left hand.'],
            'ev': ['\'A\'ishah said: when the Prophet ﷺ did ghusl after janabah, he began by washing his hands. al-Bukhari (248), Muslim (316).',
                   'Maymunah said: then he poured water with his right hand onto his left and washed his private parts. al-Bukhari (249), Muslim (317).']}},
    {'badge': 'sunna', 'link': 'wudu',
     'ar': {'t': 'توضأ كما تتوضأ للصلاة', 'link': 'افتح دليل الوضوء',
            'do': ['توضأ وضوءا كاملا، كما في دليل الوضوء.', 'ويمكنك أن تؤخّر غسل الرجلين إلى آخر الغسل.'],
            'ev': ['في حديث عائشة: ثم يتوضأ كما يتوضأ للصلاة. البخاري (248)، مسلم (316).',
                   'في حديث ميمونة: ثم تنحّى فغسل رجليه. البخاري (249)، مسلم (317).']},
     'en': {'t': 'Make wudu as you do for prayer', 'link': 'Open the wudu guide',
            'do': ['Make a complete wudu, as in the wudu guide.', 'You may leave washing your feet until the end.'],
            'ev': ['In the hadith of \'A\'ishah: then he made wudu as he did for prayer. al-Bukhari (248), Muslim (316).',
                   'In the hadith of Maymunah: then he moved aside and washed his feet. al-Bukhari (249), Muslim (317).']}},
    {'badge': 'fard',
     'ar': {'t': 'صُبّ الماء على رأسك ثلاث مرات',
            'do': ['أدخل أصابعك المبلولة في شعرك حتى يصل الماء إلى جلد الرأس.', 'ثم صُبّ الماء على رأسك ثلاث مرات.'],
            'ev': ['في حديث عائشة: ثم يُدخل أصابعه في الماء فيخلّل بها أصول شعره، ثم يصبّ على رأسه ثلاث غُرَف بيديه. البخاري (248)، مسلم (316).'],
            'note': 'وصول الماء إلى الشعر وجلد الرأس فرض باتفاق، والتكرار ثلاث مرات سنة.'},
     'en': {'t': 'Pour water over your head three times',
            'do': ['Run your wet fingers through your hair so the water reaches the skin.', 'Then pour water over your head three times.'],
            'ev': ['In the hadith of \'A\'ishah: then he put his fingers in the water and ran them through the roots of his hair, then poured three handfuls over his head. al-Bukhari (248), Muslim (316).'],
            'note': 'Water reaching the hair and the skin of the head is required by all. Doing it three times is Sunnah.'}},
    {'badge': 'fard',
     'ar': {'t': 'اغسل جسمك كله، وابدأ باليمين',
            'do': ['صُبّ الماء على جسمك كله: الجهة اليمنى أولا، ثم اليسرى.', 'تأكّد أن الماء وصل إلى كل مكان: تحت الإبطين، والسُّرّة، وخلف الأذنين، وبين أصابع الرجلين.'],
            'ev': ['في حديث عائشة: ثم يُفيض الماء على جلده كله. البخاري (248)، مسلم (316).',
                   'كان النبي ﷺ يحب البدء باليمين في طهوره. البخاري (168)، مسلم (268).']},
     'en': {'t': 'Wash your whole body, right side first',
            'do': ['Pour water over your whole body: the right side first, then the left.', 'Make sure the water reaches everywhere: under the arms, the belly button, behind the ears and between the toes.'],
            'ev': ['In the hadith of \'A\'ishah: then he poured water over all of his skin. al-Bukhari (248), Muslim (316).',
                   'The Prophet ﷺ liked to start with the right in his purification. al-Bukhari (168), Muslim (268).']}},
]


def body(lang):
    u = UI[lang]
    tr = '<p class="verse-tr">' + u['verse_tr'] + '</p>' if u['verse_tr'] else ''
    h = ('<header class="hero wrap"><h1>' + u['h1'] + '</h1><p class="lead">' + u['lead'] + '</p>'
         '<p class="verse" lang="ar">﴿' + VERSE + '﴾</p>' + tr + '<p class="src">' + u['verse_src'] + '</p></header>\n'
         '<main id="content" class="wrap">\n'
         '<h2 class="sec" id="when">' + u['when'] + '</h2><div class="card breaks"><p style="margin-top:0">' + u['when_lead'] + '</p><ul>')
    for kind, what, why in WHEN[lang]:
        h += '<li><b>' + e(what) + '</b> <span class="badge' + ('' if kind == 'agreed' else ' diff') + '">' + u[kind] + '</span><p class="ev">' + e(why) + '</p></li>'
    h += ('</ul><div class="tip">' + e(u['friday']) + '</div></div>\n'
          '<h2 class="sec" id="steps">' + u['ghusl'] + '</h2><div class="card"><p style="margin:0">' + e(u['ghusl_min']) + '</p>'
          '<p class="note"><b>' + u['note'] + '</b>' + e(u['ghusl_note']) + '</p><p class="note">' + e(u['braids']) + '</p></div>\n'
          + ''.join(step_html(i, s, lang) for i, s in enumerate(GHUSL)) +
          '<p class="card"><a href="' + PAGES['tayammum'][lang] + '" style="' + LINK + '">' + u['tay'] + '</a></p>\n'
          '<a class="card next" href="' + PAGES['salah'][lang] + '"><h2 class="sec" style="margin:0">' + u['next'] + '</h2><p style="margin:6px 0 0">' + u['next_text'] + '</p>'
          '<span class="go">' + u['go'] + '</span></a>\n'
          '<p class="small">' + u['refs_note'] + '</p>\n</main>\n')
    return h


# Egyptian Arabic: the Fusha content with each string swapped through eg.json (layout.egify)
eg, eg_done = egify(os.path.join(HERE, 'eg.json'))
UI['eg'] = eg(UI['ar'])
WHEN['eg'] = eg(WHEN['ar'])
for s in GHUSL:
    s['eg'] = eg(s['ar'])
eg_done()

out = os.path.join(PUBLIC, 'ghusl')
os.makedirs(out, exist_ok=True)
for name, lang, redirect in (('index.html', 'ar', True), ('ar.html', 'ar', False), ('en.html', 'en', False), ('eg.html', 'eg', False)):
    u = UI[lang]
    open(os.path.join(out, name), 'w', encoding='utf-8').write(
        page(lang, u['title'], u['desc'], SITE + PAGES['ghusl'][lang], body(lang), 'ghusl', redirect=redirect, extra_head=CSS))
print('built public/ghusl: index.html, ar.html, en.html, eg.html')
