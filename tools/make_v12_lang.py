#!/usr/bin/env python3
"""Language pair from v12: v12e/ (English, with a switch to Hebrew) and v12h/ (Hebrew, right to left).

Hebrew follows the skill: David Libre for the serif, one size larger; IBM Plex Sans Hebrew where the
English uses Plex Mono; no letter-spacing on Hebrew. The game, the share messages, and the video are
translated too; the video's text is set right to left.

Reads vNN/index.html (built by make_v12.py or make_v13.py). Usage: make_v12_lang.py [12|13]
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = sys.argv[1] if len(sys.argv) > 1 else '12'
SRC = open(os.path.join(ROOT, 'v' + VER, 'index.html')).read()
LOGO_ROW = '<div style="display: flex; align-items: center; gap: 11px">'
SWITCH = ('<a href="../{href}/" lang="{lang}" hreflang="{lang}" style="margin-inline-start: auto; font-family: \'IBM Plex Sans Hebrew\', \'IBM Plex Mono\', ui-monospace, monospace; '
          'font-size: 15px; color: #262422; text-decoration: underline; text-underline-offset: 3px">{label}</a>')
ALT = ('<link rel="alternate" hreflang="en" href="https://job.yardenamir.com/v' + VER + 'e/">\n'
       '<link rel="alternate" hreflang="he" href="https://job.yardenamir.com/v' + VER + 'h/">\n')


class Page:
    def __init__(self, h): self.h = h
    def rep(self, old, new, count=1):
        n = self.h.count(old)
        assert n == count, (old[:100], n)
        self.h = self.h.replace(old, new)


def add_switch(p, href, lang, label):
    i = p.h.index(LOGO_ROW, p.h.index('<div id="app"'))
    j = p.h.index('</div>', i)
    p.h = p.h[:j] + SWITCH.format(href=href, lang=lang, label=label) + p.h[j:]


# ---------------- English ----------------
e = Page(SRC)
e.rep('job.yardenamir.com/v'+VER+'/', 'job.yardenamir.com/v'+VER+'e/')
e.rep('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex">\n' + ALT.rstrip('\n'))
add_switch(e, 'v'+VER+'h', 'he', 'עברית')

# ---------------- Hebrew ----------------
p = Page(SRC)
p.rep('job.yardenamir.com/v'+VER+'/', 'job.yardenamir.com/v'+VER+'h/')
p.rep('<html lang="en">', '<html lang="he">')
p.rep('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex">\n' + ALT + '<meta property="og:locale" content="he_IL">')
p.rep('<title>Yarden Amir — Designer · Making &amp; Fabrication Instructor · Craft Researcher</title>',
      '<title>ירדן עמיר — מעצב רב תחומי · מדריך מייקינג ופבריקציה · חוקר תהליכי מלאכה</title>')
p.rep('content="Yarden Amir is on a job hunt. Arm the laser and cut a piece out of his flyer."', 'content="ירדן עמיר מחפש עבודה. הפעילו את הלייזר וחתכו חלק מהפלייר שלו."')
p.rep('<meta property="og:title" content="Yarden Amir is on a job hunt">', '<meta property="og:title" content="ירדן עמיר מחפש עבודה">')
p.rep('<meta property="og:description" content="Cut something with a laser on his resume.">', '<meta property="og:description" content="חתכו משהו בלייזר מקורות החיים שלו.">')
p.rep('IBM+Plex+Mono:wght@400;500;700&amp;display=swap', 'IBM+Plex+Mono:wght@400;500;700&amp;family=David+Libre:wght@400;500;700&amp;family=IBM+Plex+Sans+Hebrew:wght@400;500;700&amp;display=swap')

# fonts: David Libre first for the serif, Plex Sans Hebrew where the English is Plex Mono
p.h = re.sub(r"'EB Garamond',(\s*)Garamond", r"'David Libre',\1'EB Garamond',\1Garamond", p.h)
p.h = re.sub(r"'IBM Plex Mono',(\s*)ui-monospace", r"'IBM Plex Sans Hebrew',\1'IBM Plex Mono',\1ui-monospace", p.h)

# --- the flyer ---
T = [
    ('>Yarden Amir is looking for the next thing.</h1>', '>ירדן עמיר מחפש את הדבר הבא.</h1>'),
    (('>Designer · Making &amp; Fabrication Instructor · Craft Researcher</div>', '>מעצב רב תחומי · מדריך מייקינג ופבריקציה · חוקר תהליכי מלאכה</div>') if VER == '12' else
     ('><span class="nw">Designer</span>&nbsp;· <span class="nw">Making &amp; Fabrication Instructor</span>&nbsp;· <span class="nw">Craft Researcher</span></div>',
      '><span class="nw">מעצב רב תחומי</span>&nbsp;· <span class="nw">מדריך מייקינג ופבריקציה</span>&nbsp;· <span class="nw">חוקר תהליכי מלאכה</span></div>')),
    ('>I design and make handmade objects in a digital way, working in a hybrid space of traditional, industrial, and modern technologies. I observe and research workshop culture, and instruct others in both old and new practices.</p>',
     '>אני מעצב ומייצר חפצים בעבודת יד באופן דיגיטלי, במרחב היברידי של טכנולוגיות מסורתיות, תעשייתיות ומודרניות. אני מתבונן בתרבות הסדנה וחוקר אותה, ומלמד אחרים פרקטיקות ישנות וחדשות כאחד.</p>'),
    ('01&nbsp;&nbsp;What I bring', '01&nbsp;&nbsp;מה אני מביא'),
    ('>3D printing</span>', '>הדפסת תלת־ממד</span>'),
    ('>Laser cutting</span>', '>חיתוך לייזר</span>'),
    ('>CNC milling</span>', '>כרסום CNC</span>'),
    ('>AI fluency</span>', '>אוריינות AI</span>'),
    ('>Parametric thinking</span>', '>חשיבה פרמטרית</span>'),
    ('>Craft research</span>', '>מחקר תהליכים</span>'),
    ('>Workshop culture</span>', '>תרבות סדנה</span>'),
    ('>Craft instruction</span>', '>הוראת מלאכה</span>'),
    ('>Workshop design</span>', '>תכנון סדנאות</span>'),
    ('02&nbsp;&nbsp;Background', '02&nbsp;&nbsp;רקע'),
    ('>Workshop Supervisor</span>, Bezalel Academy, Jerusalem: running digital fabrication for design, architecture, and art students <span',
     '>אחראי סדנה</span>, בצלאל, ירושלים: מוביל את הייצור הדיגיטלי של הסטודנטים לעיצוב, אדריכלות ואמנות <span'),
    ('>Own practice</span>: designing and fabricating under my own name <span', '>סטודיו עצמאי</span>: עיצוב וייצור תחת שמי <span'),
    ('· 2017–now</span>', '· 2017 עד היום</span>'),
    ('>MDes Industrial Design</span>, Bezalel Academy <span', '>תואר שני בעיצוב תעשייתי</span>, בצלאל <span'),
    ('>Before design</span>: fine woodworker, art printer and framer, high-school history teacher</li>', '>לפני העיצוב</span>: נגר רהיטים, מדפיס אמנות וממסגר, מורה להיסטוריה בתיכון</li>'),
    ('>MA in Jewish History</span>, Tel Aviv University&nbsp;<span', '>תואר שני בהיסטוריה של עם ישראל</span>, אוניברסיטת תל אביב&nbsp;<span'),
    ('03&nbsp;&nbsp;Selected work', '03&nbsp;&nbsp;עבודות נבחרות'),
    ('alt="Ceramic test tile etched with a radial pattern of tones"', 'alt="אריח ניסוי קרמי שנחרט בלייזר בדוגמה רדיאלית של גוונים"'),
    ('>Lasers × ceramics: research to objects</span>', '>לייזר × קרמיקה: ממחקר לחפצים</span>'),
    ('2023–24 ↗', '2023–24 ↖'),
    ('alt="Terracotta dish covered in a laser-etched black pixel pattern"', 'alt="צלחת טרקוטה מכוסה בדוגמת פיקסלים שחורה חרוטה בלייזר"'),
    ('>Parametric objects</span>', '>חפצים פרמטריים</span>'),
    ('2021–now ↗', '2021 עד היום ↖'),
    ('alt="Render of the Aumbry 2.0 front: three-ply oak with pierced Gothic tracery and orange aluminium tracks"', 'alt="הדמיה של חזית Aumbry 2.0: אלון תלת־שכבתי עם עיטור גותי מחורר ומסילות אלומיניום כתומות"'),
    ('>Aumbry 2.0: historical craft, redesigned</span>', '><bdi>Aumbry 2.0</bdi>: מלאכה היסטורית בעיצוב מחודש</span>'),
    ('2024–25 ↗', '2024–25 ↖'),
    ('04&nbsp;&nbsp;What’s next', '04&nbsp;&nbsp;מה הלאה'),
    ('>Looking for a full-time or near-full-time role, or projects in design and fabrication · Tel Aviv, on site or remote.</p>',
     '>מחפש משרה מלאה או כמעט מלאה, או פרויקטים בעיצוב ובייצור · תל אביב, בסטודיו או מרחוק.</p>'),
    ('>Write to studio@yardenamir.com</a>', '>כתבו לי:&nbsp;<bdi dir="ltr">studio@yardenamir.com</bdi></a>'),
    ('text-decoration: none; font-size: 18px">CV</a>', 'text-decoration: none; font-size: 18px">קורות חיים</a>'),
    ('>Share this flyer ↗</button>', '>שתפו את הפלייר ↖</button>'),
    ('margin-top: 1px">Yarden Amir</div>', 'margin-top: 1px">ירדן עמיר</div>'),
    ('>yardenamir.com · hand-coded, view source welcome</div>', '><bdi dir="ltr">yardenamir.com</bdi> · נכתב ביד, מוזמנים לקרוא את הקוד</div>'),
    # --- the warning card ---
    ('aria-label="Warning: laser cutters are not a game. Press to play. Pick a shape, tap the flyer to place it, and press Cut; that piece of the flyer lifts out."',
     'aria-label="אזהרה: מכונות חיתוך לייזר הן לא משחק. לחצו כדי לשחק. בחרו צורה, הקישו על הפלייר כדי להניח אותה ולחצו חיתוך; החלק הזה של הפלייר יתרומם החוצה."'),
    ('<b>WARNING</b><small>Class 4 laser product</small>', '<b>אזהרה</b><small>מוצר לייזר דרגה 4</small>'),
    ('<div class="w1">LASER CUTTERS<br>ARE NOT A GAME.</div>', '<div class="w1">מכונות חיתוך לייזר<br>הן לא משחק.</div>'),
    ('<span class="dots">...</span>&nbsp;PRESS TO PLAY', '<span class="dots">...</span>&nbsp;לחצו כדי לשחק'),
    ('<li>Pick a shape.</li><li>Tap the flyer to place it; drag, turn, or resize it.</li><li>Press CUT, and that piece of the flyer lifts out.</li>',
     '<li>בחרו צורה.</li><li>הקישו על הפלייר כדי להניח אותה; גררו, סובבו או שנו את גודלה.</li><li>לחצו חיתוך, והחלק הזה של הפלייר יתרומם החוצה.</li>'),
    # --- the dock ---
    ('aria-label="Press play: cut a piece out of this flyer"', 'aria-label="לחצו לשחק: חתכו חלק מהפלייר הזה"'),
    ('<b>READY &middot; PRESS PLAY</b><small>cut a piece out of this flyer</small>', '<b>מוכן &middot; לחצו לשחק</b><small>חתכו חלק מהפלייר הזה</small>'),
    ('<span class="klbl">PLAY</span>', '<span class="klbl">שחקו</span>'),
    ('aria-label="Shapes"', 'aria-label="צורות"'),
    ('aria-label="Mashrabiya rosette" title="Mashrabiya rosette"', 'aria-label="רוזטת משרבייה" title="רוזטת משרבייה"'),
    ('aria-label="Carved Gothic star" title="Carved Gothic star"', 'aria-label="כוכב גותי מגולף" title="כוכב גותי מגולף"'),
    ('aria-label="Lancet tracery" title="Lancet tracery"', 'aria-label="חלון לנצט" title="חלון לנצט"'),
    ('aria-label="Quatrefoil" title="Quatrefoil"', 'aria-label="ארבעה עלים" title="ארבעה עלים"'),
    ('aria-label="Trefoil" title="Trefoil"', 'aria-label="שלושה עלים" title="שלושה עלים"'),
    ('aria-label="Ogee arch" title="Ogee arch"', 'aria-label="קשת אוגי" title="קשת אוגי"'),
    ('aria-label="Egg" title="Egg"', 'aria-label="ביצה" title="ביצה"'),
    ('aria-label="Test-plate mark" title="Test-plate mark"', 'aria-label="סימן לוח הניסוי" title="סימן לוח הניסוי"'),
    ('class="btn primary">CUT</button>', 'class="btn primary">חיתוך</button>'),
    ('class="btn">CLEAR</button>', 'class="btn">ניקוי</button>'),
    ('class="btn">DONE</button>', 'class="btn">סיום</button>'),
    ('class="btn primary">SHARE YOUR CUT &#8599;</button>', 'class="btn primary">שתפו את החיתוך &#8598;</button>'),
    ('class="btn">RELOAD FLYER</button>', 'class="btn">טעינה מחדש</button>'),
    # --- script: status, readout, share ---
    ("hint = 'press play to begin'", "hint = 'לחצו לשחק כדי להתחיל'"),
    ("hint = 'clearing the warning…'", "hint = 'מסיר את האזהרה…'"),
    ("hint = 'closing the lid…'", "hint = 'סוגר את המכסה…'"),
    ("hint = 'cut done…'", "hint = 'החיתוך הסתיים…'"),
    ("hint = 'cutting… ' +", "hint = 'חותך… ' +"),
    ("hint = 'homing the laser…'", "hint = 'הלייזר חוזר לנקודת האפס…'"),
    ("'draw more, or press Cut' : 'drag · top knob turns · corner sizes'", "'ציירו עוד, או לחצו חיתוך' : 'גררו · הידית העליונה מסובבת · הפינה משנה גודל'"),
    ("hint = g.lastJob.pieces + (g.lastJob.pieces === 1 ? ' piece' : ' pieces') + ' cut free · ' + g.lastJob.mm + ' mm of kerf';",
     "hint = (g.lastJob.pieces === 1 ? 'חלק אחד נחתך' : g.lastJob.pieces + ' חלקים נחתכו') + ' · ' + g.lastJob.mm + ' מ״מ של חיתוך';"),
    ("hint = g.lastJob.mm + ' mm of kerf · close a shape to cut out a piece';", "hint = g.lastJob.mm + ' מ״מ של חיתוך · סגרו צורה כדי לחתוך חלק';"),
    ("'draw on the flyer · close a shape · press Cut' : 'pick a shape · tap the flyer to place it'", "'ציירו על הפלייר · סגרו צורה · לחצו חיתוך' : 'בחרו צורה · הקישו על הפלייר כדי להניח אותה'"),
    ("(laserOn ? 'LASER ON' : (cutting ? 'MOVING' : 'ARMED'))", "(laserOn ? 'לייזר פעיל' : (cutting ? 'בתנועה' : 'דרוך'))"),
    ("armB.querySelector('.t small').textContent = 'cut a piece out of this flyer';", "armB.querySelector('.t small').textContent = 'חתכו חלק מהפלייר הזה';"),
    (("'FILMING… '" if VER == '12' else "'RECORDING… '") + " + (g.storyPct || 0) + '%' : 'SHARE YOUR CUT \\u2197'", "'מקליט… ' + (g.storyPct || 0) + '%' : 'שתפו את החיתוך \\u2196'"),
    (("'Making your video · it shares the moment it’s done'" if VER == '12' else "'Recording your cut · Share opens when the video is ready'"),
     ("'מכין את הסרטון · הוא ישותף ברגע שיהיה מוכן'" if VER == '12' else "'מקליט את החיתוך · השיתוף ייפתח כשהסרטון יהיה מוכן'")),
    ("'Shares a picture of your piece · the link is copied for a Link sticker'", "'משתף תמונה של החלק שלכם · הקישור מועתק לסטיקר קישור'"),
    ("'Shares a video of your cut · the link is copied for a Link sticker'", "'משתף סרטון של החיתוך שלכם · הקישור מועתק לסטיקר קישור'"),
    ("'Could not film the cut; the link will still be copied'", "'לא הצלחנו להקליט את החיתוך; הקישור עדיין יועתק'"),
    ("'Yarden Amir is on a job hunt. He wants you to cut up his resume. '", "'ירדן עמיר מחפש עבודה. הוא רוצה שתצרבו לו את קורות החיים. '"),
    ("'Shared · the link is copied: add it with a Link sticker'", "'שותף · הקישור הועתק: הוסיפו אותו עם סטיקר קישור'"),
    ("'Your video is ready · tap Share'", "'הסרטון מוכן · הקישו על שיתוף'"),
    ("'Link copied: job.yardenamir.com · add it with a Link sticker'", "'הקישור הועתק: job.yardenamir.com · הוסיפו אותו עם סטיקר קישור'"),
    ("this.shareMsg = (f.type === 'video/mp4' ? 'Video' : 'Image') + ' saved and link copied · post it to your story with a Link sticker';",
     "this.shareMsg = (f.type === 'video/mp4' ? 'הסרטון נשמר' : 'התמונה נשמרה') + ' והקישור הועתק · העלו לסטורי עם סטיקר קישור';"),
    ("'Link copied: job.yardenamir.com'", "'הקישור הועתק: job.yardenamir.com'", 2),
    ("{ title: 'Yarden Amir is on a job hunt', text: 'Cut something with a laser on his resume.', url: this.SITE }", "{ title: 'ירדן עמיר מחפש עבודה', text: 'חתכו משהו בלייזר מקורות החיים שלו.', url: this.SITE }"),
    # --- the video, set right to left ---
    ("['500 70px \"EB Garamond\"', '500 46px \"EB Garamond\"', '500 26px \"IBM Plex Mono\"', '400 30px \"IBM Plex Mono\"']",
     "['500 76px \"David Libre\"', '500 48px \"David Libre\"', '500 70px \"David Libre\"', '500 30px \"IBM Plex Sans Hebrew\"', '400 20px \"IBM Plex Sans Hebrew\"', '500 26px \"IBM Plex Mono\"', '400 25px \"IBM Plex Mono\"']"),
    ("const serif = '\"EB Garamond\", Garamond, serif', mono = '\"IBM Plex Mono\", monospace';",
     "const serif = '\"David Libre\", \"EB Garamond\", Garamond, serif', mono = '\"IBM Plex Sans Hebrew\", \"IBM Plex Mono\", monospace', latin = '\"IBM Plex Mono\", monospace';"),
    ("""        if ('letterSpacing' in ctx) ctx.letterSpacing = '2px';
        ctx.fillText('I LASER-CUT HIS WEBSITE', 110, 278);
        if ('letterSpacing' in ctx) ctx.letterSpacing = '0px';
        ctx.fillStyle = '#262422'; ctx.font = '500 70px ' + serif;
        ['Yarden Amir is on a job hunt.', 'He wants you to cut up', 'his resume.'].forEach((l, i) => ctx.fillText(l, 110, 370 + i * 76));""",
     """        ctx.direction = 'rtl'; ctx.textAlign = 'right'; ctx.font = '500 30px ' + mono;
        ctx.fillText('חתכתי לו את האתר בלייזר', 970, 278);
        ctx.fillStyle = '#262422'; ctx.font = '500 76px ' + serif;
        ['ירדן עמיר מחפש עבודה.', 'הוא רוצה שתצרבו לו', 'את קורות החיים.'].forEach((l, i) => ctx.fillText(l, 970, 374 + i * 82));"""),
    ("""        ctx.font = '400 25px ' + mono; ctx.fillStyle = '#262422'; ctx.textBaseline = 'middle';""",
     """        ctx.font = '400 25px ' + latin; ctx.fillStyle = '#262422'; ctx.textBaseline = 'middle';"""),
    ("""        ctx.drawImage(plateImg, 110, 1664, 91, 91);
        ctx.fillStyle = '#262422'; ctx.font = '500 44px ' + serif; ctx.fillText('Yarden Amir', 223, 1704);
        ctx.fillStyle = '#5F5A52'; ctx.font = '400 19px ' + mono; ctx.fillText('Designer · Making & Fabrication Instructor · Craft Researcher', 223, 1742);""",
     """        ctx.drawImage(plateImg, 879, 1664, 91, 91);
        ctx.direction = 'rtl'; ctx.textAlign = 'right';
        ctx.fillStyle = '#262422'; ctx.font = '500 48px ' + serif; ctx.fillText('ירדן עמיר', 857, 1706);
        ctx.fillStyle = '#5F5A52'; ctx.font = '400 20px ' + mono; ctx.fillText('מעצב רב תחומי \\u00b7 מדריך מייקינג ופבריקציה \\u00b7 חוקר תהליכי מלאכה', 857, 1744);"""),
    ("""            ctx.fillStyle = '#FFFFFF'; ctx.font = '500 66px ' + serif; ctx.fillText('Give it a go →', 146, 1583);
            ctx.font = '500 26px ' + mono; ctx.textAlign = 'right'; ctx.fillText('job.yardenamir.com', 934, 1577); ctx.textAlign = 'left';""",
     """            ctx.fillStyle = '#FFFFFF'; ctx.font = '500 70px ' + serif; ctx.direction = 'rtl'; ctx.textAlign = 'right'; ctx.fillText('נסו בעצמכם.ן', 934, 1585);
            ctx.font = '500 26px ' + latin; ctx.direction = 'ltr'; ctx.textAlign = 'left'; ctx.fillText('job.yardenamir.com', 146, 1577);"""),
]
for t in T:
    p.rep(*t)

if '· 2019–2026</span>' in p.h: p.rep('· 2019–2026</span>', '· 2020–2026</span>')
# year ranges read left to right inside Hebrew text
i0 = p.h.index('<div id="app"'); i1 = p.h.index('<div id="dock"')
p.h = p.h[:i0] + re.sub(r'(?<!\d)(\d{4}–\d{2,4})', r'<bdi dir="ltr">\1</bdi>', p.h[i0:i1]) + p.h[i1:]

# right to left: the flyer column, the warning, the dock
p.rep('<div style="width: 100%; min-width: 320px; box-sizing: border-box; background: #FFFFFF;', '<div dir="rtl" style="width: 100%; min-width: 320px; box-sizing: border-box; background: #FFFFFF;')
p.rep('<div id="warn" role="button"', '<div id="warn" dir="rtl" role="button"')
p.rep('<div id="dock"><div id="panel">', '<div id="dock"><div id="panel" dir="rtl">')

# one size larger for Hebrew, in the flyer and on the warning card
i0 = p.h.index('<div id="app"'); i1 = p.h.index('<div id="dock"')
seg = re.sub(r'font-size: (\d+(?:\.\d+)?)px', lambda m: 'font-size: %gpx' % (float(m.group(1)) + (1 if float(m.group(1)) <= 14 else 2)), p.h[i0:i1])
p.h = p.h[:i0] + seg + p.h[i1:]

HE_CSS = '''
/* Hebrew: no tracking, mirrored details, one size larger where the CSS sets type */
#app [dir=rtl] *,#warn *,#panel *{letter-spacing:0 !important}
.sk-tape{font-size:15px;padding:6px 10px 5px}
[dir=rtl] .sk-tag{padding:6px 24px 6px 12px !important}
[dir=rtl] .sk-tag::before{left:auto;right:9px}
#warn{text-align:right}
#warn .w1{font-size:27px;line-height:1.2}
#warn .w2{font-size:19px}
#warn .w3{padding:12px 20px 0 0;font-size:14px;text-align:right}
#warn .wh b{font-size:22px}
#warn .wh small{font-size:12px}
#dock .arm .t{padding:0 18px 0 0}
#dock .arm .t::before{left:auto;right:2px}
#dock .arm .t b{font-size:16px}
#dock .arm .t small{font-size:13px}
#dock .arm .klbl{font-size:12px}
.btn{font-size:15px}
#status,#shareMsg{font-size:12.5px}
'''
if VER != '12': HE_CSS += '#app .sk-primary{font-size:min(22px,5.6vw) !important}\n'
p.rep('</style>\n</head>', HE_CSS + '</style>\n</head>')
add_switch(p, 'v'+VER+'e', 'en', 'English')

for folder, page in (('v'+VER+'e', e), ('v'+VER+'h', p)):
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    open(os.path.join(ROOT, folder, 'index.html'), 'w').write(page.h)
    print(folder, 'written')
