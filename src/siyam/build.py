"""Build the fasting guide: public/siyam/index.html (Arabic, sends visitors who chose English to /siyam/en),
ar.html and en.html. Content for both languages lives in this file. No figure: fasting has no movements.
Run from anywhere: python3 src/siyam/build.py (src/site/build.py runs it too).
"""
import html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src', 'site'))
from layout import PAGES, PUBLIC, SITE, egify, page

# Words said aloud stay in Arabic on both pages; English adds transliteration and meaning.
SAY = {
    'iftar': ('ذَهَبَ الظَّمَأُ، وَابْتَلَّتِ الْعُرُوقُ، وَثَبَتَ الْأَجْرُ إِنْ شَاءَ اللَّهُ',
              "Dhahaba adh-dhama', wabtallatil-'uruq, wa thabatal-ajru in sha Allah",
              'The thirst is gone, the veins are moist, and the reward is certain, if Allah wills.'),
    'sabb': ('إِنِّي امْرُؤٌ صَائِمٌ', "Inni imru'un sa'im", 'I am fasting.'),
    'qadr': ('اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ فَاعْفُ عَنِّي',
             "Allahumma innaka 'afuwwun tuhibbul-'afwa fa'fu 'anni",
             'O Allah, You are the One who pardons, and You love to pardon, so pardon me.'),
}

VERSE = 'يَا أَيُّهَا الَّذِينَ آمَنُوا كُتِبَ عَلَيْكُمُ الصِّيَامُ كَمَا كُتِبَ عَلَى الَّذِينَ مِن قَبْلِكُمْ لَعَلَّكُمْ تَتَّقُونَ'
EASE = 'يُرِيدُ اللَّهُ بِكُمُ الْيُسْرَ وَلَا يُرِيدُ بِكُمُ الْعُسْرَ'

