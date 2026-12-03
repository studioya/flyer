#!/usr/bin/env python3
"""Hebrew version of a portfolio PDF: reads the English canvas pages and writes CeramicsHeNN pages.
Right to left (the layout mirrors by itself), David Libre and IBM Plex Sans Hebrew, no letter-spacing,
bold (not italic) caption titles, arrows reversed, Latin runs kept left to right.
Usage: hebrew_pdf.py <folder holding project/*.dc.html>
"""
import os, re, sys

B = lambda s: '<bdi dir="ltr" style="white-space: nowrap">%s</bdi>' % s
T = {  # English text node -> Hebrew
 'PORTFOLIO 01 / 03&nbsp;·': 'תיק עבודות %s&nbsp;·' % B('01 / 03'),
 'MATERIAL RESEARCH → DESIGNED OBJECTS': 'מחקר חומרי ← חפצים מעוצבים',
 'Glazing clay with a laser, using nothing but the clay itself, then carrying the method into wall pieces, tableware, and a retail series.':
   'זיגוג חימר בלייזר בלי שום תוסף, רק מהחימר עצמו, ומשם השיטה עברה לאריחי קיר, לכלי שולחן, ולסדרה למכירה.',
 '01–04': B('01–04'), '05–09': B('05–09'),
 'Research · question, calibration matrix, clay bodies': 'מחקר · שאלה, מטריצת כיול, סוגי חימר',
 'Objects · azulejo, tableware, exhibition, Passover sale': "חפצים · אזולז'ו, כלי שולחן, תערוכה, מכירת פסח",
 'Yarden Amir': 'ירדן עמיר', 'YARDEN AMIR': 'ירדן עמיר',
 'MDes Industrial Design · Bezalel Academy': 'תואר שני בעיצוב תעשייתי · בצלאל',
 'Radial tone test': 'בדיקת גוונים רדיאלית',
 ', for the Seven Species wall tiles (2023; laser-etched clay)': ', לאריחי הקיר של שבעת המינים (2023; חימר צרוב בלייזר)',
 'LASERS × CERAMICS · RESEARCH': 'לייזר × קרמיקה · מחקר', 'LASERS × CERAMICS · OBJECTS': 'לייזר × קרמיקה · חפצים',
 '01 · QUESTION': '01 · שאלה',
 'What happens when you use a laser to apply localized heat to clay?': 'מה קורה כשמחממים חימר נקודתית בלייזר?',
 'MAPPED VARIABLES': 'משתנים שנבדקו', 'Speed': 'מהירות', 'Power': 'עוצמה', 'Focus': 'מיקוד',
 'Hatch interval': 'מרווח קווים', 'Firing stage': 'שלב השריפה', 'before / after bisque': 'לפני / אחרי ביסקוויט',
 'First trials · porcelain fired at 1000° and 1200° · 20–60mm/s at 30–32% power':
   'ניסיונות ראשונים · פורצלן שנשרף ב־%s וב־%s · %s בעוצמה של %s' % (B('1000°'), B('1200°'), B('20–60mm/s'), B('30–32%')),
 '02 · MATRIX': '02 · מטריצה', 'Speed × power × focus': 'מהירות ×<br>עוצמה ×<br>מיקוד',
 'One matrix per tile': 'מטריצה אחת לכל אריח', 'Hatch density varies tile to tile': 'צפיפות הקווים משתנה מאריח לאריח',
 'Same settings, etched before and after firing': 'אותן הגדרות, צריבה לפני השריפה ואחריה', 'Clay body: SM0.5': 'סוג החימר: SM0.5',
 'BEFORE FIRING': 'לפני השריפה', 'AFTER BISQUE': 'אחרי ביסקוויט',
 'Test plate': 'צלחת ניסוי', ', for Plates for Democracy (2023; white earthenware)': ', <i>צלחות בעד דמוקרטיה</i> (2023; חרס לבן)',
 '03 · WHITE EARTHENWARE': '03 · חרס לבן', 'Same method, a second clay body, for a pop-up exhibition.': 'אותה שיטה, סוג חימר אחר, לתערוכת פופ־אפ.',
 'We did not get to choose the ceramic material for this project. I asked for a test plate to carry out my research before committing to the final design.':
   'בפרויקט הזה לא יכולנו לבחור את החימר. ביקשתי צלחת ניסוי כדי לחקור אותו לפני שהתחייבתי לעיצוב הסופי.',
 'The final piece was co-designed with Shira Silverstone.': 'את העבודה הסופית עיצבתי יחד עם שירה סילברסטון.',
 '04 · CALIBRATION': '04 · כיול', 'One clay body. A palette of tones for SM0.5. No glaze added.': 'סוג חימר אחד. פלטת גוונים ל־SM0.5. בלי זיגוג.',
 'TONE': 'גוון', 'SPEED': 'מהירות', 'POWER': 'עוצמה', 'FOCUS': 'מיקוד', 'HATCH INTERVAL': 'מרווח קווים', 'ETCHED': 'נצרב',
 'in focus': 'במיקוד', 'before firing': 'לפני השריפה', 'after firing': 'אחרי השריפה',
 'Swatches sampled from the photographed tiles': 'הגוונים נדגמו מתצלומי האריחים',
 '05 · AZULEJO': "05 · אזולז'ו", 'Application: wall tiles that portray digital craft': 'יישום: אריחי קיר שמציגים מלאכה דיגיטלית',
 'Young adult operating a soldering iron': 'צעיר עובד עם מלחם', '(2023; SM0.5 clay)': '(2023; חימר SM0.5)',
 'A woman operating a 3D printer': 'אישה מפעילה מדפסת תלת־ממד', '(2023; SM0.2 clay)': '(2023; חימר SM0.2)',
 '· 64 × 64cm': '· %s' % B('64 × 64cm'),
 'Azulejo format · scenes of digital labour, imagined with AI · every tone from the clay itself, no glaze':
   "בפורמט אזולז'ו · סצנות של עבודה דיגיטלית שדמיינתי בעזרת AI · כל הגוונים מהחימר עצמו, בלי זיגוג",
 '06 · TABLEWARE': '06 · כלי שולחן', 'Porcelain: etched, not glazed': 'פורצלן: צרוב, לא מזוגג',
 'For porcelain I chose not to glaze. I etched the motif into the clay before firing, so the grooves could take the cobalt.':
   'בפורצלן בחרתי לא לזגג. צרבתי את המוטיב בחימר לפני השריפה, כדי שהחריצים יספגו את הקובלט.',
 'Soup dish': 'צלחת מרק', '(2023; porcelain &amp; cobalt)': '(2023; פורצלן וקובלט)', 'Plate and cups': 'צלחת וכוסות', 'Soup dish, plate, and cups': 'צלחת מרק, צלחת, וכוסות',
 '07 · UP CLOSE': '07 · מקרוב', 'Digital patterns that read as handmade': 'דגמים דיגיטליים שנראים כמו עבודת יד',
 'Plate, detail': 'צלחת, פרט', '(2023; unglazed porcelain)': '(2023; פורצלן לא מזוגג)', 'Soup dish, detail': 'צלחת מרק, פרט',
 '08 · EXHIBITION': '08 · תערוכה', 'Shown together, MDes graduate show': 'הכול יחד, בתערוכת הגמר של התואר השני',
 'Photo: Dor Kedmi': 'צילום: דור קדמי', 'The Craft of Crafting': B('The Craft of Crafting'),
 ', MDes graduate show, Bezalel (2023; terracotta, earthenware, &amp; porcelain)': ', תערוכת גמר, בצלאל (2023; טרקוטה, חרס, ופורצלן)',
 '09 · PASSOVER 2024': '09 · פסח 2024', 'A limited series of pot holders, inspired by the Haggadah': 'סדרה מוגבלת של תחתיות לסירים, בהשראת ההגדה',
 'Clear-glazed and fired to a high temperature, every piece settles into soft, warm tones.': 'הזיגוג השקוף והשריפה בחום גבוה נותנים לכל תחתית גוונים רכים וחמים.',
 'WHAT THIS SHOWS': 'מה העבודה מדגימה', 'Material testing': 'בדיקות חומר', 'Laser process development': 'פיתוח תהליך לייזר',
 'Process to product': 'מתהליך למוצר', 'Small-batch production': 'ייצור בסדרות קטנות', 'Pattern design': 'עיצוב דוגמאות', 'Retail': 'מכירה קמעונאית',
 '→ Continued in portfolio 02: Parametric objects': '← ההמשך בתיק 02: חפצים פרמטריים',
}
ALT = {
 'Square ceramic test tile etched with a radial pattern of sectors in different tones': 'אריח ניסוי קרמי מרובע, צרוב בדוגמה רדיאלית של מגזרים בגוונים שונים',
 'Six small porcelain test discs, each pinned to a paper tag with handwritten firing temperature, laser speed, and power': 'שש דסקיות ניסוי קטנות מפורצלן, כל אחת מוצמדת לתווית נייר עם טמפרטורת השריפה, מהירות הלייזר, והעוצמה בכתב יד',
 'Three ceramic test tiles, each etched with a three-by-three grid of overlapping circles at different laser settings, before firing': 'שלושה אריחי ניסוי, כל אחד צרוב ברשת של שלושה על שלושה עיגולים חופפים בהגדרות לייזר שונות, לפני השריפה',
 'The same three test matrices etched after bisque firing, showing lighter and greyer tones': 'אותן שלוש מטריצות, צרובות אחרי שריפת ביסקוויט, בגוונים בהירים ואפורים יותר',
 'Round white earthenware test piece with a diagonal grid of etched circles in grey-green tones and pencil notes around the rim': 'צלחת ניסוי עגולה מחרס לבן עם רשת אלכסונית של עיגולים צרובים בגווני אפור־ירוק והערות בעיפרון סביב השפה',
 'Three calibration tiles with their laser settings etched into the surface: a fine grid, a pale green field, and a blue-grey field': 'שלושה אריחי כיול עם הגדרות הלייזר צרובות על פניהם: רשת דקה, שדה ירקרק בהיר, ושדה אפור־כחלחל',
 'Three calibration tiles in tan, brown, and grey, each with its laser settings etched into the surface': 'שלושה אריחי כיול בחום בהיר, חום, ואפור, כל אחד עם הגדרות הלייזר צרובות על פניו',
 'Wall of laser-etched tiles forming an image of a young adult soldering, in blue, tan, and brown': 'קיר אריחים צרובים בלייזר שיוצרים דמות של צעיר מלחים, בכחול, חום בהיר, וחום',
 'Wall of laser-etched tiles forming an image of a woman working at a 3D printer, in tan and lilac': 'קיר אריחים צרובים בלייזר שיוצרים דמות של אישה ליד מדפסת תלת־ממד, בחום בהיר ולילך',
 'Porcelain soup dish etched with a field of wheat and dots, filled with cobalt blue': 'צלחת מרק מפורצלן, צרובה בשדה של שיבולים ונקודות וממולאת בכחול קובלט',
 'Porcelain plate etched with a blue grid and one filled square': 'צלחת פורצלן צרובה ברשת כחולה ובריבוע מלא אחד',
 'Two porcelain cups etched in cobalt, one with wheat stalks and one with overlapping circles': 'שתי כוסות פורצלן צרובות בקובלט, אחת עם שיבולים ואחת עם עיגולים חופפים',
 'Macro view of white wheat stalks laser-etched into unglazed porcelain': 'מבט מקרוב על שיבולים לבנות צרובות בלייזר בפורצלן לא מזוגג',
 'Macro view of wheat stalks and dots etched into porcelain and filled with cobalt blue': 'מבט מקרוב על שיבולים ונקודות צרובות בפורצלן וממולאות בכחול קובלט',
 'Gallery with a tall column of etched terracotta pots, two tile walls, and a table of porcelain': 'גלריה עם עמוד גבוה של עציצי טרקוטה צרובים, שני קירות אריחים, ושולחן פורצלן',
 'Table with porcelain cups and plates etched in cobalt blue': 'שולחן עם כוסות וצלחות פורצלן צרובות בכחול קובלט',
 'Framed laser-etched ceramic pot holder with an ornate Passover motif': 'תחתית לסיר מקרמיקה צרובה בלייזר, ממוסגרת, עם מוטיב פסח מעוטר',
}


