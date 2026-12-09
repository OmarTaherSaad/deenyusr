"""Build the wudu guide: public/wudu/index.html (Arabic, sends visitors who chose English to /wudu/en),
ar.html and en.html. Content for both languages lives in this file. The animated figure reuses the
salah rig (src/salah/figure/rig.js) with the poses in poses.js and the player in player.js.
Run from anywhere: python3 src/wudu/build.py (src/site/build.py runs it too).
"""
import html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src', 'site'))
from layout import PAGES, PUBLIC, SITE, egify, page

# Words said aloud stay in Arabic on both pages; English adds transliteration and meaning.
SAY = {
    'bismillah': ('بِسْمِ اللَّهِ', 'Bismillah', 'In the name of Allah.'),
    'shahada': ('أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ',
                "Ash-hadu an la ilaha illallahu wahdahu la sharika lah, wa ash-hadu anna Muhammadan 'abduhu wa rasuluh",
                'I bear witness that there is no god but Allah alone, with no partner, and I bear witness that Muhammad is His servant and messenger.'),
}

VERSE = 'يَا أَيُّهَا الَّذِينَ آمَنُوا إِذَا قُمْتُمْ إِلَى الصَّلَاةِ فَاغْسِلُوا وُجُوهَكُمْ وَأَيْدِيَكُمْ إِلَى الْمَرَافِقِ وَامْسَحُوا بِرُءُوسِكُمْ وَأَرْجُلَكُمْ إِلَى الْكَعْبَيْنِ'

UI = {
    'ar': {
        'title': 'كيف تتوضأ كما توضأ النبي ﷺ | دين يسر',
        'desc': 'دليل مبسّط للوضوء خطوة بخطوة مع رسوم متحركة، وما ينقض الوضوء، بالأدلة وأقوال المذاهب الأربعة.',
        'h1': 'كيف تتوضأ',
        'lead': 'الوضوء غسل أعضاء معيّنة بالماء قبل الصلاة. لا تصح الصلاة بدونه، ويأخذ دقيقتين فقط.',
        'verse_src': 'سورة المائدة، الآية ٦',
        'verse_tr': '',
        'before': 'قبل أن تبدأ',
        'before_list': ['استعمل ماء طاهرا، مثل ماء الصنبور.',
                        'أزل ما يمنع وصول الماء إلى الجلد، مثل الطلاء أو الصمغ.',
                        'اغسل كل عضو مرة واحدة على الأقل. ثلاث مرات أفضل، ولا تزد على ثلاث.',
                        'ابدأ باليمين في اليدين والرجلين.',
                        'اغسل الأعضاء بترتيب الخطوات، ولا تتوقف طويلا بين عضو وآخر.'],
        'glance': 'الوضوء في نظرة واحدة', 'glance_tip': 'اضغط على أي خطوة لتقرأ تفاصيلها.', 'print': 'اطبع قائمة الخطوات',
        'steps': 'الخطوات',
        'do': 'ماذا تفعل', 'say': 'ماذا تقول', 'refs': 'الدليل والتفصيل', 'note': 'أقوال المذاهب: ',
        'step': 'الخطوة', 'pause': 'إيقاف الحركة', 'play': 'تشغيل الحركة',
        'badge': {'fard': 'فرض في المذاهب الأربعة', 'sunna': 'سنة', 'diff': 'فيه خلاف بين المذاهب'},
        'breaks': 'ما ينقض الوضوء',
        'breaks_lead': 'إذا حدث شيء من هذه الأشياء انتقض وضوؤك، وعليك أن تتوضأ من جديد قبل الصلاة.',
        'agreed': 'باتفاق المذاهب', 'differ': 'فيه خلاف',
        'doubt': 'إذا شككت هل انتقض وضوؤك أم لا، فأنت على وضوئك حتى تتيقن.',
        'doubt_src': 'البخاري (137)، مسلم (361): لا ينصرف المصلي حتى يسمع صوتا أو يجد ريحا.',
        'next': 'الخطوة التالية: الصلاة', 'next_text': 'توضأت؟ تعلّم الصلاة خطوة بخطوة.',
        'go': 'دليل الصلاة',
        'ghusl': 'هل تحتاج إلى الغسل؟ اقرأ دليل الغسل.', 'tay': 'لا تجد الماء؟ اقرأ دليل التيمم.',
        'refs_note': 'أقوال المذاهب في هذه الصفحة من الموسوعة الفقهية الكويتية (مادة: وضوء).',
    },
    'en': {
        'title': 'How to Make Wudu, the Way the Prophet Did | Deen Yusr',
        'desc': 'A simple step-by-step wudu guide with animations, and what breaks wudu, with proofs and the views of the four schools.',
        'h1': 'How to make wudu',
        'lead': 'Wudu means washing certain parts of the body with water before prayer. Prayer is not valid without it, and it takes about two minutes.',
        'verse_src': 'Surah al-Ma\'idah 5:6',
        'verse_tr': '“O you who believe, when you stand up for prayer, wash your faces and your hands up to the elbows, wipe your heads, and wash your feet up to the ankles.”',
        'before': 'Before you start',
        'before_list': ['Use clean water, like tap water.',
                        'Remove anything that stops water reaching the skin, like nail polish or glue.',
                        'Wash each part at least once. Three times is better. Do not go beyond three.',
                        'Start with the right hand and the right foot.',
                        'Keep the order of the steps, and do not take long breaks between them.'],
        'glance': 'Wudu at a glance', 'glance_tip': 'Tap a step to read its details.', 'print': 'Print checklist',
        'steps': 'The steps',
        'do': 'What to do', 'say': 'What to say', 'refs': 'Proof and details', 'note': 'The schools: ',
        'step': 'Step', 'pause': 'Pause animation', 'play': 'Play animation',
        'badge': {'fard': 'Required in all four schools', 'sunna': 'Sunnah', 'diff': 'The schools differ'},
        'breaks': 'What breaks wudu',
        'breaks_lead': 'If any of these happens, your wudu is broken. Make wudu again before you pray.',
        'agreed': 'All schools agree', 'differ': 'The schools differ',
        'doubt': 'If you are not sure whether your wudu broke, you still have wudu until you are certain.',
        'doubt_src': 'al-Bukhari (137), Muslim (361): the one praying should not leave until he hears a sound or smells something.',
        'next': 'Next step: prayer', 'next_text': 'Done with wudu? Learn the prayer step by step.',
        'go': 'Prayer guide',
        'ghusl': 'Need ghusl? Read the ghusl guide.', 'tay': 'No water? Read the tayammum guide.',
        'refs_note': 'The views of the schools on this page are from al-Mawsu\'a al-Fiqhiyya al-Kuwaitiyya (entry: wudu).',
    },
}

