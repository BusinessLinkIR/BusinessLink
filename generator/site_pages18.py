#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""صفحات اختصاصی ۷ گام ساخت فصل («صفر تا صد»، ابزار به ابزار) — جامع، دوزبانه، با FAQ و JSON-LD.
هر گام: خلاصهٔ مدیریتی، چرا سرنوشت‌ساز است، الگوی جهانی BNI، اجرای هم‌افزا ابزار به ابزار،
چک‌لیست اجرا، اشتباه‌های رایج، سنجه‌های موفقیت، پرسش‌های متداول و بک‌لینک داخلی به پایگاه دانش."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from article_lib import TAG_TAX

STEPS = [
 dict(slug='step-1-core-group', num='۰۱', n_en='01',
      fa='گام ۱ — هستهٔ اولیه و تولد فصل', en='Step 1 — Core Group & Chapter Birth',
      img='/assets/img/hero-handshake.jpg', alt='دست‌دادن بنیان‌گذاران فصل',
      desc_fa='از ۱۵ تا ۲۰ بنیان‌گذار هم‌نظر تا فصل رسمی: طراحی صندلی‌های صنعت، حلقه‌های تماس مکمل و مربی راه‌انداز — قبل از لانچ، نه بعد از آن.',
      desc_en='From 15–20 like-minded founders to an official chapter: industry seats, complementary contact circles and a launch director — designed before launch, not after.',
      tldr_fa=['فصل با تبلیغ ساخته نمی‌شود؛ با «هستهٔ بنیان‌گذار» ساخته می‌شود — ۱۵ تا ۲۰ آدم درست.',
               'صندلی‌ها و حلقه‌های مکمل از روز اول طراحی می‌شوند؛ ترکیب اشتباه = ارجاع ضعیف برای همیشه.',
               'لانچ رسمی فقط وقتی است که ریتم جلسه و قواعد ارجاع در ۳ جلسهٔ آزمایشی جا افتاده باشد.'],
      tldr_en=['Chapters are not built with ads; they are built with a founding core — the right 15–20 people.',
               'Seats and complementary circles are designed on day one; the wrong mix means weak referrals forever.',
               'Official launch happens only after rhythm and referral rules settle in three rehearsal meetings.'],
      why_fa='ترکیب بنیان‌گذارها، «ژنِ» فصل است. اگر در هستهٔ اولیه صنعت‌های مکمل نباشند (املاک کنار خدمات ساختمان، بیمه کنار مشاور مالی، تبلیغات کنار چاپ)، ماشین ارجاع از روز اول بی‌موتور می‌ماند و بعداً هیچ ابزاری آن را جبران نمی‌کند. تجربهٔ جهانی نشان می‌دهد فصل‌هایی که با هستهٔ طراحی‌شده راه افتاده‌اند، در سال اول دو تا سه برابر فصل‌های «هرکسی که آمد» ارجاع ثبت می‌کنند.',
      why_en='The founding mix is the chapter\'s DNA. If complementary industries are missing from the core (real estate next to construction services, insurance next to financial advisory, advertising next to print), the referral machine starts engine-less and no later tool can compensate. Global experience shows chapters launched from a designed core register two to three times more referrals in year one.',
      bni_fa='در الگوی BNI، پیش از لانچ یک «Core Group» شکل می‌گیرد و یک «Launch Director» مسئول کیفیت است: صندلی‌ها قبل از لانچ پر و قفل می‌شوند، ریتم جلسه تمرین می‌شود و هیچ عضوی بدون مصاحبه وارد نمی‌شود.',
      bni_en='In the BNI model, a Core Group forms before launch with a Launch Director responsible for quality: seats are filled and locked before launch, the meeting rhythm is rehearsed, and nobody joins without an interview.',
      impl=[('فهرست ۲۵ تا ۳۰ صنعت هدف را با «حلقه‌های تماس مکمل» بچینید — هر صندلی باید دست‌کم دو صندلی مکمل داشته باشد.', 'Lay out 25–30 target industries with complementary contact circles — every seat needs at least two complementary seats.'),
            ('۱۵ تا ۲۰ بنیان‌گذار را با مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای انتخاب کنید، نه با آشنایی.', 'Select 15–20 founders via the 20-minute validation interview, not through acquaintanceship.'),
            ('سه جلسهٔ آزمایشی با دستور جلسهٔ نهایی برگزار کنید تا ریتم ۶۰ دقیقه جا بیفتد.', 'Run three rehearsal meetings with the final agenda so the 60-minute rhythm settles.'),
            ('مربی راه‌انداز را از میان اعضای باتجربه تعیین کنید؛ نقش او کیفیت، نه مدیریت روانه است.', 'Appoint a launch director among experienced members; the role is quality, not crowd management.'),
            ('تاریخ لانچ را فقط بعد از پر شدن حداقل ۱۸ صندلی تعیین کنید.', 'Set the launch date only after at least 18 seats are filled.')],
      check_fa=['لیست صندلی‌ها + دو صندلی مکمل برای هر صنعت نوشته شده است',
                '۱۵+ بنیان‌گذار با مصاحبه تأیید شده‌اند',
                '۳ جلسهٔ آزمایشی با همان دستور جلسهٔ رسمی برگزار شده است',
                'مربی راه‌انداز و تیم راهبری ۳ نفره تعیین شده است',
                'تاریخ لانچ و هدف ۲۵ عضو تا روز نودم اعلام شده است'],
      check_en=['Seat map + two complementary seats per industry are documented',
                '15+ founders validated through interviews',
                'Three rehearsal meetings held with the official agenda',
                'Launch director and a 3-person leadership team appointed',
                'Launch date and the 25-member 90-day target announced'],
      mistakes_fa=['پر کردن صندلی‌ها با «هر کسی که هست» — تناسب صنایع قربانی سرعت می‌شود.',
                   'لانچ زودتر از تمرین ریتم — جلسه‌های بی‌نظم به اعتماد اولیه ضربه می‌زند.',
                   'قول صندلی انحصاری به دو نفر از یک صنعت — رقابت درون‌گروهی از روز اول.'],
      mistakes_en=['Filling seats with "whoever shows up" — industry fit sacrificed for speed.',
                   'Launching before the rhythm is rehearsed — disorderly meetings damage early trust.',
                   'Promising the same exclusive seat to two people of one industry — day-one internal rivalry.'],
      kpis_fa=['۳ جلسهٔ آزمایشی با حضور +۹۰٪ بنیان‌گذاران', '۱۸ صندلی پر قبل از تعیین تاریخ لانچ',
               '۱۰۰٪ اعضا با مصاحبهٔ اعتبارسنجی', 'نقشهٔ صندلی مکمل برای ۲۵ صنعت'],
      kpis_en=['3 rehearsal meetings with 90%+ founder attendance', '18 seats filled before the launch date is set',
               '100% of members validated via interview', 'Complementary seat map covering 25 industries'],
      faq=[('چند نفر برای شروع یک فصل لازم است؟', 'How many people are needed to start a chapter?',
            'حداقل ۱۵ و ایده‌آل ۲۰ بنیان‌گذار؛ زیر این عدد، تنوع صنعت و انرژی جلسه کافی نیست و فصل در ماه‌های اول فرسوده می‌شود.',
            'At least 15, ideally 20 founders; below that, industry variety and meeting energy are insufficient and the chapter burns out in the first months.'),
           ('اگر دو نفر از یک صنعت بخواهند عضو شوند چه؟', 'What if two people from the same industry want to join?',
            'صندلی انحصاری است؛ نفر دوم به «لیست انتظار صنعت» می‌رود یا در فصل دیگری از همان شهر جا می‌گیرد. این انحصار، موتور خالص بودن ارجاع‌هاست.',
            'Seats are exclusive; the second person joins that industry\'s waitlist or another chapter in the same city. This exclusivity keeps referrals pure.'),
           ('مربی راه‌انداز چه کسی است؟', 'Who is the launch director?',
            'عضوی باتجربه از تیم هم‌افزا یا رئیس فصلِ فصل‌های قبلی که کیفیت جلسه‌های آزمایشی، مصاحبه‌ها و آموزش ورود را تضمین می‌کند.',
            'An experienced member of the HamAfza team or a past chapter president who guarantees the quality of rehearsals, interviews and onboarding.'),
           ('چرا «حلقهٔ تماس مکمل» این‌قدر مهم است؟', 'Why are complementary contact circles so important?',
            'چون ارجاع طبیعی بین صنعت‌های مکمل جاری می‌شود: مشتری املاک به خدمات ساختمان، بیمه‌گذار به مشاور مالی. نقشهٔ مکمل‌ها، مسیر ارجاع را از قبل می‌سازد.',
            'Because natural referral flows between complementary industries: a real-estate client needs construction services, an insured client needs financial advice. The complement map pre-builds referral paths.')],
      related=[('zero-to-hundred.html', 'نقشهٔ کامل صفر تا صد'), ('start-a-chapter.html', 'تأسیس فصل در شهر شما'),
               ('one-to-one-meeting.html', 'مقالهٔ تک‌به‌تک'), ('gains-profiling.html', 'مقالهٔ پروفایل GAINS')],
      ), 
 dict(slug='step-2-membership-funnel', num='۰۲', n_en='02',
      fa='گام ۲ — قیف عضویت و صندلی انحصاری', en='Step 2 — Membership Funnel & Exclusive Seats',
      img='/assets/img/hero-join.jpg', alt='مسیر عضویت هم‌افزا',
      desc_fa='بازدیدکننده ← درخواست ← مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای ← تأیید و اعلام در جلسه — با یک صندلی انحصاری برای هر صنعت در هر فصل.',
      desc_en='Visitor → application → 20-minute validation interview → approval and announcement in the meeting — one exclusive seat per industry per chapter.',
      tldr_fa=['ورود به فصل یک قیف ۵ مرحله‌ای است؛ هر مرحله فیلتر کیفیت است، نه تشریفات.',
               'مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای قلب قیف است: ظرفیت ارجاع‌دهی واقعی متزکسنجیده می‌شود.',
               'صندلی انحصاری صنعت، رقابت درونی را صفر می‌کند و انگیزهٔ معرفی را خالص نگه می‌دارد.'],
      tldr_en=['Entry is a five-stage funnel; every stage is a quality filter, not ceremony.',
               'The 20-minute validation interview is the funnel\'s heart: real referral capacity is measured.',
               'Industry seat exclusivity zeroes internal rivalry and keeps referral motives pure.'],
      why_fa='کیفیت شبکه را «کی وارد شده» تعیین می‌کند، نه «چند نفر وارد شده‌اند». یک عضو بی‌ظرفیت، سهم ارجاع همه را می‌خورَد و اعتماد جلسه را می‌فرساید. قیف سخت‌گیرانه یعنی هر عضو از روز اول یک دارایی است؛ صندلی انحصاری هم یعنی رئیس املاک در جلسه می‌داند هر معرفیِ مسکوت، تنها رقیبش عضو همان صنعت در فصل دیگر است.',
      why_en='Network quality is set by who enters, not how many. A zero-capacity member eats everyone\'s referral share and erodes meeting trust. A strict funnel means every member is an asset from day one; seat exclusivity means the real-estate broker knows every unpassed referral competes only with the same-industry member in another chapter.',
      bni_fa='الگوی BNI: درخواست کتبی + مصاحبهٔ کمیتهٔ عضویت + استعلام از دو معرف + رأی کمیته + اعلام در جلسه و تمدید سالانه به‌عنوان داوری دوم کیفیت.',
      bni_en='The BNI pattern: written application + membership committee interview + two referee checks + committee vote + announcement in the meeting, with annual renewal as the second quality verdict.',
      impl=[('فرم درخواست شفاف: خدمات کلیدی، صنعت، ظرفیت پذیرش، دو معرف.', 'A transparent application: key services, industry, fulfillment capacity, two referees.'),
            ('مصاحبهٔ ۲۰ دقیقه‌ای با پنج پرسش استاندارد ظرفیت ارجاع — نه رزومه‌خوانی.', 'A 20-minute interview with five standard referral-capacity questions — not résumé reading.'),
            ('استعلام از دو معرف در ۷۲ ساعت؛ بدون استعلام، تأیید نیست.', 'Two referee checks within 72 hours; no check, no approval.'),
            ('اعلام تأیید در جلسهٔ علنی و معرفی ۶۰ ثانیه‌ای از هفتهٔ بعد.', 'Public announcement of approval in the meeting and a 60-second intro from next week.'),
            ('تمدید سالانه با مرور چراغ فعالیت — عضو زرد و قرمز وارد گفت‌وگوی کیفیت می‌شود.', 'Annual renewal with a traffic-light review — yellow and red members enter a quality conversation.')],
      check_fa=['فرم درخواست با ۵ فیلد کلیدی فعال است', 'پروتکل مصاحبهٔ ۲۰ دقیقه‌ای مکتوب شده است',
                'کمیتهٔ ۳ نفرهٔ عضویت تعیین شده است', 'زمان پاسخ به هر درخواست زیر ۷ روز است',
                'لیست انتظار صنایع پرتعارض ساخته شده است'],
      check_en=['Application form live with 5 key fields', '20-minute interview protocol documented',
                '3-person membership committee appointed', 'Response time to any application under 7 days',
                'Waitlist built for contested industries'],
      mistakes_fa=['پرش سریع از مصاحبه برای «پر کردن جلسه» — کیفیت فدای تعداد.',
                   'قول صندلی به دو صنعتِ رقیب در یک فصل.',
                   'بی‌اعتنا به استعلام معرف‌ها — دروازهٔ اصلی فیلتر از کار می‌افتد.'],
      mistakes_en=['Skipping interviews to "fill the room" — quality traded for headcount.',
                   'Promising one seat to two competing businesses in one chapter.',
                   'Ignoring referee checks — the main gate stops working.'],
      kpis_fa=['نرخ تبدیل درخواست به عضو ۶۰–۷۰٪', 'پاسخ به هر درخواست زیر ۷ روز',
               '۰ تعارض صندلی پس از تأیید', 'تمدید سالانه بالای ۸۵٪'],
      kpis_en=['Application-to-member conversion 60–70%', 'Every application answered within 7 days',
               'Zero seat conflicts after approval', 'Annual renewal above 85%'],
      faq=[('مصاحبهٔ اعتبارسنجی دقیقاً چه چیزی را می‌سنجد؟', 'What does the validation interview actually measure?',
            'پنج چیز: شفافیت خدمات، ظرفیت پذیرش مشتری جدید، کیفیت شبکهٔ فعلی، تعهد به حضور هفتگی و فرهنگ ارجاع‌دهی — نه فقط اعتبار کسب‌وکار.',
            'Five things: clarity of services, capacity for new customers, quality of the current network, commitment to weekly attendance, and referral culture — not just business credibility.'),
           ('اگر صنعت من در فصل قبلاً پر شده چه؟', 'What if my industry seat is already taken?',
            'به لیست انتظار همان فصل یا فصل دیگر شهر می‌روید. گزینهٔ سوم: راه‌اندازی فصل دوم همان شهر از همین گام.',
            'You join that chapter\'s waitlist or another chapter in the city. Third option: launching the city\'s second chapter starts right here.'),
           ('چرا تمدید سالانه لازم است؟', 'Why is annual renewal necessary?',
            'چون کیفیت شبکه پویاست. تمدید، داوری دوم است: عضوی که سالی را بدون فعالیت گذرانده، جای خود را به کسی می‌دهد که ظرفیت واقعی دارد.',
            'Because network quality is dynamic. Renewal is the second verdict: a member who spent the year inactive gives the seat to someone with real capacity.'),
           ('هزینهٔ عضویت در این گام چگونه تعیین می‌شود؟', 'How is the membership fee set at this stage?',
            'پس از مصاحبه و در گفت‌وگوی شفاف بر اساس سطح عضویت؛ اعداد دقیق در صفحهٔ عضویت و متن برنامهٔ کسب‌وکار منتشر شده است.',
            'After the interview, in a transparent conversation based on the membership tier; exact figures are published on the membership page and in the business plan.')],
      related=[('join.html', 'سطوح عضویت و درخواست'), ('member.html', 'پورتال عضو'),
               ('warren-buffett-trust.html', 'مقالهٔ اعتماد وارن بافیت'), ('zero-to-hundred.html', 'نقشهٔ صفر تا صد')],
      ),
 dict(slug='step-3-member-success-program', num='۰۳', n_en='03',
      fa='گام ۳ — آموزش ورود: مسیر موفقیت عضو', en='Step 3 — Onboarding: Member Success Program',
      img='/assets/img/hero-academy.jpg', alt='آموزش ورود اعضای فصل',
      desc_fa='دورهٔ موفقیت عضو (MSP) و مسیر هفت‌گام عضو جدید: از تکمیل پروفایل GAINS تا آوردن اولین بازدیدکننده — پیش‌شرط ارائهٔ شاخص.',
      desc_en='The Member Success Program and the new-member seven-step path: from completing the GAINS profile to bringing the first visitor — a prerequisite for the featured presentation.',
      tldr_fa=['تأیید عضویت شروعِ آموزش است؛ عضوِ بدون آموزش، سال اول را «تماشاگر» می‌ماند.',
               'MSP قواعد بازی را یک‌جا منتقل می‌کند: قواعد ارجاع، ساختار جلسه، فن ارائهٔ ۶۰ ثانیه.',
               'مسیر هفت‌گام در پورتال ردیابی می‌شود؛ هیچ گامی مخفی نمی‌ماند.'],
      tldr_en=['Approval is the start of training; an untrained member stays a spectator in year one.',
               'MSP transfers the rules of the game in one place: referral rules, meeting structure, 60-second pitch craft.',
               'The seven-step path is tracked in the portal; no step stays hidden.'],
      why_fa='بیشترین ریزش عضو در ۹۰ روز اول اتفاق می‌افتد — دقیقاً وقتی عضو هنوز «زبان فصل» را یاد نگرفته. آموزش ورود، عضو را از «مشتریِ عضویت» به «تولیدکنندهٔ ارجاع» تبدیل می‌کند و همین فاصله است که ارجاع سال اول را از صفر به ده‌ها می‌رساند. عضو آموزش‌دیده هم دو برابر زودتر اولین قرارداد ارجاعی‌اش را می‌بندد.',
      why_en='Most churn happens in the first 90 days — exactly when the member has not yet learned the chapter\'s language. Onboarding converts a "membership customer" into a "referral producer", and that gap takes year-one referrals from zero to dozens. Trained members also close their first referred contract twice as fast.',
      bni_fa='الگوی BNI: Member Success Program اجباری در ۹۰ روز اول + جایزهٔ Notable Networker برای ۶۰ روز اول فعال + مسیر عضو جدید با امضا و ردیابی.',
      bni_en='The BNI pattern: a mandatory Member Success Program in the first 90 days + a Notable Networker award for the first active 60 days + a signed, tracked new-member path.',
      impl=[('دورهٔ MSP در دو هفتهٔ اول عضویت — حضوری یا آنلاین با آزمون.', 'MSP within the first two weeks — in person or online with a test.'),
            ('پروفایل GAINS کامل تا پایان هفتهٔ دوم؛ ورودی «تطبیق انسانی» همین است.', 'Complete GAINS profile by week two; it feeds the human matching engine.'),
            ('تک‌به‌تک اول با دو عضو مکمل در ماه اول — برنامه‌ریزی‌شده در پورتال.', 'First 1-2-1 with two complementary members in month one — scheduled in the portal.'),
            ('اولین بازدیدکننده تا روز ۶۰ — خودِ عضو معرف فرهنگ مهمان‌نوازی است.', 'First visitor by day 60 — the member personifies the guest culture.'),
            ('آزمون پایانی MSP؛ بدون قبولی، نوبت ارائهٔ شاخص به تعویق می‌افتد.', 'Final MSP test; without passing, the featured-presentation slot is postponed.')],
      check_fa=['MSP برای ۱۰۰٪ اعضای جدید برگزار شده است', 'پروفایل GAINS همه در پورتال کامل است',
                'هر عضو ماه اول دو تک‌به‌تک داشته است', 'مسیر ۷ گام برای هر عضو در پورتال فعال است',
                'نخستین بازدیدکنندهٔ هر عضو ثبت شده است'],
      check_en=['MSP delivered to 100% of new members', 'Every GAINS profile complete in the portal',
                'Each member held two 1-2-1s in month one', 'The 7-step path active per member in the portal',
                'Each member\'s first visitor recorded'],
      mistakes_fa=['فرستادن عضو به جلسه بدون MSP — همان عضو سه ماه بعد غایب است.',
                   'پروفایل GAINS نیمه‌کاره — موتور تطبیق کور می‌شود.',
                   'تک‌به‌تک اول با «هم‌صنعت» — به‌جای صنعت مکمل.'],
      mistakes_en=['Sending members to meetings without MSP — the same member is absent three months later.',
                   'Half-finished GAINS profiles — the matching engine goes blind.',
                   'A first 1-2-1 with a same-industry member — instead of a complementary one.'],
      kpis_fa=['تکمیل MSP در ۱۴ روز اول برای ۱۰۰٪ اعضا', 'پروفایل GAINS کامل ۱۰۰٪',
               'دو تک‌به‌تک در ماه اول برای هر عضو', 'بازدیدکنندهٔ اول تا روز ۶۰'],
      kpis_en=['MSP completed within 14 days for 100% of members', '100% complete GAINS profiles',
               'Two 1-2-1s per member in month one', 'First visitor by day 60'],
      faq=[('MSP چند ساعت می‌برد؟', 'How long does the MSP take?',
            'حدود چهار ساعت در دو نشست + آزمون کوتاه؛ سرمایه‌گذاری که نرخ ماندگاری سال اول را دو برابر می‌کند.',
            'About four hours across two sessions plus a short test; an investment that doubles year-one retention.'),
           ('مسیر هفت‌گام دقیقاً شامل چه گام‌هایی است؟', 'What exactly are the seven steps?',
            'تکمیل پروفایل، تعریف ارجاع ایده‌آل، اولین تک‌به‌تک، اولین ارجاع داده‌شده، اولین بازدیدکننده، آموزش مشاهده‌گر، و اولین ارائهٔ ۶۰ ثانیه‌ای روان.',
            'Profile completion, defining the ideal referral, first 1-2-1, first referral given, first visitor brought, observer training, and a fluent first 60-second pitch.'),
           ('اگر عضوی MSP را نگذراند چه می‌شود؟', 'What if a member does not pass the MSP?',
            'نوبت ارائهٔ شاخص به تعویق می‌افتد و مسیر هفت‌گام متوقف می‌ماند؛ هدف تنبیه نیست، آماده‌سازی است.',
            'The featured presentation is postponed and the seven-step path pauses; the goal is preparation, not punishment.'),
           ('آموزش در آکادمی هم‌افزا چیست؟', 'What is training at the HamAfza Academy?',
            'مسیر چهار سطحی از مهمان تا اتصال‌گر ارشد + کارگاه GAINS؛ آموزش جزء عضویت است و هزینهٔ جداگانه ندارد.',
            'A four-level path from guest to senior connector plus the GAINS workshop; training is part of membership with no separate fee.')],
      related=[('academy.html', 'آکادمی هم‌افزا'), ('member.html', 'پورتال عضو'),
               ('personal-branding.html', 'مقالهٔ برند شخصی'), ('professional-followup.html', 'مقالهٔ پیگیری حرفه‌ای')],
      ),
 dict(slug='step-4-weekly-meeting', num='۰۴', n_en='04',
      fa='گام ۴ — جلسهٔ هفتگی ساختارمند', en='Step 4 — The Structured Weekly Meeting',
      img='/assets/img/chapter-meeting.jpg', alt='جلسهٔ هفتگی فصل هم‌افزا',
      desc_fa='دستور جلسهٔ ثابت ۶۰ دقیقه‌ای: شبکه‌سازی آزاد، آموزش، گزارش تیم راهبری، ارائهٔ ۶۰ ثانیه‌ای، ارائهٔ شاخص و ثبت ارجاع با واقعیت‌سنجی علنی.',
      desc_en='A fixed 60-minute agenda: open networking, education, leadership report, 60-second pitches, the featured presentation and referral logging with public accountability.',
      tldr_fa=['عدالتِ فرصت، موتور جلسه است: هر عضو هر هفته همان ۶۰ ثانیه را دارد.',
               'بخش ثبت ارجاع علنی است — قول‌ها جلوی جمع گرفته می‌شوند و می‌میرند.',
               'حضور، هزینهٔ عضویت در این مدل است؛ غیبت یعنی خراب‌کردن سهم خودت.'],
      tldr_en=['Opportunity fairness drives the meeting: every member gets the same 60 seconds, every week.',
               'Referral logging is public — promises are claimed in front of the room or they die.',
               'Attendance is the membership fee in this model; absence spends your own share.'],
      why_fa='جلسهٔ بی‌دستور، «قهوه‌خوری» است و قهوه‌خوری ارجاع نمی‌سازد. دستور ثابت، سه چیز تضمین می‌کند: همه دیده می‌شوند (۶۰ ثانیه)، یک نفر هر هفته عمیق دیده می‌شود (ارائهٔ شاخص ۱۰ دقیقه‌ای) و ارجاع‌ها رسماً متولد می‌شوند (بخش ثبت با اعلام جلوی جمع). همین ساختار است که جلسه را از رویداد اجتماعی به خط تولید اعتماد تبدیل می‌کند.',
      why_en='An agenda-less meeting is coffee time, and coffee time builds no referrals. The fixed agenda guarantees three things: everyone is seen (60 seconds), one person is seen deeply each week (the 10-minute featured slot), and referrals are officially born (the logging section with public announcements). This structure is what turns a social event into a trust production line.',
      bni_fa='الگوی BNI: دستور جلسهٔ استاندارد جهانی با زمان‌بندی دقیقه‌ای + قانون حضور (غیبت با «جایگزین» جبران می‌شود) + واقعیت‌سنجی علنی ارجاع‌های هفتهٔ قبل.',
      bni_en='The BNI pattern: the global standard agenda with minute-level timing + the attendance rule (absences covered by a substitute) + public follow-through on last week\'s referrals.',
      impl=[('دستور جلسهٔ ۶ بخشی با زمان‌سنج نمایشی — دقت به رئیس فصل، نه به بحث.', 'A six-part agenda with a visible timer — precision belongs to the president, not to debates.'),
            ('ارائهٔ ۶۰ ثانیه‌ای با قالب ثابت: کی هستم، چه ارجاعی می‌خواهم، این هفته چه شنیدم.', 'The 60-second pitch with a fixed template: who I am, what referral I want, what I heard this week.'),
            ('ارائهٔ شاخص ۱۰ دقیقه‌ای هر هفته برای یک عضو — عمق‌سازی پروفایل در ذهن جمع.', 'A 10-minute featured presentation for one member weekly — deepening their profile in the room\'s mind.'),
            ('بخش ثبت ارجاع: هر ارجاع با فرم ۳۰ ثانیه‌ای ثبت و گیرنده در جمع تشکر می‌کند.', 'Referral logging: every referral recorded with the 30-second form and the receiver thanks in the room.'),
            ('چراغ‌های فرصت: «این هفته آمادهٔ خریدم» اعلام علنی می‌شود.', 'Opportunity lights: "ready to buy this week" is announced publicly.')],
      check_fa=['دستور جلسهٔ مکتوب و زمان‌بندی‌شده برای همهٔ جلسه‌ها', '۶۰ ثانیه برای ۱۰۰٪ اعضای حاضر',
                'هر هفته یک ارائهٔ شاخص ۱۰ دقیقه‌ای', 'همهٔ ارجاع‌ها در همان جلسه ثبت می‌شوند',
                'حضور هفتگی بالای ۸۵٪ با سیستم جایگزین'],
      check_en=['A written, timed agenda for every meeting', '60 seconds for 100% of present members',
                'One 10-minute featured presentation weekly', 'All referrals logged in the same meeting',
                'Weekly attendance above 85% with the substitute system'],
      mistakes_fa=['اجازه دادن به بحث‌های فرعی که ۶۰ دقیقه را می‌بلعند.',
                   'چشم‌پوشی از اعضای ساکت — فرصت ۶۰ ثانیه‌ای حق هر عضو است.',
                   'ثبت ارجاع بعد از جلسه در تلگرام — ردیابی و پاسخ‌گویی می‌میرد.'],
      mistakes_en=['Letting side debates swallow the 60 minutes.',
                   'Ignoring quiet members — the 60-second slot is every member\'s right.',
                   'Logging referrals after the meeting in a chat app — tracking and accountability die.'],
      kpis_fa=['حضور هفتگی +۸۵٪', 'انجام کامل ۶ بخش دستور جلسه در ۶۰ دقیقه',
               'میانگین ۲+ ارجاع ثبت‌شده در هر جلسه', '۱۰۰٪ اعضا ارائهٔ ۶۰ ثانیه‌ای هر هفته'],
      kpis_en=['Weekly attendance above 85%', 'All six agenda parts done within 60 minutes',
               'Average 2+ logged referrals per meeting', '100% of members pitch every week'],
      faq=[('چرا دقیقاً ۶۰ دقیقه؟', 'Why exactly 60 minutes?',
            'چون مدیران وقت‌شان با ساعت‌شان حساب می‌شود؛ جلسه‌ای که همیشه سر وقت تمام شود، حضوری می‌سازد که هیچ‌وقت «فرصتِ از دست رفته» حساب نمی‌شود.',
            'Because executives budget by the hour; a meeting that always ends on time builds attendance that never feels like a lost opportunity.'),
           ('ارائهٔ شاخص چیست؟', 'What is the featured presentation?',
            'هر هفته یک عضو ۱۰ دقیقه کامل دربارهٔ کسب‌وکارش آموزش می‌دهد تا جمع دقیقاً بداند چه ارجاعی برایش طلایی است.',
            'One member teaches the room about their business for ten full minutes so everyone knows exactly which referral is golden for them.'),
           ('غیبت چطور جبران می‌شود؟', 'How is an absence covered?',
            'با فرستادن جایگزین (همکار یا هم‌صنعت موافق) — حضورِ فصل هرگز به‌خاطر یک نفر افت نمی‌کند.',
            'By sending a substitute (a colleague or an agreeing same-industry peer) — the chapter\'s presence never drops because of one person.'),
           ('واقعیت‌سنجی علنی یعنی چه؟', 'What does public follow-through mean?',
            'رئیس فصل از سرنوشت ارجاع‌های هفتهٔ قبل جلوی جمع می‌پرسد: تماس گرفته شد؟ جلسه شد؟ قرارداد شد؟ — پیگیری حرفه‌ای اینجا اجباری می‌شود.',
            'The president asks the room about last week\'s referrals: called? met? contracted? Professional follow-up becomes mandatory right here.')],
      related=[('events.html', 'تقویم جلسه‌ها'), ('president.html', 'داشبورد رئیس فصل'),
               ('b2b-networking.html', 'مقالهٔ شبکه‌سازی B2B'), ('professional-followup.html', 'مقالهٔ پیگیری حرفه‌ای')],
      ),
]