UI = {
    'ar': {
        'title': 'كيف تصوم رمضان | دين يسر',
        'desc': 'دليل مبسّط للصيام: يوم الصائم من السحور إلى الإفطار، وما يفطّر وما لا يفطّر، ومن يجوز له الفطر، وليلة القدر وزكاة الفطر، بالأدلة وأقوال المذاهب الأربعة.',
        'h1': 'كيف تصوم',
        'lead': 'الصيام أن تترك الأكل والشرب من أذان الفجر إلى أذان المغرب، وتفعل ذلك لله. وصيام رمضان من أركان الإسلام الخمسة.',
        'verse_src': 'سورة البقرة، الآية ١٨٣', 'verse_tr': '',
        'day': 'يوم الصائم في نظرة واحدة',
        'day_list': [('السحور', 'كُل واشرب قبل الفجر'), ('أذان الفجر', 'توقف عن الأكل والشرب'),
                     ('النهار', 'صُم، واحفظ لسانك'), ('أذان المغرب', 'أفطر مباشرة')],
        'who': 'من يجب عليه الصيام؟',
        'who_list': ['كل مسلم وصل إلى سن البلوغ، وعقله سليم، ويستطيع الصيام، وليس مسافرا.',
                     'البلوغ يكون بظهور علاماته، مثل الاحتلام عند الفتى والحيض عند الفتاة.',
                     'وقبل البلوغ يتدرّب الصغار على الصيام، كما كان الصحابة يُصوّمون أولادهم.'],
        'who_ev': ['«رُفع القلم عن ثلاثة: عن النائم حتى يستيقظ، وعن الصبي حتى يحتلم، وعن المجنون حتى يعقل». أبو داود (4403)، الترمذي (1423).',
                   'قالت الرُّبيّع بنت معوّذ رضي الله عنها عن صيام يوم عاشوراء: كنا نُصوّم صبياننا، ونجعل لهم اللعبة من الصوف، فإذا بكى أحدهم على الطعام أعطيناه ذاك حتى يكون عند الإفطار. البخاري (1960)، مسلم (1136).'],
        'who_note': 'إذا لم تظهر علامات البلوغ فالبلوغ بالسن: خمس عشرة سنة عند الشافعية والحنابلة وصاحبَي أبي حنيفة، وثماني عشرة سنة عند أبي حنيفة للفتى وسبع عشرة للفتاة، وثماني عشرة في المشهور عند المالكية.',
        'start': 'متى يبدأ رمضان؟',
        'start_text': 'يبدأ رمضان برؤية الهلال. فإذا لم يُرَ الهلال أكمل الناس شعبان ثلاثين يوما. المسجد القريب منك يعلن بداية الشهر ونهايته.',
        'start_ev': '«صوموا لرؤيته وأفطروا لرؤيته، فإن غُبّي عليكم فأكملوا عدة شعبان ثلاثين». البخاري (1909)، مسلم (1081).',
        'steps': 'يوم الصيام خطوة بخطوة',
        'do': 'ماذا تفعل', 'say': 'ماذا تقول', 'refs': 'الدليل والتفصيل', 'note': 'أقوال المذاهب: ',
        'badge': {'fard': 'فرض في المذاهب الأربعة', 'sunna': 'سنة', 'diff': 'فيه خلاف بين المذاهب'},
        'breaks': 'ما يفطّر الصائم',
        'breaks_lead': 'إذا فعلت شيئا من هذه الأشياء وأنت تتذكر أنك صائم، فسد صومك، وعليك أن تصوم يوما بدله بعد رمضان.',
        'agreed': 'باتفاق المذاهب', 'differ': 'فيه خلاف',
        'ok': 'أشياء لا تفطّر',
        'ok_lead': 'هذه الأشياء لا تُفسد صومك، فلا تقلق منها.',
        'cant': 'إذا لم تستطع الصيام',
        'cant_lead': 'الله يريد بنا اليسر. فمن كان له عذر أفطر، ثم يصوم أياما بدلها بعد رمضان، أو يُطعم فقيرا عن كل يوم، حسب حاله.',
        'ease_src': 'سورة البقرة، الآية ١٨٥',
        'extra': 'اجعل رمضان مميزا',
        'next': 'الصيام والصلاة معا', 'next_text': 'الصائم يحافظ على صلاته. راجع الصلاة خطوة بخطوة.',
        'go': 'دليل الصلاة',
        'refs_note': 'أقوال المذاهب في هذه الصفحة من الموسوعة الفقهية الكويتية (مادة: صوم).',
    },
    'en': {
        'title': 'How to Fast in Ramadan | Deen Yusr',
        'desc': 'A simple fasting guide: the fasting day from suhur to iftar, what breaks the fast and what does not, who may skip, Laylat al-Qadr and Zakat al-Fitr, with proofs and the views of the four schools.',
        'h1': 'How to fast',
        'lead': 'Fasting means not eating or drinking from the Fajr call to prayer until the Maghrib call to prayer, to get closer to Allah. Fasting Ramadan is one of the pillars of Islam.',
        'verse_src': 'Surah al-Baqarah 2:183',
        'verse_tr': '“O you who believe, fasting is prescribed for you as it was prescribed for those before you, so that you may become mindful of Allah.”',
        'day': 'The fasting day at a glance',
        'day_list': [('Suhur', 'Eat and drink before dawn'), ('Fajr call', 'Stop eating and drinking'),
                     ('The day', 'Fast, and guard your tongue'), ('Maghrib call', 'Break your fast right away')],
        'who': 'Who has to fast?',
        'who_list': ['Every Muslim who has reached puberty, has a healthy mind, is able to fast, and is not travelling.',
                     'Puberty starts when its signs appear, like wet dreams for boys and periods for girls.',
                     'Before puberty, children practise fasting, as the Companions had their children fast.'],
        'who_ev': ['"The pen is lifted from three: the sleeper until he wakes, the child until he reaches puberty, and the insane until he is sane." Abu Dawud (4403), at-Tirmidhi (1423).',
                   'Ar-Rubayyi\' bint Mu\'awwidh said about the fast of \'Ashura: we had our children fast, and made them toys of wool; when one of them cried for food, we gave him that until it was time to break the fast. al-Bukhari (1960), Muslim (1136).'],
        'who_note': 'If no signs appear, puberty is by age: 15 for the Shafi\'is, the Hanbalis and the two companions of Abu Hanifah; 18 for boys and 17 for girls for Abu Hanifah; and 18 in the well-known Maliki view.',
        'start': 'When does Ramadan start?',
        'start_text': 'Ramadan starts when the new moon is seen. If it is not seen, Sha\'ban is completed as 30 days. Your local mosque announces the start and the end of the month.',
        'start_ev': '"Fast when you see it and stop fasting when you see it. If it is hidden from you, complete Sha\'ban as thirty days." al-Bukhari (1909), Muslim (1081).',
        'steps': 'A fasting day, step by step',
        'do': 'What to do', 'say': 'What to say', 'refs': 'Proof and details', 'note': 'The schools: ',
        'badge': {'fard': 'Required in all four schools', 'sunna': 'Sunnah', 'diff': 'The schools differ'},
        'breaks': 'What breaks the fast',
        'breaks_lead': 'If you do any of these while remembering that you are fasting, your fast is broken, and you make up that day after Ramadan.',
        'agreed': 'All schools agree', 'differ': 'The schools differ',
        'ok': 'What does not break the fast',
        'ok_lead': 'These do not spoil your fast, so do not worry about them.',
        'cant': 'If you cannot fast',
        'cant_lead': 'Allah wants ease for us. Whoever has an excuse does not fast. Later they fast other days in place of the missed ones, or feed a poor person for each day, depending on the case.',
        'ease_src': 'Surah al-Baqarah 2:185: “Allah wants ease for you, and does not want hardship for you.”',
        'extra': 'Make Ramadan count',
        'next': 'Fasting and prayer together', 'next_text': 'A fasting person keeps up the prayer. Review the prayer step by step.',
        'go': 'Prayer guide',
        'refs_note': 'The views of the schools on this page are from al-Mawsu\'a al-Fiqhiyya al-Kuwaitiyya (entry: sawm).',
    },
}