# seq: animation in player.js; cam: 'up' frames the head and hands, otherwise the whole body
STEPS = [
    {'seq': 'intend', 'cam': '', 'badge': 'diff', 'say': 'bismillah',
     'ar': {'t': 'النية والتسمية',
            'do': ['انوِ بقلبك أنك تتوضأ. لا تحتاج أن تقولها بلسانك.', 'قل: «بسم الله».'],
            'ev': ['«إنما الأعمال بالنيات». البخاري (1)، مسلم (1907).'],
            'note': 'النية لازمة لصحة الوضوء عند المالكية والشافعية والحنابلة، وهي سنة عند الحنفية. والتسمية سنة عند الجمهور، وواجبة عند الحنابلة على من تذكّرها.'},
     'en': {'t': 'Intention and "Bismillah"',
            'do': ['Intend in your heart that you are making wudu. You do not need to say it out loud.', 'Say "Bismillah".'],
            'ev': ['"Actions are only by intentions." al-Bukhari (1), Muslim (1907).'],
            'note': 'The intention is needed for wudu to count for the Malikis, Shafi\'is and Hanbalis, and is Sunnah for the Hanafis. Saying "Bismillah" is Sunnah for most scholars, and required for the Hanbalis if you remember it.'}},
    {'seq': 'hands', 'cam': 'mid', 'badge': 'sunna',
     'ar': {'t': 'اغسل كفيك ثلاثا',
            'do': ['اغسل كفيك إلى الرسغين ثلاث مرات.', 'أدخل الماء بين أصابعك.'],
            'ev': ['وصف عثمان رضي الله عنه وضوء النبي ﷺ، فبدأ بصبّ الماء على كفيه ثلاث مرات وغسلهما. البخاري (159)، مسلم (226).']},
     'en': {'t': 'Wash your hands three times',
            'do': ['Wash both hands up to the wrists, three times.', 'Run water between your fingers.'],
            'ev': ['\'Uthman described the wudu of the Prophet ﷺ: he began by pouring water over his hands three times and washing them. al-Bukhari (159), Muslim (226).']}},
    {'seq': 'mouth', 'cam': 'up', 'badge': 'diff',
     'ar': {'t': 'المضمضة',
            'do': ['خذ ماء بيدك اليمنى، وحرّكه في فمك، ثم أخرجه.', 'كرّر ذلك ثلاث مرات.'],
            'ev': ['في حديث عثمان رضي الله عنه: ثم أدخل يمينه في الإناء فتمضمض واستنثر. البخاري (159)، مسلم (226).'],
            'note': 'المضمضة سنة عند الحنفية والمالكية والشافعية، وواجبة عند الحنابلة لأن الفم من الوجه.'},
     'en': {'t': 'Rinse your mouth',
            'do': ['Take water in your right hand, move it around your mouth, then spit it out.', 'Do this three times.'],
            'ev': ['In the hadith of \'Uthman: then he put his right hand in the water, rinsed his mouth and his nose. al-Bukhari (159), Muslim (226).'],
            'note': 'Rinsing the mouth is Sunnah for the Hanafis, Malikis and Shafi\'is, and required for the Hanbalis, because the mouth is part of the face.'}},
    {'seq': 'nose', 'cam': 'up', 'badge': 'diff',
     'ar': {'t': 'الاستنشاق',
            'do': ['خذ ماء بيدك اليمنى، واسحبه بنَفَس خفيف إلى داخل أنفك.', 'ثم أخرجه بنَفَس من أنفك.', 'كرّر ذلك ثلاث مرات. وإن كنت صائما فلا تبالغ في سحب الماء.'],
            'ev': ['البخاري (159)، مسلم (226).', '«وبالغ في الاستنشاق إلا أن تكون صائما». أبو داود (142)، الترمذي (788).'],
            'note': 'الاستنشاق سنة عند الحنفية والمالكية والشافعية، وواجب عند الحنابلة لأن الأنف من الوجه.'},
     'en': {'t': 'Rinse your nose',
            'do': ['Take water in your right hand and gently breathe it into your nose.', 'Then blow it out through your nose.', 'Do this three times. If you are fasting, do not breathe the water in deeply.'],
            'ev': ['al-Bukhari (159), Muslim (226).', '"Breathe the water deep into the nose, unless you are fasting." Abu Dawud (142), at-Tirmidhi (788).'],
            'note': 'Rinsing the nose is Sunnah for the Hanafis, Malikis and Shafi\'is, and required for the Hanbalis, because the nose is part of the face.'}},
    {'seq': 'face', 'cam': 'up', 'badge': 'fard',
     'ar': {'t': 'اغسل وجهك ثلاثا',
            'do': ['اغسل وجهك كله ثلاث مرات.', 'الوجه طولا: من منابت شعر الرأس إلى أسفل الذقن.', 'والوجه عرضا: من الأذن إلى الأذن.'],
            'ev': ['﴿فَاغْسِلُوا وُجُوهَكُمْ﴾ المائدة: ٦.', 'في حديث عثمان: ثم غسل وجهه ثلاثا. البخاري (159)، مسلم (226).']},
     'en': {'t': 'Wash your face three times',
            'do': ['Wash your whole face three times.', 'From top to bottom: from where the hair starts to the bottom of the chin.', 'From side to side: from one ear to the other.'],
            'ev': ['"Wash your faces." al-Ma\'idah 5:6.', 'In the hadith of \'Uthman: then he washed his face three times. al-Bukhari (159), Muslim (226).']}},
    {'seq': 'arms', 'cam': 'mid', 'badge': 'fard',
     'ar': {'t': 'اغسل يديك إلى المرفقين',
            'do': ['اغسل يدك اليمنى من أطراف الأصابع إلى المرفق، والمرفق داخل في الغسل.', 'ثم اغسل اليسرى بالطريقة نفسها.', 'ثلاث مرات لكل يد.'],
            'ev': ['﴿وَأَيْدِيَكُمْ إِلَى الْمَرَافِقِ﴾ المائدة: ٦.', 'في حديث عثمان: ثم غسل يده اليمنى إلى المرفق ثلاثا، ثم اليسرى مثل ذلك. البخاري (159)، مسلم (226).',
                    'كان النبي ﷺ يحب البدء باليمين في طهوره. البخاري (168)، مسلم (268).'],
            'note': 'المذاهب الأربعة على أن المرفقين يدخلان في الغسل.'},
     'en': {'t': 'Wash your arms up to the elbows',
            'do': ['Wash your right arm from the fingertips up to the elbow. The elbow is included.', 'Then wash the left arm the same way.', 'Three times for each arm.'],
            'ev': ['"And your hands up to the elbows." al-Ma\'idah 5:6.', 'In the hadith of \'Uthman: then he washed his right arm up to the elbow three times, then the left in the same way. al-Bukhari (159), Muslim (226).',
                   'The Prophet ﷺ liked to start with the right in his purification. al-Bukhari (168), Muslim (268).'],
            'note': 'All four schools include the elbows in the washing.'}},
    {'seq': 'head', 'cam': 'up', 'badge': 'fard',
     'ar': {'t': 'امسح رأسك',
            'do': ['بلّل يديك، وضعهما على مقدّمة رأسك.', 'مرّ بهما إلى خلف رأسك، ثم ارجع بهما إلى المكان الذي بدأت منه.', 'مرة واحدة فقط. المسح باليد المبلولة، وليس غسلا.'],
            'ev': ['﴿وَامْسَحُوا بِرُءُوسِكُمْ﴾ المائدة: ٦.', 'وصف عبد الله بن زيد رضي الله عنه مسح النبي ﷺ: بدأ بمقدّم رأسه حتى ذهب بيديه إلى قفاه، ثم ردّهما إلى المكان الذي بدأ منه. البخاري (185)، مسلم (235).'],
            'note': 'المسح فرض باتفاق، واختلفوا في القدر الواجب: ربع الرأس عند الحنفية، وأقل ما يُسمّى مسحا عند الشافعية، والرأس كله عند المالكية والحنابلة. ومسح الرأس كله أفضل عند الجميع. في الرسم خلع الشاب طاقيته ليمسح على شعره.'},
     'en': {'t': 'Wipe your head',
            'do': ['Wet your hands and put them on the front of your head.', 'Move them to the back of your head, then bring them back to where you started.', 'Only once. This is wiping with wet hands, not washing.'],
            'ev': ['"And wipe your heads." al-Ma\'idah 5:6.', '\'Abdullah ibn Zayd described how the Prophet ﷺ wiped: he began at the front of his head, moved his hands to the back of his neck, then brought them back to where he started. al-Bukhari (185), Muslim (235).'],
            'note': 'Wiping is required by all; they differ on how much: a quarter of the head for the Hanafis, any part for the Shafi\'is, the whole head for the Malikis and Hanbalis. Wiping the whole head is best for everyone. In the drawing he takes off his cap to wipe his hair.'}},
    {'seq': 'ears', 'cam': 'up', 'badge': 'diff',
     'ar': {'t': 'امسح أذنيك',
            'do': ['أدخل إصبعي السبابة في أذنيك، وامسح خلفهما بالإبهامين.', 'مرة واحدة.'],
            'ev': ['مسح النبي ﷺ برأسه وأذنيه، ظاهرهما وباطنهما. الترمذي (36)، النسائي (102).'],
            'note': 'مسح الأذنين سنة عند الحنفية والمالكية والشافعية، وواجب عند الحنابلة لأنهما من الرأس. ويكفي عند الحنفية والحنابلة الماء الذي مسحت به رأسك، ويُستحب عند المالكية والشافعية أخذ ماء جديد لهما.'},
     'en': {'t': 'Wipe your ears',
            'do': ['Put your index fingers inside your ears and wipe behind them with your thumbs.', 'Once.'],
            'ev': ['The Prophet ﷺ wiped his head and his ears, outside and inside. at-Tirmidhi (36), an-Nasa\'i (102).'],
            'note': 'Wiping the ears is Sunnah for the Hanafis, Malikis and Shafi\'is, and required for the Hanbalis, because the ears are part of the head. For the Hanafis and Hanbalis the water left from wiping the head is enough; the Malikis and Shafi\'is prefer fresh water for the ears.'}},
    {'seq': 'feet', 'cam': '', 'badge': 'fard',
     'ar': {'t': 'اغسل رجليك إلى الكعبين',
            'do': ['اغسل رجلك اليمنى من أطراف الأصابع إلى الكعبين، والكعبان داخلان في الغسل.', 'الكعبان هما العظمتان البارزتان في أسفل الساق.', 'أدخل الماء بين أصابع الرجل، ولا تنسَ العقب (مؤخرة القدم).', 'ثم اغسل اليسرى. ثلاث مرات لكل رجل. يمكنك أن تجلس.'],
            'ev': ['﴿وَأَرْجُلَكُمْ إِلَى الْكَعْبَيْنِ﴾ المائدة: ٦.', 'في حديث عثمان: ثم غسل رجله اليمنى إلى الكعبين ثلاثا، ثم اليسرى مثل ذلك. البخاري (159)، مسلم (226).', 'رأى النبي ﷺ قوما لم يصل الماء إلى أعقابهم فقال: «ويل للأعقاب من النار». البخاري (163)، مسلم (241).']},
     'en': {'t': 'Wash your feet up to the ankles',
            'do': ['Wash your right foot from the toes up to the ankles. The ankles are included.', 'The ankles are the two bones that stick out at the bottom of the leg.', 'Run water between your toes, and do not forget the heel.', 'Then wash the left foot. Three times for each foot. You can sit down.'],
            'ev': ['"And your feet up to the ankles." al-Ma\'idah 5:6.', 'In the hadith of \'Uthman: then he washed his right foot up to the ankles three times, then the left in the same way. al-Bukhari (159), Muslim (226).', 'The Prophet ﷺ saw people whose heels the water had not reached and said: "Woe to the heels from the Fire." al-Bukhari (163), Muslim (241).']}},
    {'seq': 'after', 'cam': '', 'badge': 'sunna', 'say': 'shahada',
     'ar': {'t': 'الذكر بعد الوضوء',
            'do': ['بعد أن تنتهي، قل الشهادتين.'],
            'ev': ['من توضأ فأحسن الوضوء ثم قال هذا الذكر، فُتحت له أبواب الجنة الثمانية يدخل من أيها شاء. مسلم (234).']},
     'en': {'t': 'What to say after wudu',
            'do': ['When you finish, say the two testimonies of faith.'],
            'ev': ['Whoever makes wudu well and then says this, the eight gates of Paradise are opened for him, and he may enter by whichever he wishes. Muslim (234).']}},
]

