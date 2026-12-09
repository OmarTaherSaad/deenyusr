"""Build the ghusl and tayammum guide: public/ghusl/index.html (Arabic, sends visitors who chose English
to /ghusl/en), ar.html and en.html. Content for both languages lives in this file. It reuses the wudu
guide's styles, step cards, poses and player (src/wudu/), so check the wudu guide after editing those.
Run from anywhere: python3 src/ghusl/build.py (src/site/build.py runs it too).
"""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src', 'site'))
from layout import PAGES, PUBLIC, SITE, page

W = runpy.run_path(os.path.join(ROOT, 'src', 'wudu', 'build.py'))  # not __main__: loads without building
e, step_html, CSS = W['e'], W['step_html'], W['CSS']

VERSE = 'وَإِن كُنتُمْ جُنُبًا فَاطَّهَّرُوا'
TAY_VERSE = 'فَلَمْ تَجِدُوا مَاءً فَتَيَمَّمُوا صَعِيدًا طَيِّبًا فَامْسَحُوا بِوُجُوهِكُمْ وَأَيْدِيكُم مِّنْهُ'

UI = {
    'ar': {
        'title': 'الغسل والتيمم: كيف تغتسل وكيف تتيمم | دين يسر',
        'desc': 'دليل مبسّط للغسل والتيمم خطوة بخطوة مع رسوم متحركة: متى يجب الغسل، وكيف تغتسل، ومتى وكيف تتيمم إذا لم تجد الماء، بالأدلة وأقوال المذاهب الأربعة.',
        'h1': 'الغسل والتيمم',
        'lead': 'الغسل أن تغسل جسمك كله بالماء بنية الطهارة. والتيمم يقوم مقام الوضوء والغسل إذا لم تجد الماء أو لم تستطع استعماله.',
        'verse_src': 'سورة المائدة، الآية ٦', 'verse_tr': '',
        'jump': [('#when', 'متى يجب الغسل؟'), ('#ghusl', 'كيف تغتسل'), ('#tayammum', 'التيمم')],
        'when': 'متى يجب الغسل؟',
        'when_lead': 'إذا حدث شيء من هذه الأشياء وجب عليك الغسل قبل أن تصلي.',
        'agreed': 'باتفاق المذاهب', 'differ': 'فيه خلاف',
        'friday': 'غسل الجمعة سنة عند المذاهب الأربعة: «إذا جاء أحدكم الجمعة فليغتسل». البخاري (877)، مسلم (844).',
        'ghusl': 'كيف تغتسل خطوة بخطوة',
        'ghusl_min': 'أقل الغسل الصحيح: أن تنوي، ثم يصل الماء إلى جسمك كله وشعرك. والخطوات التالية هي الغسل الكامل كما اغتسل النبي ﷺ.',
        'ghusl_note': 'المضمضة والاستنشاق فرض في الغسل عند الحنفية والحنابلة، وسنة عند المالكية والشافعية. ودلك الجسم باليد فرض عند المالكية، وسنة عند غيرهم.',
        'braids': 'الفتاة ذات الضفائر لا يلزمها أن تنقضها في غسل الجنابة، بل يكفي أن يصل الماء إلى أصول الشعر. مسلم (330).',
        'tayammum': 'التيمم', 'tay_lead': 'التيمم مسح الوجه واليدين بتراب طاهر، بدل الوضوء أو الغسل.',
        'tay_src': 'سورة المائدة، الآية ٦',
        'tay_when': 'متى تتيمم؟',
        'tay_when_list': ['إذا لم تجد الماء بعد أن تبحث عنه.', 'إذا كان الماء يضرّك، مثل مرض يزيد بالماء، أو برد شديد لا تجد ما تسخّن به الماء.',
                          'تتيمم بتراب أو أرض طاهرة. ويجوز أن تضرب بيديك على جدار عليه غبار.'],
        'tay_when_ev': ['تيمّم عمرو بن العاص رضي الله عنه في ليلة شديدة البرد خوفا على نفسه، فضحك النبي ﷺ ولم يقل شيئا. أبو داود (334).',
                        'تيمّم النبي ﷺ على جدار. البخاري (337)، مسلم (369).'],
        'tay_when_note': 'يجوز التيمم بالتراب فقط عند الشافعية والحنابلة، وبكل ما كان من جنس الأرض كالرمل والحجر عند الحنفية والمالكية.',
        'tay_steps': 'كيف تتيمم',
        'tay_breaks': 'ما يُبطل التيمم',
        'tay_breaks_list': ['كل ما ينقض الوضوء يُبطل التيمم.', 'إذا وجدت الماء وقدرت على استعماله، بطل التيمم، وعليك أن تتوضأ أو تغتسل.'],
        'tay_breaks_ev': '«إن الصعيد الطيب وضوء المسلم وإن لم يجد الماء عشر سنين، فإذا وجد الماء فليُمسّه بشرته». أبو داود (332)، الترمذي (124).',
        'refs': 'الدليل والتفصيل', 'note': 'أقوال المذاهب: ',
        'next': 'الخطوة التالية: الوضوء', 'next_text': 'الوضوء جزء من الغسل الكامل. تعلّمه خطوة بخطوة.',
        'go': 'دليل الوضوء',
        'refs_note': 'أقوال المذاهب في هذه الصفحة من الموسوعة الفقهية الكويتية (مادة: غسل، ومادة: تيمم).',
    },
    'en': {
        'title': 'Ghusl and Tayammum: How to Bathe and How to Wipe | Deen Yusr',
        'desc': 'A simple step-by-step guide to ghusl and tayammum with animations: when ghusl is required, how to do it, and when and how to do tayammum without water, with proofs and the views of the four schools.',
        'h1': 'Ghusl and tayammum',
        'lead': 'Ghusl means washing your whole body with water, with the intention of purity. Tayammum takes the place of wudu and ghusl when you have no water or cannot use it.',
        'verse_src': 'Surah al-Ma\'idah 5:6',
        'verse_tr': '“And if you are in a state of major impurity, then purify yourselves.”',
        'jump': [('#when', 'When is ghusl required?'), ('#ghusl', 'How to do ghusl'), ('#tayammum', 'Tayammum')],
        'when': 'When is ghusl required?',
        'when_lead': 'If any of these happens, you must do ghusl before you pray.',
        'agreed': 'All schools agree', 'differ': 'The schools differ',
        'friday': 'Ghusl for Friday prayer is Sunnah in the four schools: "When one of you comes to the Friday prayer, let him do ghusl." al-Bukhari (877), Muslim (844).',
        'ghusl': 'How to do ghusl, step by step',
        'ghusl_min': 'The least valid ghusl: intend, then make water reach your whole body and hair. The steps below are the complete ghusl, the way the Prophet ﷺ did it.',
        'ghusl_note': 'Rinsing the mouth and nose is required in ghusl for the Hanafis and Hanbalis, and Sunnah for the Malikis and Shafi\'is. Rubbing the body with the hand is required for the Malikis, and Sunnah for the others.',
        'braids': 'A girl with braids does not have to undo them for ghusl after janabah. It is enough that the water reaches the roots of the hair. Muslim (330).',
        'tayammum': 'Tayammum', 'tay_lead': 'Tayammum means wiping the face and hands with clean earth, in place of wudu or ghusl.',
        'tay_src': 'Surah al-Ma\'idah 5:6: “and you find no water, then seek clean earth and wipe your faces and hands with it.”',
        'tay_when': 'When do you do tayammum?',
        'tay_when_list': ['When you cannot find water after looking for it.', 'When water would harm you, like an illness that water makes worse, or bitter cold with no way to warm the water.',
                          'Use clean earth or soil. You may also strike a wall that has dust on it.'],
        'tay_when_ev': ['\'Amr ibn al-\'As did tayammum on a bitterly cold night, fearing for himself, and the Prophet ﷺ laughed and said nothing. Abu Dawud (334).',
                        'The Prophet ﷺ did tayammum on a wall. al-Bukhari (337), Muslim (369).'],
        'tay_when_note': 'Only dust may be used for the Shafi\'is and Hanbalis. Anything that is part of the earth, like sand or stone, may be used for the Hanafis and Malikis.',
        'tay_steps': 'How to do tayammum',
        'tay_breaks': 'What ends tayammum',
        'tay_breaks_list': ['Everything that breaks wudu ends tayammum.', 'When you find water and can use it, tayammum ends, and you make wudu or ghusl.'],
        'tay_breaks_ev': '"Clean earth is the wudu of the Muslim, even if he finds no water for ten years. When he finds water, let him put it on his skin." Abu Dawud (332), at-Tirmidhi (124).',
        'refs': 'Proof and details', 'note': 'The schools: ',
        'next': 'Next step: wudu', 'next_text': 'Wudu is part of the complete ghusl. Learn it step by step.',
        'go': 'Wudu guide',
        'refs_note': 'The views of the schools on this page are from al-Mawsu\'a al-Fiqhiyya al-Kuwaitiyya (entries: ghusl, tayammum).',
    },
}