STEPS = [
    {'badge': 'diff',
     'ar': {'t': 'انوِ الصيام من الليل',
            'do': ['انوِ بقلبك أنك ستصوم غدا. لا تحتاج أن تقولها بلسانك.', 'قيامك للسحور يكفي نيةً.'],
            'ev': ['«من لم يُبيّت الصيام قبل الفجر فلا صيام له». أبو داود (2454)، الترمذي (730)، النسائي (2331).'],
            'note': 'النية فرض باتفاق. وتكفي عند المالكية نية واحدة في أول رمضان للشهر كله، وتجب عند الشافعية والحنابلة لكل يوم من الليل، وتصح عند الحنفية في رمضان إلى ما قبل منتصف النهار.'},
     'en': {'t': 'Intend to fast, from the night before',
            'do': ['Intend in your heart that you will fast tomorrow. You do not need to say it out loud.', 'Getting up for suhur is enough as an intention.'],
            'ev': ['"Whoever does not intend the fast before dawn has no fast." Abu Dawud (2454), at-Tirmidhi (730), an-Nasa\'i (2331).'],
            'note': 'The intention is required by all. For the Malikis one intention at the start of Ramadan covers the whole month. For the Shafi\'is and Hanbalis it is needed every night. For the Hanafis it is valid in Ramadan until before midday.'}},
    {'badge': 'sunna',
     'ar': {'t': 'تسحّر قبل الفجر',
            'do': ['كُل واشرب قبل أذان الفجر، ولو قليلا.', 'الأفضل أن تؤخّر السحور إلى قُرب الفجر.', 'اشرب ماء كافيا، فالنهار طويل.'],
            'ev': ['«تسحّروا، فإن في السحور بركة». البخاري (1923)، مسلم (1095).',
                   'سُئل زيد بن ثابت رضي الله عنه: كم كان بين السحور والأذان؟ قال: قدر خمسين آية. البخاري (1921)، مسلم (1097).']},
     'en': {'t': 'Eat suhur before dawn',
            'do': ['Eat and drink before the Fajr call to prayer, even a little.', 'It is best to have suhur late, close to dawn.', 'Drink enough water: the day is long.'],
            'ev': ['"Eat suhur, for in suhur there is blessing." al-Bukhari (1923), Muslim (1095).',
                   'Zayd ibn Thabit was asked how long there was between suhur and the call to prayer. He said: as long as reciting fifty verses. al-Bukhari (1921), Muslim (1097).']}},
    {'badge': 'fard',
     'ar': {'t': 'توقف عند أذان الفجر',
            'do': ['عندما يؤذّن الفجر، توقف عن الأكل والشرب.', 'من هنا يبدأ صومك حتى المغرب.', 'ثم صلِّ الفجر.'],
            'ev': ['﴿وَكُلُوا وَاشْرَبُوا حَتَّىٰ يَتَبَيَّنَ لَكُمُ الْخَيْطُ الْأَبْيَضُ مِنَ الْخَيْطِ الْأَسْوَدِ مِنَ الْفَجْرِ ۖ ثُمَّ أَتِمُّوا الصِّيَامَ إِلَى اللَّيْلِ﴾ البقرة: ١٨٧.']},
     'en': {'t': 'Stop at the Fajr call to prayer',
            'do': ['When the Fajr call to prayer is made, stop eating and drinking.', 'Your fast starts here and lasts until Maghrib.', 'Then pray Fajr.'],
            'ev': ['"And eat and drink until the white thread of dawn becomes clear to you from the black thread, then complete the fast until the night." al-Baqarah 2:187.']}},
    {'badge': 'sunna', 'say': 'sabb',
     'ar': {'t': 'احفظ لسانك وأنت صائم',
            'do': ['الصيام ليس عن الطعام فقط. ابتعد عن الكذب والشتم والغيبة (أن تتكلم عن أحد بما يكره وهو غائب).', 'إذا شتمك أحد أو أراد أن يتشاجر معك، فلا تردّ عليه بالمثل، وقل له: إني صائم.'],
            'ev': ['«من لم يدع قول الزور والعمل به، فليس لله حاجة في أن يدع طعامه وشرابه». البخاري (1903).',
                   '«فإن سابّه أحد أو قاتله، فليقل: إني امرؤ صائم». البخاري (1904)، مسلم (1151).']},
     'en': {'t': 'Guard your tongue while fasting',
            'do': ['Fasting is not only about food. Stay away from lying, insults and backbiting (talking badly about someone behind their back).', 'If someone insults you or wants to fight you, do not answer the same way. Tell them: I am fasting.'],
            'ev': ['"Whoever does not give up false speech and acting on it, Allah has no need for him to give up his food and drink." al-Bukhari (1903).',
                   '"If someone insults him or fights him, let him say: I am fasting." al-Bukhari (1904), Muslim (1151).']}},
    {'badge': 'diff',
     'ar': {'t': 'إذا أكلت ناسيا',
            'do': ['إذا أكلت أو شربت وأنت ناسٍ أنك صائم، فتوقف فور أن تتذكر.', 'أكمل صومك. لم تفعل شيئا خاطئا.'],
            'ev': ['«من نسي وهو صائم فأكل أو شرب، فليُتمّ صومه، فإنما أطعمه الله وسقاه». البخاري (1933)، مسلم (1155).'],
            'note': 'صومك صحيح عند الحنفية والشافعية والحنابلة. وعند المالكية يُكمل صومه، ويقضي هذا اليوم إن كان الصوم فرضا مثل رمضان.'},
     'en': {'t': 'If you eat by mistake',
            'do': ['If you eat or drink because you forgot you are fasting, stop as soon as you remember.', 'Carry on fasting. You did nothing wrong.'],
            'ev': ['"Whoever forgets while fasting and eats or drinks, let him complete his fast, for it was Allah who fed him and gave him drink." al-Bukhari (1933), Muslim (1155).'],
            'note': 'The fast is valid for the Hanafis, Shafi\'is and Hanbalis. For the Malikis you carry on fasting, and make up that day if the fast was obligatory, like Ramadan.'}},
    {'badge': 'sunna', 'say': 'iftar',
     'ar': {'t': 'أفطر عند أذان المغرب',
            'do': ['عندما تغرب الشمس ويؤذّن المغرب، أفطر مباشرة ولا تتأخر.', 'ابدأ بتمرات، فإن لم تجد فبماء.', 'ثم صلِّ المغرب، ولا تُكثر من الطعام حتى لا تتعب.'],
            'ev': ['«لا يزال الناس بخير ما عجّلوا الفطر». البخاري (1957)، مسلم (1098).',
                   'كان النبي ﷺ يفطر قبل أن يصلي على رُطبات، فإن لم تكن فعلى تمرات، فإن لم تكن حسا حسوات من ماء. أبو داود (2356)، الترمذي (696).',
                   'كان النبي ﷺ إذا أفطر قال هذا الذكر. أبو داود (2357).']},
     'en': {'t': 'Break your fast at the Maghrib call',
            'do': ['When the sun sets and the Maghrib call to prayer is made, break your fast right away. Do not delay.', 'Start with some dates. If you have none, with water.', 'Then pray Maghrib, and do not overeat, so you do not feel heavy.'],
            'ev': ['"People will remain in good as long as they hurry to break the fast." al-Bukhari (1957), Muslim (1098).',
                   'The Prophet ﷺ would break his fast before praying with fresh dates; if there were none, with dry dates; if there were none, he took a few sips of water. Abu Dawud (2356), at-Tirmidhi (696).',
                   'When the Prophet ﷺ broke his fast, he would say these words. Abu Dawud (2357).']}},
]