STEPS += [
 dict(slug='step-5-referral-machine', num='۰۵', n_en='05',
      fa='گام ۵ — ماشین ثبت و ردیابی ارجاع', en='Step 5 — The Referral Machine (Slips + TYFCB)',
      img='/assets/img/vid-referral.jpg', alt='موتور ثبت ارجاع هم‌افزا',
      desc_fa='فرم ارجاع واجد شرایط ۳۰ ثانیه‌ای و ردیابی چهار وضعیتی: ثبت، تماس، جلسه، قرارداد — با TYFCB و تراز ارجاع فصل.',
      desc_en='The 30-second qualified-referral form and four-state tracking: logged, called, met, contracted — with TYFCB and the chapter\'s referral balance.',
      tldr_fa=['ارجاعی که ثبت نشود، وجود ندارد؛ حافظهٔ جمع ابزار مدیریت نیست.',
               'هر ارجاع چهار وضعیت دارد: ثبت، تماس، جلسه، قرارداد — هیچ ارجاعی گم نمی‌شود.',
               'قراردادِ بسته‌شده با TYFCB اعلام می‌شود: تشکر مالی‌شده، سوخت ارجاع بعدی است.'],
      tldr_en=['A referral that is not logged does not exist; group memory is not a management tool.',
               'Every referral has four states: logged, called, met, contracted — none gets lost.',
               'Closed deals are announced with TYFCB: a financially acknowledged thank-you fuels the next referral.'],
      why_fa='بدون ثبت، شبکه‌سازی به «قصهٔ جلسه» تبدیل می‌شود: کسی گفت فلانی را معرفی کنم، اما اسم و نیاز و فوریتش گم شد. فرم ۳۰ ثانیه‌ای، ارجاع را از گفتار به دارایی تبدیل می‌کند؛ ردیابی چهار وضعیتی هم گلوگاه را نشان می‌دهد — اگر ارجاع‌ها در «تماس» می‌خوابند، مشکل فرم نیست، تعهد پیگیری است. تراز ارجاع فصل هم عدالت را نگه می‌دارد: همه بدهکار و طلبکارِ اعتماد دیده می‌شوند.',
      why_en='Without logging, networking turns into meeting folklore: someone meant to introduce somebody, but the name, need and urgency vanished. The 30-second form converts speech into an asset; four-state tracking exposes the bottleneck — if referrals sleep in "called", the problem is not the form but follow-through discipline. The chapter\'s referral balance keeps fairness visible: everyone\'s trust debts and credits are on display.',
      bni_fa='الگوی BNI: Referral Slip استاندارد + گزارش PALMS + TYFCB (Thank You For Closed Business) با ارزش مالی ثبت‌شده و اعلام علنی.',
      bni_en='The BNI pattern: the standard Referral Slip + the PALMS report + TYFCB (Thank You For Closed Business) with recorded monetary value and public announcement.',
      impl=[('فرم ارجاع واجد شرایط: چه کسی، چه نیاز، چه فوریت، چه زمانی تماس بگیرد.', 'The qualified referral form: who, what need, what urgency, when to call.'),
            ('ثبت در همان جلسه توسط معرف — نه بعداً، نه از حافظه.', 'Logged in the same meeting by the referrer — not later, not from memory.'),
            ('گیرنده در جلسهٔ بعد وضعیت را اعلام می‌کند: تماس/جلسه/قرارداد.', 'The receiver reports status next meeting: called / met / contracted.'),
            ('هر قرارداد با TYFCB و ارزش مالی در تراز فصل ثبت می‌شود.', 'Every contract logged with TYFCB and its monetary value on the chapter balance.'),
            ('مرور ماهانهٔ تراز در گزارش رئیس فصل — تشخیص عضو «پر ارجاع» و «بی ارجاع».', 'Monthly balance review in the president\'s report — spot the high-giver and the zero-giver.')],
      check_fa=['فرم ارجاع ۳۰ ثانیه‌ای در پورتال فعال است', '۴ وضعیت ردیابی برای ۱۰۰٪ ارجاع‌ها',
                'TYFCB با ارزش مالی ثبت می‌شود', 'تراز ارجاع فصل ماهانه مرور می‌شود',
                'زمان میانهٔ «ثبت تا تماس» زیر ۷۲ ساعت است'],
      check_en=['The 30-second referral form live in the portal', '4-state tracking for 100% of referrals',
                'TYFCB recorded with monetary value', 'Chapter balance reviewed monthly',
                'Median log-to-call time under 72 hours'],
      mistakes_fa=['ارجاع شفاهی در تلگرام به‌جای فرم — بدون مالک و تاریخ.',
                   'TYFCB را «ادب» می‌دانند نه «سوخت» — چرخهٔ ارجاع می‌خشکد.',
                   'اجازه دادن به ارجاع‌های بی‌فوریت — اعتبار فصل نزد مشتری می‌سوزد.'],
      mistakes_en=['Verbal referrals in a chat app instead of the form — no owner, no date.',
                   'Treating TYFCB as politeness instead of fuel — the referral cycle dries up.',
                   'Allowing unqualified, zero-urgency referrals — the chapter\'s credibility burns with the customer.'],
      kpis_fa=['۱۰۰٪ ارجاع‌ها با فرم ثبت‌شده', 'میانهٔ ثبت تا تماس زیر ۷۲ ساعت',
               'نرخ تبدیل ارجاع به قرارداد +۴۰٪', 'TYFCB ماهانه اعلام‌شده در جلسه'],
      kpis_en=['100% of referrals logged via form', 'Median log-to-call under 72 hours',
               'Referral-to-contract conversion above 40%', 'Monthly TYFCB announced in the meeting'],
      faq=[('TYFCB دقیقاً چیست؟', 'What exactly is TYFCB?',
            'Thank You For Closed Business: وقتی ارجاع به قرارداد رسید، گیرنده در جلسه اعلام می‌کند و ارزش مالی معامله به تراز معرف اضافه می‌شود.',
            'Thank You For Closed Business: when a referral becomes a contract, the receiver announces it in the meeting and the deal value is credited to the referrer\'s balance.'),
           ('ارجاع «واجد شرایط» با ارجاع معمولی چه فرقی دارد؟', 'How is a "qualified" referral different?',
            'در ارجاع واجد شرایط، خریدار منتظر تماس شماست: نیاز، زمان‌بندی و بودجه مشخص شده و اجازهٔ تماس گرفته شده است.',
            'In a qualified referral the buyer expects your call: need, timing and budget are specified and permission to call is granted.'),
           ('اگر ارجاع به قرارداد نرسد چه؟', 'What if a referral never becomes a deal?',
            'وضعیت‌ها شفاف می‌ماند؛ ارجاعی که در «جلسه» توقف کرده، نشانهٔ نیاز به تک‌به‌تک مکمل است، نه شکست سیستم.',
            'States stay transparent; a referral stuck at "met" signals the need for a complementary 1-2-1, not a system failure.'),
           ('چرا ارزش مالی اعلام می‌شود؟', 'Why announce the monetary value?',
            'چون عدد، زبان مشترک مدیران است: تراز ارجاع با TYFCB مالی، جدیت سیستم را نشان می‌دهد و انگیزهٔ معرف را واقعی می‌کند.',
            'Because numbers are managers\' shared language: a balance with monetary TYFCB proves the system\'s seriousness and makes the referrer\'s motive real.')],
      related=[('referral.html', 'موتور ارجاع هم‌افزا'), ('referral-marketing.html', 'مقالهٔ بازاریابی ارجاعی'),
               ('referral-economics.html', 'مقالهٔ اقتصاد ارجاع'), ('president.html', 'تراز ارجاع در داشبورد')],
      ),
 dict(slug='step-6-gains-one-to-one', num='۰۶', n_en='06',
      fa='گام ۶ — تک‌به‌تک GAINS و کاربرگ‌ها', en='Step 6 — GAINS 1-2-1 System & Worksheets',
      img='/assets/img/gains-cafe.jpg', alt='گفتگوی تک‌به‌تک دو عضو',
      desc_fa='تک‌به‌تک هفتگی با تبادل GAINS (اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها) و چهار کاربرگ آماده — از آشنایی تا بازار مستند.',
      desc_en='The weekly 1-2-1 with GAINS exchange (Goals, Accomplishments, Interests, Networks, Skills) and four ready worksheets — from acquaintance to documented market.',
      tldr_fa=['تک‌به‌تک، جایی است که «آشنا» به «بازار مستند» تبدیل می‌شود.',
               'قالب ۲۰-۲۰-۲۰: بیو، تبادل GAINS، نقشهٔ بده-بگیر — نه قهوهٔ بی‌دستور.',
               'دو عضوی که همدیگر را مستند بشناسند، دقیقاً می‌دانند چه کسی را برای هم معرفی کنند.'],
      tldr_en=['The 1-2-1 is where an "acquaintance" becomes a "documented market".',
               'The 20-20-20 format: bio, GAINS exchange, give-get map — not agenda-less coffee.',
               'Two members who know each other documented know exactly whom to refer to whom.'],
      why_fa='در جلسهٔ هفتگی، هر عضو ۶۰ ثانیه می‌گیرد؛ عمقِ اعتماد در تک‌به‌تک ساخته می‌شود. تبادل GAINS پنج لایهٔ اطلاعات را از هم‌صنعتِ مکمل بیرون می‌کشد — اهداف سال، افتخارات، علایق شخصی، شبکه‌های بیرونی، مهارت‌های کلیدی — و نقشهٔ بده-بگیر تعهدات را مکتوب می‌کند. نتیجه: معرفی‌هایی که دقیقاً با نیاز واقعی هم‌خوان‌اند، نه «فلانی را به هم زنگ بزن».',
      why_en='In the weekly meeting each member gets 60 seconds; deep trust is built in the 1-2-1. The GAINS exchange pulls five layers of information from a complementary peer — yearly goals, accomplishments, personal interests, outside networks, key skills — and the give-get map turns intentions into written commitments. The result: introductions that precisely match real needs, not "just call that guy".',
      bni_fa='الگوی BNI: GAINS Exchange + Dance Card (دفتر قرارهای تک‌به‌تک) + چهار کاربرگ استاندارد: بیو ۳۰ کلمه‌ای، تبادل GAINS، حلقهٔ تماس، ده مشتری برتر.',
      bni_en='The BNI pattern: the GAINS Exchange + the Dance Card + four standard worksheets: the 30-second bio, the GAINS exchange sheet, the contact sphere, and the top-ten customers list.',
      impl=[('هر عضو هر هفته یک تک‌به‌تک با عضو مکمل — نه هم‌صنعت.', 'Every member holds one weekly 1-2-1 with a complementary member — never same-industry.'),
            ('قالب ۲۰-۲۰-۲۰: ۲۰ دقیقه بیو و خدمات، ۲۰ دقیقه GAINS، ۲۰ دقیقه نقشهٔ بده-بگیر.', 'The 20-20-20 format: 20 minutes bio & services, 20 minutes GAINS, 20 minutes give-get map.'),
            ('کاربرگ‌ها قبل از جلسه پر می‌شوند؛ جلسه برای تبادل است، نه پرس‌وجو.', 'Worksheets are filled before the meeting; the meeting is for exchange, not interrogation.'),
            ('خروجی هر تک‌به‌تک: دو معرفی مشخص با تاریخ در پورتال.', 'Every 1-2-1 output: two specific introductions with dates in the portal.'),
            ('حلقهٔ تماس مکمل هر عضو سالانه بازبینی و به‌روز می‌شود.', 'Each member\'s complementary contact sphere is reviewed and updated yearly.')],
      check_fa=['۱ تک‌به‌تک در هفته برای هر عضو', 'قالب ۲۰-۲۰-۲۰ برای ۱۰۰٪ جلسات',
                'پروفایل GAINS کامل و به‌روز', 'کاربرگ ده مشتری برتر برای هر عضو',
                'دو معرفی مشخص پس از هر تک‌به‌تک'],
      check_en=['One 1-2-1 per member per week', 'The 20-20-20 format for 100% of sessions',
                'Complete, current GAINS profiles', 'A top-ten customers worksheet per member',
                'Two specific introductions after every 1-2-1'],
      mistakes_fa=['تک‌به‌تکِ «قهوه‌خوری» بدون کاربرگ — ساعت می‌رود، دارایی نمی‌ماند.',
                   'تک‌به‌تک فقط با دوستان قدیمی — حلقهٔ جدیدی ساخته نمی‌شود.',
                   'GAINS را فقط «فرم» می‌بینند — جوهر آن شنیدن اهداف است.'],
      mistakes_en=['Coffee-style 1-2-1s without worksheets — time passes, no asset remains.',
                   '1-2-1s only with old friends — no new circle gets built.',
                   'Treating GAINS as just a form — its essence is listening to goals.'],
      kpis_fa=['۱ تک‌به‌تک/هفته برای هر عضو', 'پروفایل GAINS کامل ۱۰۰٪',
               'دو معرفی مشخص بعد از هر جلسه', 'حلقهٔ تماس مکمل سالانه به‌روز'],
      kpis_en=['One 1-2-1 per member weekly', '100% complete GAINS profiles',
               'Two specific introductions after each session', 'Complementary contact sphere updated yearly'],
      faq=[('GAINS دقیقاً مخفف چیست؟', 'What exactly does GAINS stand for?',
            'Goals (اهداف)، Accomplishments (دستاوردها)، Interests (علایق)، Networks (شبکه‌ها)، Skills (مهارت‌ها) — پنج لایه‌ای که عضو را برای شما «قابل معرفی» می‌کند.',
            'Goals, Accomplishments, Interests, Networks, Skills — five layers that make a member referable by you.'),
           ('کاربرگ «ده مشتری برتر» چه کار می‌کند؟', 'What does the top-ten customers worksheet do?',
            'بهترین مشتریان فعلی هر عضو را فهرست می‌کند تا دو عضو مکمل، شبکه‌های مشترک را پیدا کنند — طلایی‌ترین منبع ارجاع.',
            'It lists each member\'s best current customers so two complementary members find shared networks — the richest referral source.'),
           ('تک‌به‌تک حضوری است یا آنلاین؟', 'Is the 1-2-1 in person or online?',
            'هر دو؛ مهم ثابت‌هاست: ۶۰ دقیقه، سه بخش، خروجی مکتوب در پورتال.',
            'Both; what matters is the constants: 60 minutes, three parts, a written output in the portal.'),
           ('چرا نباید با هم‌صنعت تک‌به‌تک رفت؟', 'Why never a 1-2-1 with the same industry?',
            'چون ارجاع بین صنعت‌های مکمل جاری می‌شود؛ ساعت با هم‌صنعت معلومات تکراری می‌سازد نه فرصت.',
            'Because referrals flow between complementary industries; an hour with the same industry yields duplicate knowledge, not opportunity.')],
      related=[('one-to-one-meeting.html', 'مقالهٔ گفتگوی تک‌به‌تک'), ('gains-profiling.html', 'مقالهٔ پروفایل GAINS'),
               ('member.html', 'پروفایل GAINS در پورتال'), ('guide.html', 'راهنمای شبکه‌سازی')],
      ),
 dict(slug='step-7-traffic-lights-power-of-one', num='۰۷', n_en='07',
      fa='گام ۷ — پاسخ‌گویی: چراغ فعالیت و قانون یک', en='Step 7 — Accountability: Traffic Lights & Power of One',
      img='/assets/img/net-chapter.jpg', alt='داشبورد چراغ فعالیت اعضا',
      desc_fa='سبز، زرد، قرمز: فعالیت هر عضو در داشبورد فصل ترجمهٔ رنگی می‌شود — قانون یک (یک ارجاع، یک تک‌به‌تک در هفته، یک بازدیدکننده در ماه) معیار رفتار است.',
      desc_en='Green, yellow, red: each member\'s activity is color-coded on the chapter dashboard — the Power of One (one referral, one 1-2-1 weekly, one visitor monthly) is the behavioral bar.',
      tldr_fa=['معیار، رفتار است نه نتیجه؛ چون رفتار در اختیار خود عضو است.',
               'قانون یک: ۱ ارجاع + ۱ تک‌به‌تک در هفته، ۱ بازدیدکننده در ماه — کوچک اما مرکب.',
               'چراغ قرمز تنبیه نیست؛ شروع گفت‌وگوی کیفیت است.'],
      tldr_en=['The bar is behavior, not outcome — because behavior is in the member\'s own hands.',
               'The Power of One: 1 referral + 1 1-2-1 weekly, 1 visitor monthly — small but compounding.',
               'A red light is not punishment; it starts a quality conversation.'],
      why_fa='سیستم‌ها بدون پاسخ‌گویی به «فرهنگ مودبانه» فرومی‌پاشند: کسی ارجاع نمی‌دهد، کسی پیگیری نمی‌کند و هیچ‌کس نمی‌پرسد. چراغ فعالیت، رفتار را بی‌طرف و مرئی می‌کند — رنگ از عدد ساخته می‌شود، نه از حرف. قانون یک هم جادویش در مرکب‌بودن است: رفتارهای هفتگی کوچک، در سال، فصل را به ماشین ۳۰۰ تبادل اعتماد تبدیل می‌کنند.',
      why_en='Systems without accountability collapse into "polite culture": nobody gives referrals, nobody follows up, nobody asks. Traffic lights make behavior neutral and visible — the color is computed from numbers, not opinions. The Power of One compounds: small weekly behaviors turn a chapter into a 300-trust-exchange machine within a year.',
      bni_fa='الگوی BNI: Member Traffic Lights (سبز/زرد/قرمز) + گزارش PALMS (Presentations, Advancements, Learning, Referrals, Sightings) + سخنرانی ماهانهٔ Power of One.',
      bni_en='The BNI pattern: Member Traffic Lights (green/yellow/red) + the PALMS report (Presentations, Advancements, Learning, Referrals, Sightings) + a monthly Power of One talk.',
      impl=[('داشبورد فصل: رنگ هر عضو از داده‌های واقعی پورتال محاسبه می‌شود.', 'The chapter dashboard: each member\'s color is computed from real portal data.'),
            ('قانون یک اعلام و ماهانه یادآوری می‌شود — معیار رفتار، نه وعده.', 'The Power of One is announced and revisited monthly — a behavioral bar, not a promise.'),
            ('عضو زرد: گفت‌وگوی پشتیبان با تیم راهبری؛ عضو قرمز: جلسهٔ کمیتهٔ عضویت.', 'Yellow member: supportive talk with leadership; red member: a membership-committee meeting.'),
            ('گزارش ماهانهٔ فصل با TYFCB، تعداد ارجاع و حضور — قابل ذخیره به PDF.', 'The monthly chapter report with TYFCB, referral counts and attendance — saveable as PDF.'),
            ('جشن کوچک ماهانه برای اعضای سبز ثابت — رفتار درست تقویت می‌شود.', 'A small monthly celebration for consistently green members — reinforce the right behavior.')],
      check_fa=['داشبورد چراغ فعالیت برای ۱۰۰٪ اعضا', 'رنگ‌ها از دادهٔ پورتال محاسبه می‌شوند (بدون سلیقه)',
                'گزارش ماهانهٔ فصل در جلسه ارائه می‌شود', 'گفت‌وگوی کیفیت برای همهٔ اعضای زرد/قرمز انجام شده است',
                'میزان سبز بودن فصل بالای ۸۰٪'],
      check_en=['Traffic-light dashboard for 100% of members', 'Colors computed from portal data (no opinions)',
                'Monthly chapter report presented in the meeting', 'Quality conversations held for every yellow/red member',
                'Chapter green ratio above 80%'],
      mistakes_fa=['رنگ‌دادن سلیقه‌ای از روی روابط — بی‌طرفی سیستم می‌میرد.',
                   'قرمز را نادیده گرفتن به امید «خودش درست می‌شود».',
                   'قانون یک را به «هدف فروش» تبدیل کردن — معیار رفتار است نه نتیجه.'],
      mistakes_en=['Coloring by relationships instead of data — the system\'s neutrality dies.',
                   'Ignoring red lights hoping things fix themselves.',
                   'Turning the Power of One into a sales quota — it measures behavior, not results.'],
      kpis_fa=['سبز بودن فصل +۸۰٪', '۱۰۰٪ رنگ‌ها محاسبه‌شده از داده',
               'گزارش ماهانهٔ کامل با TYFCB', 'بازگشت اعضای زرد به سبز زیر ۳۰ روز'],
      kpis_en=['Chapter green ratio above 80%', '100% of colors computed from data',
               'Complete monthly report with TYFCB', 'Yellow-to-green recovery under 30 days'],
      faq=[('قانون یک دقیقاً چیست؟', 'What exactly is the Power of One?',
            'یک ارجاع در هفته + یک تک‌به‌تک در هفته + یک بازدیدکننده در ماه + آموزش هر هفته — رفتارهای کوچکی که در سال مرکب می‌شوند.',
            'One referral per week + one 1-2-1 per week + one visitor per month + weekly learning — small behaviors that compound yearly.'),
           ('اگر عضوی مدام قرمز باشد چه می‌شود؟', 'What if a member stays red?',
            'جلسهٔ کمیتهٔ عضویت: یا برنامهٔ بازگشت مشخص می‌شود یا صندلی به لیست انتظار می‌رسد — صندلی انحصاری دارایی فصل است.',
            'A membership-committee meeting: either a concrete return plan or the seat goes to the waitlist — an exclusive seat is the chapter\'s asset.'),
           ('چراغ‌ها با چه داده‌ای رنگ می‌شوند؟', 'What data drives the lights?',
            'حضور، ارجاع‌های ثبت‌شده، تک‌به‌تک‌ها، بازدیدکننده‌های آورده‌شده و TYFCB — همه از پورتال، بدون ورود دستی.',
            'Attendance, logged referrals, 1-2-1s, visitors brought and TYFCB — all from the portal, no manual entry.'),
           ('چرا نتیجه (قرارداد) معیار نیست؟', 'Why is the outcome (deals) not the metric?',
            'چون نتیجه به بازار هم وابسته است؛ رفتار فقط در اختیار عضو است. رفتار درست در نهایت نتیجه می‌سازد — با این تفاوت که قابل تکرار است.',
            'Because outcomes depend on the market too; behavior belongs to the member alone. The right behavior eventually builds outcomes — and unlike luck, it repeats.')],
      related=[('president.html', 'داشبورد رئیس فصل'), ('admin.html', 'CRM فصل'),
               ('gallup-social-capital.html', 'مقالهٔ سرمایهٔ اجتماعی'), ('zero-to-hundred.html', 'نقشهٔ صفر تا صد')],
      ),
]