WHEN = {
    'ar': [
        ('agreed', 'خروج المني، مثل الاحتلام في النوم، للفتى والفتاة.', 'سألت أم سُليم: هل على المرأة من غسل إذا احتلمت؟ فقال النبي ﷺ: «نعم، إذا رأت الماء». البخاري (282)، مسلم (313).'),
        ('agreed', 'الجماع (العلاقة بين الزوجين)، ولو لم يخرج شيء.', '«إذا جلس بين شُعَبها الأربع ثم جهدها فقد وجب الغسل». البخاري (291)، مسلم (348).'),
        ('agreed', 'انتهاء الحيض ودم النفاس عند الفتاة والمرأة.', '«فإذا أدبرت فاغسلي عنك الدم وصلّي». البخاري (228)، مسلم (333).'),
        ('differ', 'دخول الإسلام.', 'أسلم قيس بن عاصم فأمره النبي ﷺ أن يغتسل. أبو داود (355)، الترمذي (605). والغسل واجب عند المالكية والحنابلة، ومستحب عند الحنفية والشافعية إن لم يكن عليه ما يوجب الغسل.'),
    ],
    'en': [
        ('agreed', 'Release of semen, like a wet dream, for boys and girls.', 'Umm Sulaym asked: does a woman have to do ghusl if she has a wet dream? The Prophet ﷺ said: "Yes, if she sees the fluid." al-Bukhari (282), Muslim (313).'),
        ('agreed', 'Intercourse between husband and wife, even if nothing is released.', '"When he sits between her four limbs and exerts himself, ghusl becomes required." al-Bukhari (291), Muslim (348).'),
        ('agreed', 'The end of a period, or of bleeding after birth.', '"When it ends, wash the blood off yourself and pray." al-Bukhari (228), Muslim (333).'),
        ('differ', 'Becoming Muslim.', 'Qays ibn \'Asim became Muslim and the Prophet ﷺ told him to do ghusl. Abu Dawud (355), at-Tirmidhi (605). Ghusl is required for the Malikis and Hanbalis, and recommended for the Hanafis and Shafi\'is if nothing else requires it.'),
    ],
}