BREAKS = {
    'ar': [
        ('agreed', 'خروج شيء من مكان البول أو مكان الغائط: البول، والغائط، والريح.', '«لا تُقبل صلاة من أحدث حتى يتوضأ». البخاري (135)، مسلم (225).'),
        ('agreed', 'النوم العميق الذي لا تشعر فيه بما حولك. أما النعاس الخفيف فلا ينقض.', 'كان الصحابة ينتظرون صلاة العشاء فينامون ثم يصلّون ولا يتوضؤون. مسلم (376). واختلفت المذاهب في تفصيل النوم وهيئة النائم.'),
        ('agreed', 'أن يُغمى عليك، فلا تشعر بشيء.', 'بالإجماع، نقله ابن المنذر في كتاب الإجماع.'),
        ('differ', 'لمس العورة (مكان البول) باليد مباشرة، بلا شيء بينهما.', 'ينقض عند المالكية والشافعية والحنابلة، ولا ينقض عند الحنفية. حديث بسرة: أبو داود (181)، الترمذي (82). وحديث طلق: أبو داود (182)، الترمذي (85).'),
        ('differ', 'أكل لحم الإبل.', 'ينقض عند الحنابلة وحدهم، لحديث: «توضؤوا من لحوم الإبل». مسلم (360). ولا ينقض عند الحنفية والمالكية والشافعية.'),
        ('differ', 'القيء الكثير، أو خروج دم كثير من الجسم.', 'ينقض عند الحنفية والحنابلة، ولا ينقض عند المالكية والشافعية.'),
    ],
    'en': [
        ('agreed', 'Anything coming out of the front or back private parts: urine, stool or wind.', '"The prayer of one who has broken his wudu is not accepted until he makes wudu." al-Bukhari (135), Muslim (225).'),
        ('agreed', 'Deep sleep, where you no longer notice what is around you. Light dozing does not break wudu.', 'The Companions would wait for the night prayer, fall asleep, then pray without making wudu. Muslim (376). The schools differ on the details of sleep and how one sleeps.'),
        ('agreed', 'Fainting, or anything else that makes you pass out.', 'Agreed by consensus, reported by Ibn al-Mundhir in al-Ijma\'.'),
        ('differ', 'Touching your private part directly with your hand, with nothing in between.', 'Breaks wudu for the Malikis, Shafi\'is and Hanbalis, not for the Hanafis. Hadith of Busrah: Abu Dawud (181), at-Tirmidhi (82). Hadith of Talq: Abu Dawud (182), at-Tirmidhi (85).'),
        ('differ', 'Eating camel meat.', 'Breaks wudu for the Hanbalis only, because of the hadith "Make wudu after camel meat." Muslim (360). Not for the Hanafis, Malikis and Shafi\'is.'),
        ('differ', 'Vomiting a lot, or a lot of blood coming out of the body.', 'Breaks wudu for the Hanafis and Hanbalis, not for the Malikis and Shafi\'is.'),
    ],
}