# ---------- EN translations used by zero-to-hundred.html (fills its empty data-en) ----------
Z2H_STEP_EN = {
 'step-1-core-group': dict(
   desc='Every chapter starts with 15–20 aligned founders, not public advertising. In founding meetings, industry seats and complementary contact circles are designed from day one — real estate next to construction services, insurance next to financial advisory — because they are each other\'s most natural referrers. The launch director familiarizes the team with the meeting rhythm and referral rules so the official launch starts at the global standard.',
   bni='BNI model: Core Group + Launch Director — seat design before launch'),
 'step-2-membership-funnel': dict(
   desc='Entry is a five-stage funnel: visitor, application, the 20-minute validation interview, approval and announcement in the meeting. Each industry seat per chapter holds exactly one member; an exclusivity that zeroes internal rivalry and keeps the motive to refer pure. Annual renewal acts as the network\'s second quality verdict.',
   bni='BNI model: membership committee interview + referee checks + annual renewal'),
 'step-3-member-success-program': dict(
   desc='Approval is where learning begins: the Member Success Program teaches referral rules, meeting structure and the weekly pitch craft, and is a prerequisite for the featured-presentation slot. The new-member seven-step path — from completing the profile to bringing the first visitor — is tracked step by step in the portal.',
   bni='BNI model: Member Success Program + the first-60-days award'),
 'step-4-weekly-meeting': dict(
   desc='Open networking, an education moment, the leadership team report, a 60-second pitch from every member, a 10-minute featured presentation, and the referral logging section with public follow-through — the meeting ends exactly on time and opportunity fairness repeats week after week. Attendance is the membership fee in this model.',
   bni='BNI model: the global standard agenda + the attendance-with-substitute rule'),
 'step-5-referral-machine': dict(
   desc='Every referral is recorded with the qualified-referral form and tracked across four states: logged, called, met, contracted. Closed deals are registered with "Thank You For Closed Business" (TYFCB), their monetary value recorded on the chapter\'s referral balance; last week\'s referrals are followed up publicly in the room.',
   bni='BNI model: Referral Slip + Thank You For Closed Business'),
 'step-6-gains-one-to-one': dict(
   desc='The referral-quality engine is the weekly 1-2-1: a GAINS exchange (Goals, Accomplishments, Interests, Networks, Skills) with four ready worksheets — bio, GAINS exchange, contact sphere, top-ten customers. Two members who know each other documented know exactly which person to introduce to whom.',
   bni='BNI model: GAINS Exchange + Dance Card worksheets'),
 'step-7-traffic-lights-power-of-one': dict(
   desc='The chapter dashboard translates each member\'s activity into three colors: green means the Power of One is honored — one referral and one 1-2-1 per week, one visitor per month. Yellow means a dip; red starts the membership-committee conversation. The bar is behavior, not outcome, because behavior is in the member\'s own hands.',
   bni='BNI model: Member Traffic Lights + PALMS Report'),
}