# seq: animation in src/wudu/player.js; cam: 'up' frames the head, 'top' the head and raised hands, 'mid' the chest and hands, '' the whole body
GHUSL = [
    {'seq': 'intend', 'cam': '', 'badge': 'diff', 'say': 'bismillah',
     'ar': {'t': 'النية والتسمية',
            'do': ['انوِ بقلبك أنك تغتسل لترتفع عنك الجنابة أو الحيض. لا تحتاج أن تقولها بلسانك.', 'قل: «بسم الله».'],
            'ev': ['«إنما الأعمال بالنيات». البخاري (1)، مسلم (1907).'],
            'note': 'النية لازمة لصحة الغسل عند المالكية والشافعية والحنابلة، وهي سنة عند الحنفية.'},
     'en': {'t': 'Intention and "Bismillah"',
            'do': ['Intend in your heart that you are doing ghusl to remove the state of janabah or of the period. You do not need to say it out loud.', 'Say "Bismillah".'],
            'ev': ['"Actions are only by intentions." al-Bukhari (1), Muslim (1907).'],
            'note': 'The intention is needed for ghusl to count for the Malikis, Shafi\'is and Hanbalis, and is Sunnah for the Hanafis.'}},
    {'seq': 'hands', 'cam': 'mid', 'badge': 'sunna',
     'ar': {'t': 'اغسل كفيك',
            'do': ['اغسل كفيك ثلاث مرات.', 'ثم اغسل العورة وما أصاب جسمك من أذى بيدك اليسرى.'],
            'ev': ['قالت عائشة رضي الله عنها: كان النبي ﷺ إذا اغتسل من الجنابة بدأ فغسل يديه. البخاري (248)، مسلم (316).',
                   'وقالت ميمونة رضي الله عنها: ثم أفرغ بيمينه على شماله فغسل فرجه. البخاري (249)، مسلم (317).']},
     'en': {'t': 'Wash your hands',
            'do': ['Wash your hands three times.', 'Then wash your private parts, and any dirt on your body, with your left hand.'],
            'ev': ['\'A\'ishah said: when the Prophet ﷺ did ghusl after janabah, he began by washing his hands. al-Bukhari (248), Muslim (316).',
                   'Maymunah said: then he poured water with his right hand onto his left and washed his private parts. al-Bukhari (249), Muslim (317).']}},
    {'seq': 'face', 'cam': 'up', 'badge': 'sunna',
     'ar': {'t': 'توضأ كوضوء الصلاة',
            'do': ['توضأ وضوءا كاملا كما في دليل الوضوء.', 'ويجوز أن تؤخّر غسل الرجلين إلى آخر الغسل.'],
            'ev': ['في حديث عائشة: ثم يتوضأ كما يتوضأ للصلاة. البخاري (248)، مسلم (316).',
                   'في حديث ميمونة: ثم تنحّى فغسل رجليه. البخاري (249)، مسلم (317).']},
     'en': {'t': 'Make wudu as for prayer',
            'do': ['Make a complete wudu, as in the wudu guide.', 'You may leave washing your feet until the end of the ghusl.'],
            'ev': ['In the hadith of \'A\'ishah: then he made wudu as he did for prayer. al-Bukhari (248), Muslim (316).',
                   'In the hadith of Maymunah: then he moved aside and washed his feet. al-Bukhari (249), Muslim (317).']}},
    {'seq': 'pour', 'cam': 'top', 'badge': 'fard',
     'ar': {'t': 'صُبّ الماء على رأسك ثلاثا',
            'do': ['أدخل أصابعك المبلولة في شعرك حتى يصل الماء إلى الجلد.', 'ثم صُبّ الماء على رأسك ثلاث مرات.'],
            'ev': ['في حديث عائشة: ثم يُدخل أصابعه في الماء فيخلّل بها أصول شعره، ثم يصبّ على رأسه ثلاث غُرَف بيديه. البخاري (248)، مسلم (316).'],
            'note': 'وصول الماء إلى الشعر وجلد الرأس فرض باتفاق، والتكرار ثلاثا سنة.'},
     'en': {'t': 'Pour water over your head three times',
            'do': ['Run your wet fingers through your hair so the water reaches the skin.', 'Then pour water over your head three times.'],
            'ev': ['In the hadith of \'A\'ishah: then he put his fingers in the water and ran them through the roots of his hair, then poured three handfuls over his head. al-Bukhari (248), Muslim (316).'],
            'note': 'Water reaching the hair and the skin of the head is required by all. Doing it three times is Sunnah.'}},
    {'seq': 'arms', 'cam': 'mid', 'badge': 'fard',
     'ar': {'t': 'اغسل جسمك كله، اليمين أولا',
            'do': ['صُبّ الماء على جسمك كله: ابدأ بالجهة اليمنى ثم اليسرى.', 'تأكّد أن الماء وصل إلى كل مكان: تحت الإبطين، والسرّة، وخلف الأذنين، وبين أصابع الرجلين.'],
            'ev': ['في حديث عائشة: ثم يُفيض الماء على جلده كله. البخاري (248)، مسلم (316).',
                   'كان النبي ﷺ يحب البدء باليمين في طهوره. البخاري (168)، مسلم (268).']},
     'en': {'t': 'Wash your whole body, right side first',
            'do': ['Pour water over your whole body: start with the right side, then the left.', 'Make sure the water reaches everywhere: under the arms, the navel, behind the ears and between the toes.'],
            'ev': ['In the hadith of \'A\'ishah: then he poured water over all of his skin. al-Bukhari (248), Muslim (316).',
                   'The Prophet ﷺ liked to start with the right in his purification. al-Bukhari (168), Muslim (268).']}},
]