# still pose for each step in the at-a-glance strip (poses in poses.js)
GLANCE = {'intend': 'stand', 'hands': 'handsA', 'mouth': 'mouth', 'nose': 'nose', 'face': 'faceTop',
          'arms': 'armR1', 'head': 'headF', 'ears': 'ears', 'feet': 'feetRA', 'after': 'stand'}

CSS = '''<style>
.glance{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:8px;margin:0;padding:0;list-style:none}
.glance a{display:block;text-decoration:none;color:inherit;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:6px;text-align:center;font-size:.85rem;line-height:1.35;height:100%}
.glance a:hover{border-color:var(--lapis)}
.glance svg{display:block;width:100%;height:auto;aspect-ratio:1;border-radius:8px;margin-bottom:4px}
.glance b{color:var(--lapis)}
.glance-tip{color:var(--muted);font-size:.85rem;margin:6px 0 0}
.print-btn{font:inherit;font-size:.9rem;border:1px solid var(--lapis);background:var(--surface);color:var(--lapis);border-radius:999px;padding:4px 14px;cursor:pointer;margin-top:8px}
@media print{
body *{visibility:hidden}
.checklist,.checklist *{visibility:visible}
.checklist{position:absolute;inset-inline:0;top:0;padding:0 8mm}
.checklist .print-btn,.checklist .glance-hint{display:none}
.glance{grid-template-columns:repeat(5,1fr)!important}
.glance li,.glance a{break-inside:avoid;border-color:#999!important}
.glance svg{print-color-adjust:exact;-webkit-print-color-adjust:exact}
.glance a{display:flex;flex-direction:column;align-items:center;gap:2mm}
.glance a::after{content:"";display:block;width:5mm;height:5mm;border:1.5px solid #000;border-radius:2px;margin:auto auto 0;flex:none}
.checklist::after{content:"deenyusr.com";display:block;margin-top:6mm;text-align:center;color:#555;font-size:9pt}
}
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
main{padding-bottom:48px}
.hero{padding:40px 0 22px;text-align:center}
.hero h1{margin:0;font-size:clamp(2rem,7vw,2.9rem);line-height:1.25;color:var(--lapis)}
.hero .lead{margin:8px auto 0;max-width:36em;color:var(--muted);font-size:1.05rem}
.verse{font-family:"Scheherazade New",serif;font-size:1.55rem;line-height:2;margin:18px 0 0;direction:rtl}
.verse-tr{margin:2px 0 0;color:var(--muted);font-style:italic}
.src{color:var(--muted);font-size:.85rem;margin:2px 0 0}
h2.sec{color:var(--lapis);font-size:1.4rem;margin:30px 0 12px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px;margin-bottom:14px}
.card>ul{margin:0;padding-inline-start:22px}
.card li{margin-bottom:4px}
.step-head{display:flex;gap:12px;align-items:center}
.num{flex:0 0 auto;width:42px;height:42px;border-radius:50%;background:var(--lapis);color:var(--surface);display:grid;place-items:center;font-weight:700;font-size:1.1rem}
.step-head h3{margin:0;font-size:1.25rem;line-height:1.4}
.badge{display:inline-block;font-size:.8rem;padding:1px 10px;border-radius:6px;font-weight:600;line-height:1.8;background:var(--lapis-soft);color:var(--lapis)}
.badge.fard{background:var(--lapis);color:var(--surface)}
.badge.diff{background:transparent;border:1px solid var(--gold);color:var(--gold)}
h4{font-size:1rem;color:var(--lapis);margin:16px 0 6px}
.wfig{background:var(--surface2);border-radius:14px;margin:14px auto 4px;max-width:340px;position:relative}
.wfig svg{display:block;width:100%;height:auto;aspect-ratio:1;border-radius:14px}
.wfig button{position:absolute;bottom:8px;inset-inline-end:8px;font:inherit;font-size:.8rem;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:2px 12px;cursor:pointer}
.say{background:var(--surface2);border-radius:12px;padding:12px 16px}
.say .ar{font-family:"Scheherazade New",serif;font-size:1.6rem;line-height:2;margin:0;direction:rtl}
.say .tl{margin:.4rem 0 0;font-style:italic;font-weight:600}
.say .mean{margin:.3rem 0 0;color:var(--muted)}
details{margin-top:14px;border-top:1px solid var(--line);padding-top:10px}
summary{cursor:pointer;color:var(--lapis);font-weight:700}
.ev{border-inline-start:3px solid var(--gold);padding:4px 12px;margin:8px 0;font-size:.95rem}
.note{background:var(--surface2);border-radius:10px;padding:10px 14px;font-size:.92rem;margin:10px 0 0}
.note b{color:var(--gold)}
.breaks li{margin-bottom:12px}
.breaks .ev{margin:4px 0 0}
.tip{border:1px dashed var(--lapis);border-radius:12px;padding:12px 16px;margin-top:6px}
.tip .src{margin-top:4px}
.next{display:block;text-decoration:none;color:inherit;text-align:center}
.next .go{display:inline-block;margin-top:10px;background:var(--lapis);color:var(--surface);border-radius:999px;padding:6px 18px;font-weight:700}
.small{color:var(--muted);font-size:.85rem;text-align:center;margin-top:18px}
</style>
'''

AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
e = html.escape


def say_html(key, lang):
    ar, tl, mean = SAY[key]
    h = '<div class="say"><p class="ar" lang="ar">' + ar + '</p>'
    if lang == 'en':
        h += '<p class="tl">' + e(tl) + '</p><p class="mean"><b>Meaning: </b>' + e(mean) + '</p>'
    return h + '</div>'


def step_html(i, s, lang):
    u, c = UI[lang], s[lang]
    n = str(i + 1).translate(AR_DIGITS) if lang != 'en' else str(i + 1)
    h = ('<article class="card" id="step-' + str(i + 1) + '"><div class="step-head"><span class="num" aria-hidden="true">' + n + '</span>'
         '<div><h3>' + e(c['t']) + '</h3><span class="badge ' + s['badge'] + '">' + u['badge'][s['badge']] + '</span></div></div>')
    if s.get('seq'):  # steps without 'seq' (ghusl) have no figure
        h += ('<div class="wfig" data-seq="' + s['seq'] + '" data-cam="' + s['cam'] + '" data-label="' + e(c['t']) + '">'
              '<button type="button" aria-pressed="false" data-pause="' + u['pause'] + '" data-play="' + u['play'] + '">' + u['pause'] + '</button></div>')
    h += '<h4>' + u['do'] + '</h4><ul>' + ''.join('<li>' + e(x) + '</li>' for x in c['do']) + '</ul>'
    if s.get('link'):
        h += '<p><a href="' + PAGES[s['link']][lang] + '" style="color:var(--lapis);font-weight:700">' + e(c['link']) + '</a></p>'
    if s.get('say'):
        h += '<h4>' + u['say'] + '</h4>' + say_html(s['say'], lang)
    h += '<details><summary>' + u['refs'] + '</summary>' + ''.join('<p class="ev">' + e(x) + '</p>' for x in c['ev'])
    if c.get('note'):
        h += '<p class="note"><b>' + u['note'] + '</b>' + e(c['note']) + '</p>'
    return h + '</details></article>\n'