Z2H_FAQ_EN = [
 ('What exactly is HamAfza\'s zero-to-hundred?',
  'The complete map of launching a HamAfza referral chapter from zero: from core-group sessions and seat design, to the membership funnel and validation, onboarding, the structured weekly meeting, the referral machine with TYFCB, GAINS 1-2-1s, and finally the traffic-light accountability system. The model draws on 40 years of global BNI experience and runs software-first on the HamAfza platform.'),
 ('Why is BNI the base model?',
  'BNI is the world\'s largest referral networking organization: 355,000+ members, 11,800 weekly chapters across 78 countries and more than $26.4 billion in annual member business from 17.4 million logged referrals. The cycle has been tested for 40 years across cultures, and a 2023 study showed 55% of its referrals convert to revenue.'),
 ('How is HamAfza different from BNI?',
  'HamAfza is not a copy; it is the software-first version for the Iranian market: every form and report runs in the portal and app (not on paper), the cost model fits Iranian SMEs, and chapters live under the Qazvin entrepreneurship association and chamber of commerce — without a foreign brand franchise fee.'),
 ('How long until real referrals arrive?',
  'The 90-day pilot map: month one is phase zero (15–20 founders and seat design), month two is rehearsal meetings and onboarding, month three is the official launch with 25 members and real referral logging. End-of-period bar: at least 30 logged referrals in the portal and the first contracts closed through referrals.'),
]