TAYAMMUM = [
    {'seq': 'intend', 'cam': '', 'badge': 'fard',
     'ar': {'t': 'انوِ التيمم',
            'do': ['انوِ بقلبك أنك تتيمم بدل الوضوء أو بدل الغسل.'],
            'ev': ['«إنما الأعمال بالنيات». البخاري (1)، مسلم (1907).'],
            'note': 'النية فرض في التيمم عند المذاهب الأربعة، حتى عند الحنفية الذين يجعلونها سنة في الوضوء.'},
     'en': {'t': 'Intend tayammum',
            'do': ['Intend in your heart that you are doing tayammum in place of wudu or ghusl.'],
            'ev': ['"Actions are only by intentions." al-Bukhari (1), Muslim (1907).'],
            'note': 'The intention is required for tayammum in all four schools, even for the Hanafis, who make it Sunnah in wudu.'}},
    {'seq': 'strike', 'cam': '', 'badge': 'diff',
     'ar': {'t': 'اضرب بكفيك الأرض',
            'do': ['اضرب بباطن كفيك الأرض أو الجدار ضربة واحدة.', 'ثم انفخ فيهما نفخا خفيفا ليخفّ التراب.'],
            'ev': ['قال النبي ﷺ لعمار رضي الله عنه: «إنما كان يكفيك هكذا»، فضرب بكفيه الأرض ونفخ فيهما، ثم مسح بهما وجهه وكفيه. البخاري (338)، مسلم (368).'],
            'note': 'تكفي ضربة واحدة للوجه والكفين عند المالكية والحنابلة. وعند الحنفية والشافعية ضربتان: واحدة للوجه، وأخرى لليدين إلى المرفقين.'},
     'en': {'t': 'Strike the earth with your palms',
            'do': ['Strike the ground or a wall once with the inside of your palms.', 'Then blow on them lightly to lessen the dust.'],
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
            'do': ['امسح ظاهر كفك اليمنى بباطن اليسرى، ثم ظاهر اليسرى بباطن اليمنى.'],
            'ev': ['في حديث عمار: ثم مسح بهما وجهه وكفيه. البخاري (338)، مسلم (368).'],
            'note': 'يجب مسح الكفين إلى الرسغين عند المالكية والحنابلة، ويُسنّ عند المالكية إكمال المسح إلى المرفقين. ويجب مسح اليدين إلى المرفقين عند الحنفية والشافعية.'},
     'en': {'t': 'Wipe your hands',
            'do': ['Wipe the back of your right hand with the inside of your left, then the back of your left with the inside of your right.'],
            'ev': ['In the hadith of \'Ammar: then he wiped his face and hands with them. al-Bukhari (338), Muslim (368).'],
            'note': 'Wiping the hands up to the wrists is required for the Malikis and Hanbalis, and the Malikis recommend going on to the elbows. Wiping up to the elbows is required for the Hanafis and Shafi\'is.'}},
]


