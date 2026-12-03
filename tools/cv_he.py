#!/usr/bin/env python3
"""Hebrew CV: reads project/CV.dc.html and writes project/CVHe.dc.html,
using hebrew_pdf.hebrew() (right to left, Hebrew fonts, Latin runs kept left to right).
Usage: cv_he.py <folder holding project/*.dc.html>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hebrew_pdf
B = hebrew_pdf.B
NB = '&nbsp;&nbsp;'

T = {
 'Yarden Amir': 'ירדן עמיר',
 'Designer · Making &amp; Fabrication Instructor · Craft Researcher': 'מעצב רב תחומי · מדריך מייקינג ופבריקציה · חוקר תהליכי מלאכה',
 'Tel Aviv': 'תל אביב',
 'I design and make handmade objects in a digital way, working in a hybrid space of traditional, industrial, and modern technologies. I observe and research workshop culture, and instruct others in both old and new practices.':
   'אני מעצב ומייצר חפצים בעבודת יד בדרך דיגיטלית, במרחב היברידי של טכנולוגיות מסורתיות, תעשייתיות, ועכשוויות. אני מתבונן בתרבות הסדנה וחוקר אותה, ומדריך אחרים בשיטות עבודה מסורתיות וחדשות כאחד.',
 # 01 experience
 '01' + NB + 'Experience': '01' + NB + 'ניסיון',
 'Workshop Supervisor': 'אחראי סדנה',
 ', digital fabrication centre, Bezalel Academy of Arts and Design': ', מרכז דיגום, בצלאל אקדמיה לאמנות ועיצוב',
 'Plan and teach induction and safety workshops; write guides and work procedures': 'תכנון והעברה של הדרכות הסמכה ובטיחות; כתיבת מדריכים ונהלי עבודה',
 'One-to-one instruction for students from every department, from the digital file to the machine': 'הדרכה אישית לסטודנטים מכל המחלקות, מהקובץ הדיגיטלי ועד המכונה',
 'Built a system for managing the 3D-print queue and led the move to per-print pricing': 'בניתי מערכת לניהול תור ההדפסות בתלת־ממד, והובלתי את המעבר לתמחור לפי הדפסה',
 'Managing procurement and suppliers for equipment and materials': 'ניהול רכש וספקים של ציוד וחומרים',
 'Own practice': 'סטודיו עצמאי',
 ', design and fabrication': ', עיצוב וייצור',
 'Commissions end to end: brief, pricing, planning, making, and delivery': 'הזמנות מקצה לקצה: תדריך, תמחור, תכנון, ייצור, ומסירה',
 'Product design and makerspace consultant': 'יועץ לעיצוב מוצר ולמרחבי מייקרים',
 ', MonkeyMakers': ', %s' % B('MonkeyMakers'),
 'Guest lecturer': 'מרצה אורח',
 ', Sami Shamoon College, Beer Sheva': ', המכללה האקדמית להנדסה סמי שמעון, באר שבע',
 'High-school teacher': 'מורה בתיכון',
 ', Jewish Philosophy': ', מחשבת ישראל',
 'Workshop leader': 'מנחה סדנה',
 'Before': 'קודם לכן',
 ', Ta Tarbut Da Vinci: router table techniques and safety': ', תא תרבות דה וינצ׳י: טכניקות ובטיחות בעבודה עם שולחן כרסום',
 'Fine woodworker, art printer, and framer': 'נגר אומן, מדפיס הדפסי אמנות, וממסגר',
 # 02 teaching
 '02' + NB + 'Teaching & instruction': '02' + NB + 'הוראה והדרכה',
 # 03 education
 '03' + NB + 'Education': '03' + NB + 'השכלה',
 'M.Des Industrial Design': 'תואר שני בעיצוב תעשייתי (%s)' % B('M.Des'),
 ', Bezalel Academy of Arts and Design': ', בצלאל אקדמיה לאמנות ועיצוב',
 'MA History': 'תואר שני בהיסטוריה (%s)' % B('MA'),
 ', Tel Aviv University, with honours': ', אוניברסיטת תל אביב, בהצטיינות',
 'BA Humanities': 'תואר ראשון במדעי הרוח (%s)' % B('BA'),
 'Teaching diploma': 'תעודת הוראה',
 ', Tel Aviv University': ', אוניברסיטת תל אביב',
 # 04 exhibitions
 '04' + NB + 'Exhibitions & research': '04' + NB + 'תערוכות ומחקר',
 'Digitally produced ceramic tiles, Benyamini Contemporary Ceramics Center (group)': 'אריחי קרמיקה בייצור דיגיטלי, בית בנימיני (קבוצתית)',
 'The Craft of Crafting': 'מלאכת המלאכה',
 ': M.Des thesis on glazing ceramics selectively with a laser, Bezalel': ': עבודת מחקר בתואר השני, זיגוג נקודתי של קרמיקה בלייזר, בצלאל',
 'Depreciation': 'פחת',
 'Plates for Democracy': 'צלחות בעד דמוקרטיה', ', pop-up exhibition, with Shira Silverstone': ', תערוכת פופ־אפ, עם שירה סילברסטון',
 ', Jerusalem Design Week, Hansen House (group)': ', שבוע העיצוב ירושלים, בית הנסן (קבוצתית)',
 # 05 skills
 '05' + NB + 'Skills': '05' + NB + 'מיומנויות',
 # skill chips
 'Making': 'מייקינג', 'Workshop': 'סדנה', 'Materials': 'חומרים', 'Software': 'תוכנה', 'Methods': 'שיטות', 'Languages': 'שפות',
 'CNC routing': 'כרסום %s' % B('CNC'), 'Laser cutting (incl. metal)': 'חיתוך בלייזר (כולל מתכת)', 'Waterjet cutting': 'חיתוך בסילון מים',
 '3D printing': 'הדפסת תלת־ממד', 'Arduino': B('Arduino'), 'Raspberry Pi': B('Raspberry Pi'),
 'Woodshop machinery': 'מכונות נגרות', 'Metal shop machinery': 'מכונות מסגרות', 'Ceramic processes': 'תהליכים קרמיים', 'Jigs and tooling': 'ג׳יגים וכלי עבודה',
 'Small-batch production': 'ייצור בסדרות קטנות', 'Maintenance': 'תחזוקה', 'Safety': 'בטיחות',
 'Wood': 'עץ', 'Metal': 'מתכת', 'Ceramics': 'קרמיקה', 'Composites': 'חומרים מרוכבים', 'Sheet materials': 'חומרי לוחות',
 'Rhino 3D': B('Rhino 3D'), 'Grasshopper': B('Grasshopper'), 'VCarve': B('VCarve'), 'Adobe CS': B('Adobe CS'), 'G-code': B('G-code'), 'Claude fluency': 'שליטה ב־%s' % B('Claude'), 'Google Apps Script': B('Google Apps Script'),
 'Practice-based research': 'מחקר מבוסס פרקטיקה', 'Material-led inquiry': 'חקירה בהובלת החומר', 'Exhibition development': 'פיתוח תערוכות',
 'Hebrew, fluent': 'עברית, ברמה שוטפת', 'English, fluent': 'אנגלית, ברמה שוטפת',
 'Portfolio: studioya.github.io': 'תיק עבודות: %s' % B('studioya.github.io'),
}

if __name__ == '__main__':
    root = sys.argv[1]
    hebrew_pdf.T.update(T)
    h = open(os.path.join(root, 'project', 'CV.dc.html')).read()
    # the CV is a portrait page: give its root the right-to-left direction hebrew() gives landscape pages
    h = h.replace('<div style="width: 794px; height: 1123px;', '<div dir="rtl" lang="he" style="width: 794px; height: 1123px;', 1)
    h, miss = hebrew_pdf.hebrew(h, 1)
    # numbers-only text nodes (date ranges, the phone number) are skipped by hebrew(); isolate them left to right here
    import re
    h = re.sub(r'>(\s*)(\d{4}–\d{4}|\+972 [\d-]+)(\s*)<', lambda m: '>' + m.group(1) + B(m.group(2)) + m.group(3) + '<', h)
    open(os.path.join(root, 'project', 'CVHe.dc.html'), 'w').write(h)
    print('CVHe untranslated:', [m for m in miss if 'margin:0' not in m] or 'none')