def scripts():
    rd = lambda p: open(p, encoding='utf-8').read()
    rig = rd(os.path.join(ROOT, 'src', 'salah', 'figure', 'rig.js')).replace('})(this);', '})(window);')
    return '<script>\n' + rig + '\n' + rd(os.path.join(HERE, 'poses.js')) + '\n' + rd(os.path.join(HERE, 'player.js')) + '</script>\n'


def glance_html(lang):
    u = UI[lang]
    h = '<section class="checklist"><h2 class="sec">' + u['glance'] + '</h2><ol class="glance">'
    for i, s in enumerate(STEPS):
        n = str(i + 1).translate(AR_DIGITS) if lang != 'en' else str(i + 1)
        h += ('<li><a href="#step-' + str(i + 1) + '"><span class="gfig" data-pose="' + GLANCE[s['seq']] + '"></span>'
              '<b>' + n + '.</b> ' + e(s[lang]['t']) + '</a></li>')
    return (h + '</ol><p class="glance-tip glance-hint">' + u['glance_tip'] + '</p>'
            '<button type="button" class="print-btn" onclick="print()">' + u['print'] + '</button></section>\n')


def body(lang):
    u = UI[lang]
    tr = '<p class="verse-tr">' + u['verse_tr'] + '</p>' if u['verse_tr'] else ''
    h = ('<header class="hero wrap"><h1>' + u['h1'] + '</h1><p class="lead">' + u['lead'] + '</p>'
         '<p class="verse" lang="ar">﴿' + VERSE + '﴾</p>' + tr + '<p class="src">' + u['verse_src'] + '</p></header>\n'
         '<main id="content" class="wrap">\n' + glance_html(lang) +
         '<h2 class="sec">' + u['before'] + '</h2><div class="card"><ul>' + ''.join('<li>' + e(x) + '</li>' for x in u['before_list']) + '</ul>'
         '<p class="note"><b>' + u['note'] + '</b>' + e(BEFORE_NOTE[lang]) + '</p></div>\n'
         '<h2 class="sec">' + u['steps'] + '</h2>\n' + ''.join(step_html(i, s, lang) for i, s in enumerate(STEPS)) +
         '<h2 class="sec" id="breaks">' + u['breaks'] + '</h2><div class="card breaks"><p style="margin-top:0">' + u['breaks_lead'] + '</p><ul>')
    for kind, what, why in BREAKS[lang]:
        h += '<li><b>' + e(what) + '</b> <span class="badge' + ('' if kind == 'agreed' else ' diff') + '">' + u[kind] + '</span><p class="ev">' + e(why) + '</p></li>'
    h += ('</ul><div class="tip"><b>' + u['doubt'] + '</b><p class="src">' + u['doubt_src'] + '</p></div>'
          ''.join('<p style="margin:12px 0 0"><a href="' + PAGES[p][lang] + '" style="color:var(--lapis);font-weight:700">' + u[k] + '</a></p>' for p, k in (('ghusl', 'ghusl'), ('tayammum', 'tay'))) + '</div>\n'
          '<a class="card next" href="' + PAGES['salah'][lang] + '"><h2 class="sec" style="margin:0">' + u['next'] + '</h2><p style="margin:6px 0 0">' + u['next_text'] + '</p>'
          '<span class="go">' + u['go'] + '</span></a>\n'
          '<p class="small">' + u['refs_note'] + '</p>\n</main>\n')
    return h + scripts()