BREAKS = {
    'ar': [
        ('agreed', 'الأكل والشرب عمدا، ومنه بلع معجون الأسنان أو ماء المضمضة.', '﴿وَكُلُوا وَاشْرَبُوا حَتَّىٰ يَتَبَيَّنَ لَكُمُ الْخَيْطُ الْأَبْيَضُ مِنَ الْخَيْطِ الْأَسْوَدِ مِنَ الْفَجْرِ﴾ البقرة: ١٨٧.'),
        ('agreed', 'الجماع (العلاقة بين الزوجين) في نهار رمضان. وعلى من فعله القضاء والكفارة.', 'حديث الرجل الذي وقع على امرأته في رمضان. البخاري (1936)، مسلم (1111).'),
        ('agreed', 'الحيض ودم النفاس، ولو جاء قبل المغرب بلحظة. تفطر الفتاة، ثم تقضي الصوم دون الصلاة.', 'قالت عائشة رضي الله عنها: كان يصيبنا ذلك، فنؤمر بقضاء الصوم ولا نؤمر بقضاء الصلاة. مسلم (335).'),
        ('agreed', 'التقيؤ عمدا. أما القيء الذي يغلبك فلا يفطّر.', '«من ذرعه القيء فليس عليه قضاء، ومن استقاء عمدا فليقض». أبو داود (2380)، الترمذي (720). واختلفت المذاهب في تفصيل القدر الذي يفطّر.'),
    ],
    'en': [
        ('agreed', 'Eating or drinking on purpose. This includes swallowing toothpaste or the water you rinse your mouth with.', '"And eat and drink until the white thread of dawn becomes clear to you from the black thread." al-Baqarah 2:187.'),
        ('agreed', 'Intercourse between husband and wife during the day in Ramadan. Whoever does it must make up the day and pay a heavy penalty (kaffarah).', 'The hadith of the man who slept with his wife in Ramadan. al-Bukhari (1936), Muslim (1111).'),
        ('agreed', 'Menstruation and post-birth bleeding, even if it starts a moment before Maghrib. She stops fasting, and later makes up the fasts but not the prayers.', '\'A\'ishah said: that would happen to us, and we were told to make up the fasts, and not told to make up the prayers. Muslim (335).'),
        ('agreed', 'Vomiting on purpose. Vomiting that you cannot stop does not break the fast.', '"Whoever is overcome by vomiting does not have to make up the day, and whoever vomits on purpose, let him make it up." Abu Dawud (2380), at-Tirmidhi (720). The schools differ on how much breaks the fast.'),
    ],
}