def body(lang):
    u = UI[lang]
    tr = '<p class="verse-tr">' + u['verse_tr'] + '</p>' if u['verse_tr'] else ''
    ul = lambda xs: '<ul>' + ''.join('<li>' + e(x) + '</li>' for x in xs) + '</ul>'
    h = ('<header class="hero wrap"><h1>' + u['h1'] + '</h1><p class="lead">' + u['lead'] + '</p>'
         '<p class="verse" lang="ar">﴿' + VERSE + '﴾</p>' + tr + '<p class="src">' + u['verse_src'] + '</p>'
         '<p class="jump">' + ' · '.join('<a href="' + a + '">' + e(b) + '</a>' for a, b in u['jump']) + '</p></header>\n'
         '<main id="content" class="wrap">\n'
         '<h2 class="sec" id="when">' + u['when'] + '</h2><div class="card breaks"><p style="margin-top:0">' + u['when_lead'] + '</p><ul>')
    for kind, what, why in WHEN[lang]:
        h += '<li><b>' + e(what) + '</b> <span class="badge' + ('' if kind == 'agreed' else ' diff') + '">' + u[kind] + '</span><p class="ev">' + e(why) + '</p></li>'
    h += ('</ul><div class="tip">' + e(u['friday']) + '</div></div>\n'
          '<h2 class="sec" id="ghusl">' + u['ghusl'] + '</h2><div class="card"><p style="margin:0">' + e(u['ghusl_min']) + '</p>'
          '<p class="note"><b>' + u['note'] + '</b>' + e(u['ghusl_note']) + '</p><p class="note">' + e(u['braids']) + '</p></div>\n'
          + ''.join(step_html(i, s, lang) for i, s in enumerate(GHUSL)) +
          '<h2 class="sec" id="tayammum">' + u['tayammum'] + '</h2><div class="card"><p style="margin-top:0">' + e(u['tay_lead']) + '</p>'
          '<p class="verse" lang="ar" style="margin:0;font-size:1.35rem">﴿' + TAY_VERSE + '﴾</p><p class="src">' + u['tay_src'] + '</p>'
          '<h4>' + u['tay_when'] + '</h4>' + ul(u['tay_when_list']) +
          '<details><summary>' + u['refs'] + '</summary>' + ''.join('<p class="ev">' + e(x) + '</p>' for x in u['tay_when_ev'])
          + '<p class="note"><b>' + u['note'] + '</b>' + e(u['tay_when_note']) + '</p></details></div>\n'
          '<h2 class="sec">' + u['tay_steps'] + '</h2>\n'
          + ''.join(step_html(i, s, lang).replace('id="step-', 'id="tayammum-', 1) for i, s in enumerate(TAYAMMUM)) +
          '<h2 class="sec" id="tayammum-ends">' + u['tay_breaks'] + '</h2><div class="card">' + ul(u['tay_breaks_list'])
          + '<p class="ev">' + e(u['tay_breaks_ev']) + '</p></div>\n'
          '<a class="card next" href="' + PAGES['wudu'][lang] + '"><h2 class="sec" style="margin:0">' + u['next'] + '</h2><p style="margin:6px 0 0">' + u['next_text'] + '</p>'
          '<span class="go">' + u['go'] + '</span></a>\n'
          '<p class="small">' + u['refs_note'] + '</p>\n</main>\n')
    return h + W['scripts']()


EXTRA_CSS = '<style>.jump{margin:14px 0 0}.jump a{color:var(--lapis);font-weight:700}</style>\n'

out = os.path.join(PUBLIC, 'ghusl')
os.makedirs(out, exist_ok=True)
for name, lang, redirect in (('index.html', 'ar', True), ('ar.html', 'ar', False), ('en.html', 'en', False)):
    u = UI[lang]
    open(os.path.join(out, name), 'w', encoding='utf-8').write(
        page(lang, u['title'], u['desc'], SITE + PAGES['ghusl'][lang], body(lang), 'ghusl', redirect=redirect, extra_head=CSS + EXTRA_CSS))
print('built public/ghusl: index.html, ar.html, en.html')