def hebrew(h, n):
    h = h.replace('<html lang="en">', '<html lang="he">')
    h = h.replace('IBM+Plex+Mono:wght@400;500;700&amp;display=swap', 'IBM+Plex+Mono:wght@400;500;700&amp;family=David+Libre:wght@400;500;700&amp;family=IBM+Plex+Sans+Hebrew:wght@400;500;700&amp;display=swap')
    h = re.sub(r"'EB Garamond', Garamond", "'David Libre', 'EB Garamond', Garamond", h)
    h = re.sub(r"'IBM Plex Mono', ui-monospace", "'IBM Plex Sans Hebrew', 'IBM Plex Mono', ui-monospace", h)
    h = re.sub(r'letter-spacing: 0\.0[16]em', 'letter-spacing: 0', h)
    h = h.replace('<b><i>', '<b>').replace('</i></b>', '</b>')
    h = h.replace('Lasers ×<br>Ceramics', 'לייזר ×<br>קרמיקה')
    # mirror explicit alignment
    h = h.replace('text-align: right', 'text-align: @@').replace('text-align: left', 'text-align: right').replace('text-align: @@', 'text-align: left')
    # tables: every cell starts at the right edge of its column, and the data columns share the width equally,
    # so each value sits under its own heading at an even rhythm
    h = re.sub(r'(<t[hd] style="[^"]*)text-align: left', r'\1text-align: right', h)
    h = h.replace('<table style="width: 100%; border-collapse: collapse;', '<table style="width: 100%; table-layout: fixed; border-collapse: collapse;')
    # the page root reads right to left
    h = h.replace('<div style="width: 1123px; height: 794px;', '<div dir="rtl" lang="he" style="width: 1123px; height: 794px;', 1)
    missing = []
    for m in set(re.findall(r'>([^<>]+)<', h.split('<x-dc>', 1)[1].split('</x-dc>', 1)[0])):
        s = m.strip()
        if s in T: h = h.replace('>' + m + '<', '>' + m.replace(s, T[s]) + '<')
        elif re.search(r'[A-Za-z]{3,}', s) and s not in ('yardenamir.com', 'studio@yardenamir.com', '@yardenamirstudio') and not re.fullmatch(r'[\d.+–%×mcm/s ]+', s):
            missing.append(s)
    # text nodes are visited in set order, so an isolated run can be isolated twice; collapse the doubles
    bd = '<bdi dir="ltr" style="white-space: nowrap">'
    while bd + bd in h: h = re.sub(re.escape(bd + bd) + r'(.*?)</bdi></bdi>', lambda m: bd + m.group(1) + '</bdi>', h)
    for a, b in ALT.items(): h = h.replace('alt="%s"' % a, 'alt="%s"' % b)
    for a in re.findall(r'alt="([^"]*[A-Za-z]{4,}[^"]*)"', h): missing.append('ALT ' + a)
    title = re.search(r'<title>([^<]*)</title>', h).group(1)
    h = h.replace('<title>%s</title>' % title, '<title>%s (עברית)</title>' % title)
    return h, missing


if __name__ == '__main__':
    root = sys.argv[1]
    for n in range(1, 11):
        h, miss = hebrew(open(os.path.join(root, 'project', 'Ceramics%02d.dc.html' % n)).read(), n)
        open(os.path.join(root, 'project', 'CeramicsHe%02d.dc.html' % n), 'w').write(h)
        print('CeramicsHe%02d' % n, 'untranslated:', miss if miss else 'none')