BEFORE_NOTE = {
    'ar': 'غسل العضو مرة واحدة يكفي، والثلاث سنة: توضأ النبي ﷺ مرة مرة (البخاري 157)، ومرتين مرتين (البخاري 158)، وثلاثا ثلاثا (البخاري 159). '
          'والترتيب فرض عند الشافعية والحنابلة، وسنة عند الحنفية والمالكية. وعدم التأخر بين الأعضاء (الموالاة) فرض عند المالكية والحنابلة، وسنة عند الحنفية والشافعية. '
          'ودلك الأعضاء باليد فرض عند المالكية، وسنة عند غيرهم.',
    'en': 'Washing each part once is enough, and three times is Sunnah: the Prophet ﷺ made wudu washing once (al-Bukhari 157), twice (al-Bukhari 158) and three times (al-Bukhari 159). '
          'Keeping the order is required for the Shafi\'is and Hanbalis, and Sunnah for the Hanafis and Malikis. Not pausing between parts is required for the Malikis and Hanbalis, and Sunnah for the Hanafis and Shafi\'is. '
          'Rubbing each part with the hand is required for the Malikis, and Sunnah for the others.',
}

# Egyptian Arabic: the Fusha content with each string swapped through eg.json (layout.egify)
eg, eg_done = egify(os.path.join(HERE, 'eg.json'))
UI['eg'] = eg(UI['ar'])
BREAKS['eg'] = eg(BREAKS['ar'])
BEFORE_NOTE['eg'] = eg(BEFORE_NOTE['ar'])
for s in STEPS:
    s['eg'] = eg(s['ar'])
eg_done()

if __name__ == '__main__':  # src/ghusl and src/tayammum load this file for its CSS, step cards and scripts
    out = os.path.join(PUBLIC, 'wudu')
    os.makedirs(out, exist_ok=True)
    for name, lang, redirect in (('index.html', 'ar', True), ('ar.html', 'ar', False), ('en.html', 'en', False), ('eg.html', 'eg', False)):
        u = UI[lang]
        open(os.path.join(out, name), 'w', encoding='utf-8').write(
            page(lang, u['title'], u['desc'], SITE + PAGES['wudu'][lang], body(lang), 'wudu', redirect=redirect, extra_head=CSS))
    print('built public/wudu: index.html, ar.html, en.html, eg.html')