def step_body(i):
    """Full body for step i (0-based) — comprehensive, bilingual, with FAQ + internal links."""
    s = STEPS[i]
    prev_i = (i - 1) % len(STEPS); next_i = (i + 1) % len(STEPS)
    prev, nxt = STEPS[prev_i], STEPS[next_i]
    chips_meta = (f'<span class="art-chip art-chip-soft" data-en="Step {s["n_en"]} of 7">گام {s["n_en"]} از ۷</span>'
                  f'<span class="art-chip art-chip-soft" data-en="⏱ 8 min read">⏱ ۸ دقیقه مطالعه</span>')
    tldr_fa = ''.join(f'<li data-en="{x[1]}">{x[0]}</li>' for x in zip(s['tldr_fa'], s['tldr_en']))
    impl_fa = ''.join(f'<li data-en="{x[1]}">{x[0]}</li>' for x in s['impl'])
    check_fa = ''.join(f'<li data-en="{x[1]}">{x[0]}</li>' for x in zip(s['check_fa'], s['check_en']))
    mis_fa = ''.join(f'<li data-en="{x[1]}">{x[0]}</li>' for x in zip(s['mistakes_fa'], s['mistakes_en']))
    kpi_fa = ''.join(f'<li data-en="{x[1]}">{x[0]}</li>' for x in zip(s['kpis_fa'], s['kpis_en']))
    faq_fa = ''.join(
        f'<div class="art-faq-q" data-en="{q[1]}">{q[0]}</div><p data-en="{a[1]}">{a[0]}</p>'
        for q, a in zip(s['faq'][::2], s['faq'][1::2])) if False else ''.join(
        f'<details class="art-faq-i reveal"><summary data-en="{q[1]}">{q[0]}</summary>'
        f'<p data-en="{a[1]}">{a[0]}</p></details>'
        for q, a in zip(s['faq'][0::2], s['faq'][1::2]))
    rel = ''.join(f'<a class="zth-tool" href="{h}" data-en="{t}">{t} ←</a>' for h, t in s['related'])
    return f'''
<header class="art-hero reveal"><div class="art-hero-img" style="background-image:url('{s["img"]}')" role="img" aria-label="{s['alt']}"></div>
<div class="container art-hero-in"><span class="kicker" data-en="ZERO TO HUNDRED · STEP {s['n_en']}">صفر تا صد · گام {s['n_en']}</span>
<h1 data-en-html="{s['en']}">{s['fa']}</h1>
<p class="hero-sub" data-en="{s['desc_en']}">{s['desc_fa']}</p>
<div class="meta">{chips_meta}</div></div></header>

<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal"><h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3><ul>{tldr_fa}</ul></div>

<h2 class="art-h2" data-en="1 · Why this step decides everything">۱ · چرا این گام سرنوشت‌ساز است</h2>
<p data-en="{s['why_en']}">{s['why_fa']}</p>

<div class="art-quote reveal"><div class="q-fa" data-en="{s['bni_en']}">{s['bni_fa']}</div></div>

<h2 class="art-h2" data-en="2 · Running it at HamAfza — tool by tool">۲ · اجرای هم‌افزا — ابزار به ابزار</h2>
<p data-en="Each line below is a concrete action with its owner and its tool inside the HamAfza platform — nothing stays on paper.">هر سطر زیر یک اقدام مشخص با مالک و ابزار خودش روی پلتفرم هم‌افزاست — هیچ چیزی روی کاغذ نمی‌ماند.</p>
<ul class="art-checklist">{impl_fa}</ul>

<h2 class="art-h2" data-en="3 · Execution checklist">۳ · چک‌لیست اجرا</h2>
<p data-en="Tick these five before calling this step done — the dashboard shows them live.">این پنج مورد را قبل از اعلام «تمام شدن گام» تیک بزنید — داشبورد همین‌ها را زنده نشان می‌دهد.</p>
<ul class="art-checklist">{check_fa}</ul>

<h2 class="art-h2" data-en="4 · Common mistakes that kill this step">۴ · اشتباه‌های رایجی که این گام را می‌کُشند</h2>
<p data-en="These are the three failure patterns our pilot chapters saw most — avoid them from day one.">این سه الگوی شکست، پرتکرارترین‌ها در فصل‌های پایلوت ما بودند — از روز اول از آن‌ها دوری کنید.</p>
<ul class="art-checklist art-mistakes">{mis_fa}</ul>

<h2 class="art-h2" data-en="5 · Success metrics">۵ · سنجه‌های موفقیت</h2>
<p data-en="Numbers that prove this step is actually done — reviewed monthly by the chapter president.">اعدادی که ثابت می‌کنند گام واقعاً انجام شده — رئیس فصل هر ماه مرورشان می‌کند.</p>
<ul class="art-checklist">{kpi_fa}</ul>

<figure class="art-fig fig-wm reveal"><img src="{s['img']}" alt="{s['alt']}" loading="lazy"></figure>

<h2 class="art-h2" data-en="6 · Frequently asked questions">۶ · پرسش‌های متداول</h2>
<div class="art-faq reveal">{faq_fa}</div>

<div class="art-cta reveal"><h3 data-en="Related guides and articles">راهنماها و مقاله‌های مرتبط</h3><div>{rel}</div>
<div class="art-cta-btns"><a class="btn btn-primary" href="join.html" data-en="Start: Membership Request">شروع کنید: درخواست عضویت</a>
<a class="btn btn-ghost" href="zero-to-hundred.html" data-en="← Back to the full map">← بازگشت به نقشهٔ کامل</a></div></div>

<nav class="art-prevnext reveal"><a class="pn pn-prev" href="{prev['slug']}.html" data-en="← {prev['en']}">← {prev['fa']}</a><a class="pn pn-next" href="{nxt['slug']}.html" data-en="{nxt['en']} →">{nxt['fa']} →</a></nav>
</div></section>'''