OK = {
    'ar': [
        ('agreed', 'أن تستيقظ جُنُبا (بعد احتلام مثلا). اغتسل وأكمل صومك.', 'كان النبي ﷺ يُصبح جُنُبا في رمضان ثم يصوم. البخاري (1925)، مسلم (1109).'),
        ('agreed', 'المضمضة والاستنشاق في الوضوء، بلا مبالغة.', '«وبالغ في الاستنشاق إلا أن تكون صائما». أبو داود (142)، الترمذي (788).'),
        ('agreed', 'الاستحمام، وصبّ الماء على رأسك من الحر أو العطش.', 'رأى بعض الصحابة النبي ﷺ يصبّ الماء على رأسه وهو صائم من العطش أو من الحر. أبو داود (2365).'),
        ('diff', 'السواك وتنظيف الأسنان بالفرشاة، بشرط ألا تبلع شيئا.', 'بوّب البخاري: باب السواك الرطب واليابس للصائم. ويكره الشافعية والحنابلة السواك بعد منتصف النهار.'),
        ('agreed', 'بلع الريق (اللعاب).', 'لا يمكن الاحتراز منه، فلا يفطّر باتفاق.'),
    ],
    'en': [
        ('agreed', 'Waking up in a state that needs ghusl (after a wet dream, for example). Take a bath and carry on fasting.', 'The Prophet ﷺ would wake up in that state in Ramadan and then fast. al-Bukhari (1925), Muslim (1109).'),
        ('agreed', 'Rinsing the mouth and nose in wudu, without breathing the water in deeply.', '"Breathe the water deep into the nose, unless you are fasting." Abu Dawud (142), at-Tirmidhi (788).'),
        ('agreed', 'Taking a shower, or pouring water on your head because of heat or thirst.', 'Some Companions saw the Prophet ﷺ pour water on his head while fasting, because of thirst or heat. Abu Dawud (2365).'),
        ('diff', 'Using a siwak or brushing your teeth, as long as you swallow nothing.', 'al-Bukhari has a chapter: "Fresh and dry siwak for the fasting person". The Shafi\'is and Hanbalis dislike siwak after midday.'),
        ('agreed', 'Swallowing your own saliva.', 'It cannot be avoided, so it does not break the fast, by agreement.'),
    ],
}

