#!/usr/bin/env python3
"""Hebrew version of the Aumbry 2.0 PDF: reads Aumbry01-04, 06 and writes AumbryHe01-04, 06,
using hebrew_pdf.hebrew() (right to left, Hebrew fonts, Latin runs kept left to right).
Usage: aumbry_he.py <folder holding project/*.dc.html>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hebrew_pdf
B = hebrew_pdf.B

T = {
 # running heads and footers
 'AUMBRY 2.0': B('AUMBRY 2.0'), 'YARDEN AMIR': 'ירדן עמיר', 'Yarden Amir': 'ירדן עמיר',
 # cover
 'PORTFOLIO 03 / 03&nbsp;·': 'תיק עבודות %s&nbsp;·' % B('03 / 03'),
 'HISTORICAL CRAFT → DESIGN PROPOSAL': 'מלאכה היסטורית ← הצעה עיצובית',
 'A late-medieval food cupboard, redesigned for digital fabrication: each hand-made feature of the original answered by its machine-age counterpart.':
   'ארון מזונות מסוף ימי הביניים, שעוצב מחדש לייצור דיגיטלי: לכל פרט שנעשה במקור ביד יש מקבילה מעידן המכונה.',
 'The original': 'המקור', 'The concept': 'הקונספט', 'Four translations': 'ארבעה תרגומים',
 'Aumbry 2.0: toward production': '%s: לקראת ייצור' % B('Aumbry 2.0'),
 'Proposal for Jerusalem Design Week 2024 · developed for CNC, 2025': 'הצעה לשבוע העיצוב ירושלים 2024 · פותח ל־CNC, 2025',
 'Rhino · Grasshopper · ShopBot CNC': 'Rhino · Grasshopper · ShopBot CNC',
 'Aumbry 2.0, proposed display': '%s, הצעה לתצוגה' % B('Aumbry 2.0'),
 '(2025; three-ply oak &amp; anodised aluminium T-tracks)': '(2025; אלון תלת־שכבתי ומסילות T מאלומיניום מאולגן)',
 '· 102 × 44 × 110cm': '· %s' % B('102 × 44 × 110cm'),
 'Render of the proposed display: the oak aumbry on a plinth, with its milled side panels hung flat on the wall beside it':
   'הדמיה של התצוגה המוצעת: ארון האלון על בסיס, ולוחות הצד המכורסמים תלויים שטוחים על הקיר לצדו',
 # 02 the original
 '01 · THE ORIGINAL': '01 · המקור', 'The honoured ancestor of the cupboard': 'האב הקדמון המכובד של המזווה',
 'Today an aumbry is a church cupboard for sacred vessels. In the 1400s and 1500s it was just as common in homes, as a locked store for food. The church sanctified its form; outside the church it kept evolving, into the pantry, the kitchen cabinet, and the bookcase.':
   'היום אמברי הוא ארון כנסייה לכלי קודש. במאות ה־15 וה־16 הוא היה נפוץ באותה מידה בבתים, כארון נעול לאחסון מזון. הכנסייה קידשה את צורתו; מחוץ לכנסייה הוא המשיך להתפתח, למזווה, לארון המטבח, ולכוננית הספרים.',
 'Its front is pierced with Gothic tracery, and not only for ornament: the openings ventilate the case, with cloth fixed behind them against insects. The joinery is basic: rabbets, dados, and nails.':
   'חזיתו מחוררת בעיטורי סבכה גותיים, ולא רק לנוי: הפתחים מאווררים את הארון, ומאחוריהם מתוח בד נגד חרקים. החיבורים פשוטים: מדרגות, חריצים, ומסמרים.',
 'My starting point was furniture maker and historian Christopher Schwarz’s build of a c.&nbsp;1490 aumbry in':
   'נקודת המוצא שלי הייתה האמברי מסביבות 1490 שבנה כריסטופר שוורץ, נגר והיסטוריון רהיטים, בספרו',
 'The Anarchist’s Design Book': B('The Anarchist’s Design Book'),
 '(Lost Art Press, 2019), a design written for the amateur woodworker.': '(%s), תוכנית בנייה שנכתבה לנגרים חובבים.' % B('Lost Art Press, 2019'),
 'Reference images collected during research · Schwarz photo: Al Parrish': 'תמונות ייחוס שנאספו במהלך המחקר · צילום של שוורץ: %s' % B('Al Parrish'),
 'The c. 1490 original': 'המקור, סביב 1490', 'Schwarz’s reproduction': 'השחזור של שוורץ', 'His measured drawing': 'השרטוט המדוד שלו',
 # 03 concept
 '02 · CONCEPT': '02 · קונספט', 'Between the sanctified and the new': 'בין המקודש לחדש',
 'Schwarz stays faithful to one 15th-century piece and the craft of its time. I took his plan and redesigned the aumbry knowing it would be made by digital means, not by hand tools alone. Particular motifs were changed to make its digital making visible, while keeping its identity as a link in the long chain of storage furniture.':
   'שוורץ נאמן לפריט המקורי מהמאה ה־15 ולמלאכה של זמנו. לקחתי את התוכנית שלו ועיצבתי את הארון מחדש בידיעה שייוצר באמצעים דיגיטליים, ולא רק בכלים ידניים. שיניתי כמה מוטיבים כדי שהייצור הדיגיטלי יהיה גלוי, ושמרתי על זהותו של הארון כחוליה בשרשרת הארוכה של רהיטי האחסון.',
 'MATERIALS': 'חומרים', 'SIZE': 'מידות', 'TOOLS': 'כלים',
 'Three-ply oak board, anodised aluminium T-tracks, plastic dowels, metal hardware': 'לוח אלון תלת־שכבתי, מסילות T מאלומיניום מאולגן, דיבלים מפלסטיק, פרזול מתכת',
 '102 W × 44 D × 110 H cm': '%s (רוחב × עומק × גובה)' % B('102 × 44 × 110cm'),
 'Rhino · Grasshopper (tracery, shiplap) · rendering': 'Rhino · Grasshopper (סבכה, שילוב לוחות) · הדמיה',
 'Door, render': 'דלת, הדמיה',
 # 04 four translations
 '03 · FOUR TRANSLATIONS': '03 · ארבעה תרגומים', 'Hand-made features, answered by machine-made ones': 'לכל פרט בעבודת יד, תשובה בעבודת מכונה',
 'Original (top) → Aumbry 2.0 (below)': 'המקור (למעלה) ← %s (למטה)' % B('Aumbry 2.0'),
 'TRACERY': 'סבכה', 'FIXINGS': 'חיבורים', 'LOCK': 'מנעול', 'JOINERY': 'נגרות',
 'Hand-carved Gothic piercing': 'ניקוב גותי מגולף ביד', 'Stepped milled tracery': 'סבכה מכורסמת במדרגות',
 'Hand carving → stepped “contour” milling. The Gothic identity stays; the terraces show the machine that made it.':
   'גילוף ביד ← כרסום "קווי גובה" במדרגות. הזהות הגותית נשארת; המדרגות חושפות את המכונה שיצרה אותן.',
 'Nailed carcase, hand tools': 'גוף ממוסמר, כלים ידניים', 'Dowel heads on the top': 'ראשי דיבלים על המכסה',
 'Nails → IKEA plastic dowels. The original was simply nailed; the dowel winks at the consumer world this piece lives in.':
   'מסמרים ← דיבלים מפלסטיק של איקאה. המקור פשוט מוסמר; הדיבל קורץ לעולם הצרכני שבו הארון הזה חי.',
 'Forged lock and key': 'מנעול ומפתח מחושלים', 'RFID plate on a track': 'לוחית RFID על מסילה',
 'An antique-style key → an RFID lock.': 'מפתח בסגנון עתיק ← מנעול RFID.',
 'Shiplap: room for wood to move': 'שילוב לוחות: מקום לעץ לזוז', 'The back: T-tracks between three-ply panels': 'הגב: מסילות T בין לוחות תלת־שכבתיים',
 'Joints that let solid wood move → aluminium T-tracks on stable three-ply oak. A deliberate skeuomorph from woodworking jigs, also replacing the carved ornament on the front.':
   'חיבורים שמאפשרים לעץ מלא לזוז ← מסילות T מאלומיניום על אלון תלת־שכבתי יציב. סקאומורף מכוון מעולם הג׳יגים של הנגרות, שמחליף גם את העיטור המגולף בחזית.',
 # 06 production
 '04 · AUMBRY 2.0 · 2025': '04 · %s · 2025' % B('AUMBRY 2.0'), 'From proposal to cutting files': 'מהצעה לקובצי חיתוך',
 'Side panels drawn for a ShopBot CNC, then milled': 'לוחות הצד: שרטוט ל־%s, ואחר כך כרסום' % B('ShopBot CNC'),
 'In 2025 the proposal became a set of machine files. The tracery that Schwarz cuts with a drill, chisel, and rasps is drawn as nested pockets, each a step deeper, so the router leaves the terraces that read as Gothic carving.':
   'ב־2025 ההצעה הפכה לקובצי מכונה. הסבכה ששוורץ חותך במקדחה, במפסלת, ובפצירות משורטטת ככיסים זה בתוך זה, כל אחד עמוק במדרגה אחת מקודמו, והכרסום משאיר מדרגות שנראות כמו גילוף גותי.',
 'cut through, 20mm': 'חיתוך מלא, %s' % B('20mm'), '10mm pocket': 'כיס %s' % B('10mm'), '6mm pocket': 'כיס %s' % B('6mm'),
 '3mm pocket': 'כיס %s' % B('3mm'), '2mm pocket': 'כיס %s' % B('2mm'),
 'PANEL': 'לוח', 'MACHINE': 'מכונה', '1305 × 328 × 20mm': B('1305 × 328 × 20mm'),
 'ShopBot, 8mm up-down end mill, hardwood': 'ShopBot, כרסומת up-down של %s, עץ קשה' % B('8mm'),
 'terraced pockets in place of hand carving': 'כיסים במדרגות במקום גילוף ביד',
 'Side panel, drawn': 'לוח צד, משורטט', '…and milled': '…ומכורסם',
}
ALT = {
 'Render of the proposed display: the oak aumbry on a plinth, with its milled side panels hung flat on the wall beside it': 'הדמיה של התצוגה המוצעת: ארון האלון על בסיס, ולוחות הצד המכורסמים תלויים שטוחים על הקיר לצדו',
 'Late-medieval oak aumbry with pierced Gothic tracery and iron hinges': 'ארון אלון מסוף ימי הביניים עם סבכה גותית מחוררת וצירי ברזל',
 'Christopher Schwarz’s oak reproduction of the aumbry in a room': 'השחזור של כריסטופר שוורץ לארון, מאלון, בחדר',
 'Measured drawing of the aumbry carcase and shelves': 'שרטוט מדוד של גוף הארון והמדפים',
 'Close render of the door: stepped, milled tracery between dark aluminium tracks': 'הדמיה קרובה של הדלת: סבכה מכורסמת במדרגות בין מסילות אלומיניום כהות',
 'Hand-carved Gothic piercing': 'ניקוב גותי מגולף ביד',
 'The four-pointed motif in the milled door tracery: each curve and diamond steps down in terraces, the marks of contour milling': 'המוטיב בעל ארבעת הקצוות בסבכת הדלת: כל קשת ומעוין יורדים במדרגות, סימני כרסום קווי גובה',
 'Nailed carcase, hand tools': 'גוף ממוסמר, כלים ידניים', 'Dowel heads on the top': 'ראשי דיבלים על המכסה',
 'Line drawing of a white plastic furniture dowel: a disc head on a barbed shank, and its round head seen from above': 'שרטוט קווי של דיבל רהיטים מפלסטיק לבן: ראש עגול על גוף משונן, והראש במבט מלמעלה',
 'Forged lock and key': 'מנעול ומפתח מחושלים', 'RFID plate on a track': 'לוחית RFID על מסילה',
 'Shiplap: room for wood to move': 'שילוב לוחות: מקום לעץ לזוז',
 'The back of the aumbry: two wide three-ply oak panels with dark aluminium T-tracks between them and at the edges, in place of shiplapped boards': 'גב הארון: שני לוחות אלון תלת־שכבתיים רחבים עם מסילות T כהות ביניהם ובקצוות, במקום לוחות משולבים',
 'CNC drawing of the full side panel with two tracery openings': 'שרטוט CNC של לוח הצד המלא עם שני פתחי סבכה',
 'One CNC-milled three-ply oak side panel on a workshop table, its terraced tracery cut through, a black aluminium T-track along its edge': 'לוח צד מאלון תלת־שכבתי, מכורסם ב־CNC, על שולחן בסדנה, הסבכה במדרגות חתוכה, ומסילת T שחורה לאורך הקצה',
}

if __name__ == '__main__':
    root = sys.argv[1]
    hebrew_pdf.T.update(T); hebrew_pdf.ALT.update(ALT)
    for n in ('01', '02', '03', '04', '06'):
        h, miss = hebrew_pdf.hebrew(open(os.path.join(root, 'project', 'Aumbry%s.dc.html' % n)).read(), int(n))
        h = h.replace('Aumbry<br>2.0', 'אמברי<br>%s' % B('2.0'))
        # concept page: the text sits at the top of its column, next to the heading and the image, not floating mid-page
        h = h.replace('grid-template-columns: 1.0fr 1.15fr; gap: 32px; align-items: center', 'grid-template-columns: 1.0fr 1.15fr; gap: 28px; align-items: start')
        if n == '03':  # heading and spread centred vertically: an equal spacer above them, matching the one below
            k = h.index('<div style="display: flex; flex-direction: column; gap: 8px">')
            h = h[:k] + '<div style="flex: 1"></div>' + h[k:]
        # cover: the render cropped of its empty right edge, so the piece sits close to the text; same height as before
        h = h.replace('<img src="/_blob/07952e6710822ab6e7f68572d1c9de38"', '<img src="/_blob/c4406b25d69f46eebe064ce25ecbaafa"')
        h = h.replace('width: 100%; aspect-ratio: 1.294 / 1; object-fit: contain', 'width: 81.3%; aspect-ratio: 1300 / 1236; object-fit: contain')
        open(os.path.join(root, 'project', 'AumbryHe%s.dc.html' % n), 'w').write(h)
        print('AumbryHe' + n, 'untranslated:', [m for m in miss if m not in ('Rhino', 'Grasshopper')] or 'none')