def step_pages():
    """(file, title_fa, desc_fa, body, ogtype, jsonld) for all 7 step pages."""
    out = []
    from site_lib import SITE, ORG_JSONLD
    for i, s in enumerate(STEPS):
        faq_items = []
        for q_fa, q_en, a_fa, a_en in s['faq']:
            faq_items.append({'@type': 'Question',
                              'name': f'{q_fa} / {q_en}',
                              'acceptedAnswer': {'@type': 'Answer', 'text': f'{a_fa}\n\n{a_en}'}})
        jl = ('<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"HowTo",'
              f'"name":"{s["fa"]} — {s["en"]}",'
              f'"description":"{s["desc_fa"]}",'
              f'"image":"{SITE}{s["img"]}",'
              '"stepList":[' + ','.join(
                  json.dumps({'@type': 'HowToStep', 'position': k + 1, 'name': it[0][:60],
                              'text': it[0]}, ensure_ascii=False) for k, it in enumerate(s['impl'])) + ']}'
              '\n</script>\n'
              '<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['
              + ','.join(json.dumps(q, ensure_ascii=False) for q in faq_items) + ']}\n</script>\n'
              '<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
              f'{{"@type":"ListItem","position":1,"name":"هم‌افزا","item":"{SITE}/"}},'
              f'{{"@type":"ListItem","position":2,"name":"صفر تا صد","item":"{SITE}/zero-to-hundred.html"}},'
              f'{{"@type":"ListItem","position":3,"name":"{s["fa"]}","item":"{SITE}/{s["slug"]}.html"}}'
              ']}\n</script>')
        out.append((f'{s["slug"]}.html',
                    f'{s["fa"]} | راهنمای جامع ساخت فصل — BusinessLink.ir',
                    f'{s["desc_fa"]} چک‌لیست اجرا، اشتباه‌های رایج، سنجه‌های موفقیت و پرسش‌های متداول — دوزبانه.',
                    step_body(i), 'article', ORG_JSONLD + '\n' + jl))
    return out