CANT = {
    'ar': [
        ('المريض والمسافر', 'يجوز لهما ألا يصوما، ثم يصومان أياما بدلها بعد رمضان. ومسافة السفر هي نفسها التي تُقصر فيها الصلاة.',
         '﴿فَمَن كَانَ مِنكُم مَّرِيضًا أَوْ عَلَىٰ سَفَرٍ فَعِدَّةٌ مِّنْ أَيَّامٍ أُخَرَ﴾ البقرة: ١٨٤.'),
        ('الفتاة في أيام الحيض، والمرأة بعد الولادة', 'لا تصوم، ثم تصوم أياما بدلها بعد رمضان.', 'مسلم (335).'),
        ('كبير السن، والمريض بمرض لا يُرجى أن يُشفى منه', 'لا يصوم، ويُطعم فقيرا عن كل يوم.',
         '﴿وَعَلَى الَّذِينَ يُطِيقُونَهُ فِدْيَةٌ طَعَامُ مِسْكِينٍ﴾ البقرة: ١٨٤، وفسّرها ابن عباس بالشيخ الكبير والمرأة الكبيرة. البخاري (4505). والإطعام واجب عند الحنفية والشافعية والحنابلة، ومستحب عند المالكية.'),
        ('متى تصوم الأيام التي فاتتك؟', 'صُمها قبل أن يأتي رمضان التالي.', 'قالت عائشة رضي الله عنها: كان يكون عليّ الصوم من رمضان، فما أستطيع أن أقضيه إلا في شعبان. البخاري (1950)، مسلم (1146).'),
    ],
    'en': [
        ('Sick people and travellers', 'They may skip the fast, then make up the days after Ramadan. The travel distance is the same one for shortening the prayer.',
         '"Whoever among you is sick or on a journey, then an equal number of other days." al-Baqarah 2:184.'),
        ('Women during their period or after birth', 'They must not fast, and make up the days after Ramadan.', 'Muslim (335).'),
        ('The very old, and those with an illness that will not go away', 'They do not fast, and feed one poor person for each day.',
         '"And on those who can only fast with great hardship, a ransom: feeding a poor person." al-Baqarah 2:184. Ibn \'Abbas explained it as the old man and the old woman. al-Bukhari (4505). Feeding is required for the Hanafis, Shafi\'is and Hanbalis, and recommended for the Malikis.'),
        ('When to make up', 'Make up the days you owe before the next Ramadan comes.', '\'A\'ishah said: I would owe fasts from Ramadan and could only make them up in Sha\'ban. al-Bukhari (1950), Muslim (1146).'),
    ],
}

EXTRA = {
    'ar': [
        ('صم بإيمان', 'صم رمضان مؤمنا بالله، ترجو الأجر منه.', '«من صام رمضان إيمانا واحتسابا غُفر له ما تقدّم من ذنبه». البخاري (38)، مسلم (760).', None),
        ('صلاة التراويح', 'صلِّ في ليالي رمضان بعد العشاء، في المسجد أو في البيت.', '«من قام رمضان إيمانا واحتسابا غُفر له ما تقدّم من ذنبه». البخاري (37)، مسلم (759).', None),
        ('القرآن والصدقة', 'اقرأ القرآن كل يوم ولو قليلا، وتصدّق ولو بشيء صغير.', 'كان النبي ﷺ أجود الناس، وكان أجود ما يكون في رمضان حين يلقاه جبريل فيدارسه القرآن. البخاري (6)، مسلم (2308).', None),
        ('ليلة القدر', 'اجتهد في الدعاء والصلاة في العشر الأواخر، خاصة الليالي الفردية.', '«تحرّوا ليلة القدر في الوتر من العشر الأواخر من رمضان». البخاري (2017). وعلّم النبي ﷺ عائشة أن تقول فيها هذا الدعاء. الترمذي (3513)، ابن ماجه (3850).', 'qadr'),
        ('زكاة الفطر والعيد', 'أخرج زكاة الفطر قبل صلاة العيد: صاع من طعام، مثل الأرز أو التمر، عن كل فرد في البيت. والصاع أربع حفنات بالكفين معا. ولا تصم يوم العيد.', 'فرض رسول الله ﷺ زكاة الفطر صاعا من تمر أو صاعا من شعير على الصغير والكبير من المسلمين، وأمر بها أن تؤدّى قبل خروج الناس إلى الصلاة. البخاري (1503)، مسلم (984). ونهى ﷺ عن صيام يوم الفطر ويوم الأضحى. البخاري (1990)، مسلم (1137). ويجوز إخراجها نقودا عند الحنفية، وتُخرج طعاما عند المالكية والشافعية والحنابلة.', None),
    ],
    'en': [
        ('Fast with faith', 'Fast Ramadan believing in Allah and hoping for His reward.', '"Whoever fasts Ramadan out of faith and hoping for reward, his past sins are forgiven." al-Bukhari (38), Muslim (760).', None),
        ('Taraweeh prayer', 'Pray at night in Ramadan after \'Isha, at the mosque or at home.', '"Whoever prays at night in Ramadan out of faith and hoping for reward, his past sins are forgiven." al-Bukhari (37), Muslim (759).', None),
        ('Quran and charity', 'Read some Quran every day, even a little, and give in charity, even something small.', 'The Prophet ﷺ was the most generous of people, and most generous in Ramadan, when Jibril met him to study the Quran with him. al-Bukhari (6), Muslim (2308).', None),
        ('Laylat al-Qadr', 'Make extra effort in prayer and du\'a in the last ten nights, especially the odd nights.', '"Look for Laylat al-Qadr in the odd nights of the last ten of Ramadan." al-Bukhari (2017). The Prophet ﷺ taught \'A\'ishah to say this du\'a on it. at-Tirmidhi (3513), Ibn Majah (3850).', 'qadr'),
        ('Zakat al-Fitr and Eid', 'Pay Zakat al-Fitr before the Eid prayer: one sa\' of food, like rice or dates, for each person in the home. A sa\' is four double handfuls. Do not fast on the day of Eid.', 'The Messenger of Allah ﷺ made Zakat al-Fitr a duty, a sa\' of dates or a sa\' of barley, on young and old among the Muslims, and ordered it to be given before people go out to the prayer. al-Bukhari (1503), Muslim (984). He ﷺ forbade fasting on the day of Eid al-Fitr and Eid al-Adha. al-Bukhari (1990), Muslim (1137). The Hanafis allow paying it in money; the Malikis, Shafi\'is and Hanbalis pay it in food.', None),
    ],
}

CSS = '''<style>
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
.day{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0;padding:0;list-style:none}
.day li{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:10px 8px;text-align:center;font-size:.9rem;line-height:1.4}
.day b{display:block;color:var(--lapis);font-size:1rem}
@media (max-width:520px){.day{grid-template-columns:repeat(2,1fr)}}
.step-head{display:flex;gap:12px;align-items:center}
.num{flex:0 0 auto;width:42px;height:42px;border-radius:50%;background:var(--lapis);color:var(--surface);display:grid;place-items:center;font-weight:700;font-size:1.1rem}
.step-head h3{margin:0;font-size:1.25rem;line-height:1.4}
.badge{display:inline-block;font-size:.8rem;padding:1px 10px;border-radius:6px;font-weight:600;line-height:1.8;background:var(--lapis-soft);color:var(--lapis)}
.badge.fard{background:var(--lapis);color:var(--surface)}
.badge.diff{background:transparent;border:1px solid var(--gold);color:var(--gold)}
h4{font-size:1rem;color:var(--lapis);margin:16px 0 6px}
.say{background:var(--surface2);border-radius:12px;padding:12px 16px}
.say .ar{font-family:"Scheherazade New",serif;font-size:1.6rem;line-height:2;margin:0;direction:rtl}
.say .tl{margin:.4rem 0 0;font-style:italic;font-weight:600}
.say .mean{margin:.3rem 0 0;color:var(--muted)}
details{margin-top:14px;border-top:1px solid var(--line);padding-top:10px}
summary{cursor:pointer;color:var(--lapis);font-weight:700}
.ev{border-inline-start:3px solid var(--gold);padding:4px 12px;margin:8px 0;font-size:.95rem}
.note{background:var(--surface2);border-radius:10px;padding:10px 14px;font-size:.92rem;margin:10px 0 0}
.note b{color:var(--gold)}
.list li{margin-bottom:12px}
.list .ev{margin:4px 0 0}
.tip{border:1px dashed var(--lapis);border-radius:12px;padding:12px 16px;margin-bottom:12px;text-align:center}
.tip .verse{margin:0;font-size:1.4rem}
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
         '<div><h3>' + e(c['t']) + '</h3><span class="badge ' + s['badge'] + '">' + u['badge'][s['badge']] + '</span></div></div>'
         '<h4>' + u['do'] + '</h4><ul>' + ''.join('<li>' + e(x) + '</li>' for x in c['do']) + '</ul>')
    if s.get('say'):
        h += '<h4>' + u['say'] + '</h4>' + say_html(s['say'], lang)
    h += '<details><summary>' + u['refs'] + '</summary>' + ''.join('<p class="ev">' + e(x) + '</p>' for x in c['ev'])
    if c.get('note'):
        h += '<p class="note"><b>' + u['note'] + '</b>' + e(c['note']) + '</p>'
    return h + '</details></article>\n'


def badged(items, lang):
    u = UI[lang]
    return ''.join('<li><b>' + e(what) + '</b> <span class="badge' + ('' if kind == 'agreed' else ' diff') + '">'
                   + u['agreed' if kind == 'agreed' else 'differ'] + '</span><p class="ev">' + e(why) + '</p></li>' for kind, what, why in items)


def body(lang):
    u = UI[lang]
    tr = '<p class="verse-tr">' + u['verse_tr'] + '</p>' if u['verse_tr'] else ''
    h = ('<header class="hero wrap"><h1>' + u['h1'] + '</h1><p class="lead">' + u['lead'] + '</p>'
         '<p class="verse" lang="ar">﴿' + VERSE + '﴾</p>' + tr + '<p class="src">' + u['verse_src'] + '</p></header>\n'
         '<main id="content" class="wrap">\n'
         '<h2 class="sec">' + u['day'] + '</h2><ol class="day">' + ''.join('<li><b>' + e(a) + '</b>' + e(b) + '</li>' for a, b in u['day_list']) + '</ol>\n'
         '<h2 class="sec" id="who">' + u['who'] + '</h2><div class="card"><ul>' + ''.join('<li>' + e(x) + '</li>' for x in u['who_list']) + '</ul>'
         '<details><summary>' + u['refs'] + '</summary>' + ''.join('<p class="ev">' + e(x) + '</p>' for x in u['who_ev'])
         + '<p class="note"><b>' + u['note'] + '</b>' + e(u['who_note']) + '</p></details></div>\n'
         '<h2 class="sec" id="start">' + u['start'] + '</h2><div class="card"><p style="margin:0">' + e(u['start_text']) + '</p><p class="ev">' + e(u['start_ev']) + '</p></div>\n'
         '<h2 class="sec" id="steps">' + u['steps'] + '</h2>\n' + ''.join(step_html(i, s, lang) for i, s in enumerate(STEPS)) +
         '<h2 class="sec" id="breaks">' + u['breaks'] + '</h2><div class="card list"><p style="margin-top:0">' + u['breaks_lead'] + '</p><ul>' + badged(BREAKS[lang], lang) + '</ul></div>\n'
         '<h2 class="sec" id="ok">' + u['ok'] + '</h2><div class="card list"><p style="margin-top:0">' + u['ok_lead'] + '</p><ul>' + badged(OK[lang], lang) + '</ul></div>\n'
         '<h2 class="sec" id="excuse">' + u['cant'] + '</h2><div class="card list">'
         '<div class="tip"><p class="verse" lang="ar">﴿' + EASE + '﴾</p><p class="src">' + u['ease_src'] + '</p></div>'
         '<p style="margin-top:0">' + u['cant_lead'] + '</p><ul>'
         + ''.join('<li><b>' + e(a) + ':</b> ' + e(b) + '<p class="ev">' + e(c) + '</p></li>' for a, b, c in CANT[lang]) + '</ul></div>\n'
         '<h2 class="sec" id="ramadan">' + u['extra'] + '</h2><div class="card list"><ul>')
    for a, b, c, say in EXTRA[lang]:
        h += '<li><b>' + e(a) + ':</b> ' + e(b) + (say_html(say, lang) if say else '') + '<p class="ev">' + e(c) + '</p></li>'
    h += ('</ul></div>\n'
          '<a class="card next" href="' + PAGES['salah'][lang] + '"><h2 class="sec" style="margin:0">' + u['next'] + '</h2><p style="margin:6px 0 0">' + u['next_text'] + '</p>'
          '<span class="go">' + u['go'] + '</span></a>\n'
          '<p class="small">' + u['refs_note'] + '</p>\n</main>\n')
    return h


# Egyptian Arabic: the Fusha content with each string swapped through eg.json (layout.egify)
eg, eg_done = egify(os.path.join(HERE, 'eg.json'))
UI['eg'] = eg(UI['ar'])
BREAKS['eg'] = eg(BREAKS['ar'])
OK['eg'] = eg(OK['ar'])
CANT['eg'] = eg(CANT['ar'])
EXTRA['eg'] = eg(EXTRA['ar'])
for s in STEPS:
    s['eg'] = eg(s['ar'])
eg_done()

out = os.path.join(PUBLIC, 'siyam')
os.makedirs(out, exist_ok=True)
for name, lang, redirect in (('index.html', 'ar', True), ('ar.html', 'ar', False), ('en.html', 'en', False), ('eg.html', 'eg', False)):
    u = UI[lang]
    open(os.path.join(out, name), 'w', encoding='utf-8').write(
        page(lang, u['title'], u['desc'], SITE + PAGES['siyam'][lang], body(lang), 'siyam', redirect=redirect, extra_head=CSS))
print('built public/siyam: index.html, ar.html, en.html, eg.html')
