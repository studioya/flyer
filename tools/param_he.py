# Hebrew strings for the Parametric objects PDF (make_param_air.py ... he).
# Keys are the English strings exactly as the generator passes them; Latin runs that carry
# punctuation or numbers are isolated left to right with B().
B = lambda s: '<bdi dir="ltr" style="white-space: nowrap">%s</bdi>' % s
GC = B('G-code')

HE = {
 # section labels
 '01A · TERRACOTTA': '%s · טרקוטה' % B('01A'), '01B · TERRACOTTA': '%s · טרקוטה' % B('01B'),
 '02A · WOVEN SEAT': '%s · מושב קלוע' % B('02A'), '02B · WOVEN SEAT': '%s · מושב קלוע' % B('02B'),
 '03A · MASHRABIYA': '%s · משרביה' % B('03A'), '03B · MASHRABIYA': '%s · משרביה' % B('03B'),
 '03C · MASHRABIYA': '%s · משרביה' % B('03C'), '03D · MASHRABIYA': '%s · משרביה' % B('03D'),
 '04A · G-CODE MUDDLER': '%s · מבלבל %s' % (B('04A'), GC), '04B · G-CODE MUDDLER': '%s · מבלבל %s' % (B('04B'), GC),
 '05A · CLAY CANDELABRA': '%s · חנוכיית חימר' % B('05A'), '05B · CLAY CANDELABRA': '%s · חנוכיית חימר' % B('05B'),
 '05C · CLAY CANDELABRA': '%s · חנוכיית חימר' % B('05C'),
 '06A · MOIRÉ LAMPSHADE': '%s · אהיל מוארה' % B('06A'), '06B · MOIRÉ LAMPSHADE': '%s · אהיל מוארה' % B('06B'),
 '06C · MOIRÉ LAMPSHADE': '%s · אהיל מוארה' % B('06C'),

 # 02 terracotta
 'A gradient planned in code, etched pot by pot': 'מעבר גוונים שתוכנן בקוד, נצרב עציץ אחר עציץ',
 'A rectangular grid loses more cells on each planter, so the column darkens toward its base.':
   'בכל עציץ נעלמים עוד קווים מרשת מלבנית, ולכן העמוד מתכהה לכיוון הבסיס.',
 'random gradient etch.gh → Rhino → laser': '%s ← %s ← לייזר' % (B('random gradient etch.gh'), 'Rhino'),
 'Tall column of stacked terracotta planters, etched darker toward the base': 'עמוד גבוה של עציצי טרקוטה מוערמים, צרובים כהה יותר לכיוון הבסיס',
 '<b><i>The column</i></b>, MDes final exhibition (2023; terracotta)': '<b><i>העמוד</i></b>, תערוכת הגמר של התואר השני (2023; טרקוטה)',
 'Photo: Dor Kedmi': 'צילום: דור קדמי',
 'Close-up of the etched terracotta planters': 'מבט מקרוב על עציצי הטרקוטה הצרובים',
 'Etched, up close': 'צרוב, מקרוב',
 # 03 terracotta process
 'From a first draft to a script': 'מטיוטה ראשונה לסקריפט',
 'First draft: dense to sparse': 'טיוטה ראשונה: מצפוף לדליל', 'The column, drawn': 'העמוד, משורטט',
 'Random Reduce: each planter loses more cells than the one below': '%s: כל עציץ מאבד יותר קווים מזה שמתחתיו' % B('Random Reduce'),
 'Fitted to the tapered planter in Rhino': 'הותאם לעציץ הטרפזי ב־Rhino',
 'The etch pattern in steps, from dense to sparse, as Random Reduce removes more cells': 'דוגמת הצריבה בשלבים, מצפוף לדליל, ככל ש־Random Reduce מסיר עוד קווים',
 '03 Random Reduce': '03 %s' % B('Random Reduce'),
 'Early pencil sketch of the gradient, dense to sparse': 'סקיצת עיפרון מוקדמת של מעבר הגוונים, מצפוף לדליל',
 '01 First draft': '01 טיוטה ראשונה',
 'Concept drawing of the stacked planter column': 'שרטוט קונספט של עמוד העציצים',
 'Rhino screenshot of the pattern fitted to the tapered planter': 'צילום מסך מ־Rhino של הדוגמה מותאמת לעציץ הטרפזי',
 '04 Fitted in Rhino': '04 הותאם ב־Rhino',
 # 04 woven seat
 'A weave drawn in code, imperfect on purpose': 'אריגה שצוירה בקוד, לא מושלמת בכוונה',
 'Warp and weft strips run over and under, then every crossing drifts slightly off true “to mimic the handmade”. A vector shape tells the weave where to skip, so the word HANDMADE reads clearly across the surface.':
   'רצועות שתי וערב עוברות מעל ומתחת, וכל הצטלבות זזה מעט מהמקום המדויק, על מנת לחקות עבודת יד. צורה וקטורית מסמנת לאריגה איפה לדלג, וכך המילה HANDMADE קריאה בבירור על פני המשטח.',
 'weave pattern v2.gh': B('weave pattern v2.gh'),
 'Render of the weave as a relief in pine, the word HANDMADE woven into the pattern': 'הדמיה של האריגה כתבליט באורן, המילה HANDMADE ארוגה בדוגמה',
 'Render: the word HANDMADE woven into the pattern': 'הדמיה: המילה HANDMADE ארוגה בדוגמה',
 # 05 woven seat process
 'Four steps from a grid to a woven word': 'ארבעה שלבים: מרשת למילה ארוגה',
 'Warp and weft strips, laid flat': 'רצועות שתי וערב, פרושות', 'Over / under': 'מעל / מתחת',
 'Random deviation on every crossing': 'סטייה אקראית בכל הצטלבות',
 'Inside a letter, the weft runs over every warp, so the letter shows as a skip': 'בתוך אות, הערב עובר מעל כל חוטי השתי, ולכן האות נראית כדילוג',
 '01 Strips, laid flat': '01 רצועות, פרושות', '02 Over / under': '02 מעל / מתחת', '03 Random deviation': '03 סטייה אקראית',
 '04 Skip inside a letter: H': '04 דילוג בתוך אות: H',
 'The strips woven over and under': 'הרצועות ארוגות מעל ומתחת', 'The weave with a random deviation on each crossing': 'האריגה עם סטייה אקראית בכל הצטלבות',
 'The weave skipping inside the letter H: within the dashed outline the weft runs over every warp': 'האריגה מדלגת בתוך האות H: בתוך קו המתאר המקווקו הערב עובר מעל כל חוטי השתי',
 # 06 mashrabiya brief
 'Instructing AI how to design, from one photograph': 'ללמד AI לעצב, מתצלום אחד',
 'One photograph of a carved window from an 8th-century palace was the whole brief. I looked, compared against the photo, and named what was wrong; the AI rewrote the Python geometry and sent back a new drawing to judge. Eight rounds turned a generic star grid into the museum’s rosette, then into framed panels that read as one continuous screen.':
   'תצלום אחד של חלון מגולף מארמון מהמאה השמינית היה כל התדריך. הסתכלתי, השוויתי לתצלום ואמרתי מה לא נכון; ה־AI כתב מחדש את הגאומטריה ב־Python ושלח לי שרטוט חדש לבדיקה. בשמונה סבבים רשת כוכבים גנרית הפכה לרוזטה של המוזיאון, ואחר כך ללוחות ממוסגרים שנראים כמחיצה רציפה אחת.',
 'Museum for Islamic Art, Jerusalem · Sept–Nov 2026 · Python (shapely + ezdxf) → DXF → CNC':
   'המוזיאון לאמנות האסלאם, ירושלים · %s · %s ← DXF ← CNC' % (B('ספטמבר–נובמבר 2026'), B('Python (shapely + ezdxf)')),
 'Carved stucco window grille from Hisham’s Palace in a museum display': 'סבכת חלון מגולפת בטיח מארמון הישאם, בתצוגה במוזיאון',
 '<b><i>The brief</i></b>: carved stucco grille, Khirbat al-Mafjar (8th century), Rockefeller Museum': '<b><i>התדריך</i></b>: סבכה מגולפת בטיח, ח׳רבת אל־מפג׳ר (המאה השמינית), מוזיאון רוקפלר',
 # 07 mashrabiya rounds
 'One note, one new drawing, five times': 'הערה אחת, שרטוט חדש אחד, חמש פעמים',
 'THE SPLIT': 'חלוקת העבודה',
 'The eye stayed mine: every decision was made by looking at a render against the photo. The AI did the maths: symmetry, offsets, spacing, and the DXF the CNC shop could cut.':
   'העין נשארה שלי: כל החלטה התקבלה מתוך השוואה בין ההדמיה לתצלום. ה־AI עשה את המתמטיקה: סימטריה, היסטים, מרווחים, וקובץ DXF שבית המלאכה יכול היה לחתוך ב־CNC.',
 '<b>01</b> Missed: the underlying symmetry.<br>I asked it to rebuild the pattern from that symmetry instead of tracing it.<br>→ a six-fold hexagonal grid, every crossing checked for CNC':
   '<b>01</b> פספס: את הסימטריה שבבסיס.<br>ביקשתי לבנות את הדוגמה מחדש מתוך הסימטריה, ולא להעתיק אותה.<br>← רשת משושה בסימטריה שישית, כל הצטלבות נבדקה ל־CNC',
 '<b>02</b> Missed: each star sits inside a circle.<br>I asked it to centre a circle on every star.':
   '<b>02</b> פספס: כל כוכב יושב בתוך עיגול.<br>ביקשתי למרכז עיגול על כל כוכב.',
 '<b>03</b> Missed: the arms are convex, which makes the star read as a flower.<br>I asked it to bow each side out 10% into a petal.':
   '<b>03</b> פספס: הזרועות קמורות, וזה מה שהופך את הכוכב לפרח.<br>ביקשתי לקמר כל צלע ב־%s החוצה, לצורת עלה כותרת.' % B('10%'),
 '<b>04</b> Missed: the rosette.<br>I marked it in red and asked for more curvature and a sharper tip.<br>→ ogee lobes; the stars are the gaps':
   '<b>04</b> פספס: את הרוזטה.<br>סימנתי אותה באדום וביקשתי יותר קימור וחוד חד יותר.<br>← אונות בצורת קשת אוֹגי; הכוכבים הם הרווחים',
 '<b>05</b> Missed: each panel’s axis falls midway between two star columns.<br>I asked it to shift the field onto that axis.<br>→ 180° rotational symmetry':
   '<b>05</b> פספס: הציר של כל לוח נופל באמצע בין שני טורי כוכבים.<br>ביקשתי להזיז את השדה אל הציר הזה.<br>← סימטריית סיבוב של %s' % B('180°'),
 'Stage %d of the lattice motif': 'שלב %d של מוטיב הסבכה',
 # 08 mashrabiya fabrication
 'Cut as framed panels, read as one screen': 'נחתך ללוחות ממוסגרים, נראה כמחיצה אחת',
 'The screen was taller than any sheet, so it was divided into framed panels cut from one continuous field, with the seams on solid strips':
   'המחיצה הייתה גבוהה מכל לוח חומר, ולכן חולקה ללוחות ממוסגרים שנחתכו משדה רציף אחד, והתפרים נופלים על רצועות אטומות',
 'At first every panel showed its stars the same way, so the seams broke the pattern. Each panel is three and a half pattern repeats tall (one repeat is 315.71mm), so flipping every other panel lines the stars up across the seams, and the screen reads as one field':
   'בהתחלה כל לוח הראה את הכוכבים שלו באותו כיוון, והתפרים שברו את הדוגמה. כל לוח גבוה שלוש וחצי חזרות של הדוגמה (חזרה אחת היא %s), ולכן היפוך של כל לוח שני מיישר את הכוכבים משני צדי התפר, והמחיצה נראית כשדה אחד' % B('315.71mm'),
 'Three joint positions scored side by side; I chose 20mm joints to match the reveal':
   'שלוש אפשרויות למיקום החיבור נבחנו זו לצד זו; בחרתי חיבורים של %s, כדי שיתאימו לשקע' % B('20mm'),
 '19mm white PVC, CNC · installed 1 Nov 2026': '%s לבן, CNC · הותקן ב־%s' % (B('19mm PVC'), B('1.11.2026')),
 'Final cutting file: five panels stacked in a tall niche': 'קובץ החיתוך הסופי: חמישה לוחות זה על זה בגומחה גבוהה',
 'Stack of freshly cut white PVC lattice panels': 'ערימת לוחות סבכה מ־PVC לבן, רגע אחרי החיתוך',
 'Close-up of the joint between two panels, the pattern continuing across': 'מבט מקרוב על החיבור בין שני לוחות, והדוגמה ממשיכה דרכו ברצף',
 '<b>06–07</b> DXF': '<b>%s</b> DXF' % B('06–07'), 'Cut, 18 Oct': 'נחתך, %s' % B('18.10'),
 '<b>08</b> Joint: strip · reveal · strip, 20mm each': '<b>08</b> חיבור: רצועה · שקע · רצועה, %s כל אחד' % B('20mm'),
 # 09 installed
 'Installed': 'מותקן',
 'Museum for Islamic Art, Jerusalem. The screens fill the gallery’s window niches, from the floor to the balcony.':
   'המוזיאון לאמנות האסלאם, ירושלים. המחיצות ממלאות את גומחות החלונות של האולם, מהרצפה ועד הגלריה העליונה.',
 '1 Nov 2026': B('1.11.2026'),
 'View down the gallery from above, lattice screens along the upper wall': 'מבט מלמעלה אל האולם, מחיצות סבכה לאורך הקיר העליון',
 'Balcony, 17 Nov': 'הגלריה העליונה, %s' % B('17.11'),
 'Gallery wall with tall white lattice screens filling the window niches': 'קיר האולם עם מחיצות סבכה לבנות וגבוהות שממלאות את גומחות החלונות',
 'Installed, 1 Nov': 'מותקן, %s' % B('1.11'),
 'Full-height white lattice screen beside the blue Infinity wall': 'מחיצת סבכה לבנה לכל הגובה, ליד הקיר הכחול של Infinity',
 'Beside the Infinity wall, 17 Nov': 'ליד קיר Infinity, %s' % B('17.11'),
 # 10 muddler
 'Rewriting G-code until a bowl becomes a nest': 'לשכתב %s עד שקערה הופכת לקן' % GC,
 'A Grasshopper script I wrote, with no AI involved, reads the G-code, shifts the X and Y of each G1 move by a variable amount, and jitters the print order within each layer. The printer follows the new file faithfully, and a clean bowl comes out as a nest.':
   'סקריפט Grasshopper שכתבתי, בלי AI, קורא את ה־%s, מזיז את ה־X וה־Y של כל תנועת G1 בשיעור משתנה, ומערבב את סדר ההדפסה בתוך כל שכבה. המדפסת מבצעת את הקובץ החדש בנאמנות, וקערה נקייה יוצאת ממנה כקן.' % GC,
 'corrupt gcode / gcode_gh · 2022': '%s · 2022' % B('corrupt gcode / gcode_gh'),
 'Two white 3D-printed bowls on dark felt: a clean bowl with smooth rings, and its muddled twin, tangled like a nest': 'שתי קערות לבנות בהדפסת תלת־ממד על לבד כהה: קערה נקייה עם טבעות חלקות, ותאומתה המבולבלת, סבוכה כמו קן',
 '<b><i>G-code muddler</i></b> (2022; 3D printed) · the clean bowl and the same file, muddled': '<b><i>מבלבל %s</i></b> (2022; הדפסת תלת־ממד) · הקערה הנקייה, ואותו קובץ אחרי הבלבול' % GC,
 # 11 muddler process
 'Same lines, shifted and reordered': 'אותן שורות, נקודות זזות ובסדר אחר',
 'Toolpath of one layer': 'מסלול הכלי של שכבה אחת', 'The toolpath with shifted coordinates': 'מסלול הכלי עם קואורדינטות מוזזות',
 'The toolpath with jittered print order': 'מסלול הכלי עם סדר הדפסה מעורבב', 'Simulated print before: a clean bowl': 'הדמיית הדפסה לפני: קערה נקייה',
 'Simulated print after: the nest': 'הדמיית הדפסה אחרי: הקן',
 '01 Toolpath, one layer': '01 מסלול הכלי, שכבה אחת', '02 Shift coordinates': '02 הזזת קואורדינטות', '03 Jitter print order': '03 ערבוב סדר ההדפסה',
 '04 Before: clean bowl': '04 לפני: קערה נקייה', '05 After: the nest': '05 אחרי: הקן',
 'ORIGINAL · LAYER 30': 'מקור · שכבה 30', 'MUDDLED · SAME LINES, SHIFTED + REORDERED': 'מבולבל · אותן שורות, נקודות זזות ובסדר אחר',
 'Red pencil: the lines that moved · illustrative, from the same simulation as the drawings': 'עיפרון אדום: השורות שזזו · להמחשה, מאותה הדמיה שממנה נלקחו השרטוטים',
 # 12 candelabra
 'A coral in clay, printed line by line': 'אלמוג מחימר',
 'I designed this candelabra parametrically in Grasshopper: nine branching tubes meant to evoke coral. It was printed in clay on our workshop’s 3D Potterbot 10 XL, from G-code made by a slicer built to my method, and then fired.':
   'עיצבתי את החנוכייה באופן פרמטרי ב־Grasshopper: תשעה צינורות מסתעפים שנועדו להזכיר אלמוג. היא הודפסה בחימר במדפסת %s של הסדנה, מ־%s שהפיק סלייסר שנבנה לפי השיטה שלי, ואחר כך נשרפה.' % (B('3D Potterbot 10 XL'), GC),
 'Grasshopper → Python slicer → G-code → 3D Potterbot 10 XL · Bezalel, Nov 2026': '%s ← %s ← %s ← Grasshopper · בצלאל, %s' % (B('3D Potterbot 10 XL'), GC, 'סלייסר ב־Python', B('11.2026')),
 'The fired clay candelabra on a plain backdrop: nine coral-like tubes branching from one rounded body': 'חנוכיית החימר אחרי השריפה, על רקע חלק: תשעה צינורות דמויי אלמוג מסתעפים מגוף מעוגל אחד',
 '<b><i>Clay candelabra</i></b> (2026; fired clay, 3D printed)': '<b><i>חנוכיית חימר</i></b> (2026; חימר שרוף, הדפסת תלת־ממד)',
 'The candelabra on a black dish, a yellow and a red candle burning in two of its tubes': 'החנוכייה על צלחת שחורה, נר צהוב ונר אדום דולקים בשניים מהצינורות',
 'In use': 'בשימוש',
 # 13 candelabra tests
 'Cura left strings. Test prints set the numbers.': 'ב־Cura נשארו חוטים. הדפסות ניסוי קבעו את הפרמטרים.',
 'A ram pushes clay that compresses and answers late, so the Cura print strung and blobbed between the tubes':
   'בוכנה דוחפת חימר שנדחס ומגיב באיחור, ולכן ההדפסה מ־Cura השאירה חוטים וגושים בין&nbsp;הצינורות',
 'A 5x5 first-layer matrix (Z1.5–3.5mm × 90–150% clay) set the first layer at Z3.5mm':
   'מטריצת שכבה ראשונה של %s (%s) קבעה שהשכבה הראשונה תהיה ב־%s' % (B('5x5'), B('Z1.5–3.5mm × 90–150%'), B('Z3.5mm')),
 'Four pairs of cylinders tested retraction at 1500, 2000, 3000, and 4000 units; 2500 sits between the two best outcomes':
   'בארבעה זוגות גלילים נבדקה נסיגה של 1500, 2000, 3000, ו־4000 יחידות; 2500 נמצא בין שתי התוצאות הטובות ביותר',
 'A double-wall ring in flow bands of 100, 92, 85, and 78%: 100% squashed, 78% delaminated, so 88%':
   'טבעת בדופן כפולה ברצועות זרימה של 100, 92, 85, ו־%s: %s נמעך, %s התפרק לשכבות, ולכן %s' % (B('78%'), B('100%'), B('78%'), B('88%')),
 'The first clay print sliced in Cura, strung with loose clay between the tubes': 'הדפסת החימר הראשונה, שהוכנה ב־Cura, עם חוטי חימר רופפים בין הצינורות',
 'Twenty-five spiral first-layer pads on the print plate, five heights by five clay amounts': 'עשרים וחמש רפידות ספירליות של שכבה ראשונה על משטח ההדפסה, חמישה גבהים על חמש כמויות חימר',
 'Double-wall clay ring beside a steel ruler, the lower-flow bands delaminated': 'טבעת חימר בדופן כפולה ליד סרגל פלדה, הרצועות בזרימה נמוכה התפרקו לשכבות',
 'The Cura attempt': 'הניסיון ב־Cura', 'First-layer matrix': 'מטריצת שכבה ראשונה', 'Flow bands': 'רצועות זרימה',
 # 14 candelabra slicer
 'My method, Claude’s code': 'השיטה שלי,<br><span style="white-space: nowrap">הקוד של Claude</span>',
 'Claude wrote the slicer, and I told it how. Claude is not a design or a fabrication expert, so the method came from me: one continuous line per layer, hidden corbels under the crotches, retracting while still wiping along the wall, and a test print behind every number.':
   'את הסלייסר כתב Claude, ואני אמרתי לו איך. הוא אינו מומחה לעיצוב או לייצור, ולכן השיטה באה ממני: קו רציף אחד לכל שכבה, זיזים נסתרים מתחת להסתעפויות, נסיגה תוך כדי ניגוב לאורך הדופן, והדפסת ניסוי מאחורי כל מספר.',
 'Section drawn from the G-code: walls in ink, support cylinders as open beads, hatched corbels at the crotches': 'חתך ששורטט מתוך ה־%s: דפנות בדיו, גלילי תמיכה כחרוזים פתוחים, זיזים מקווקווים בהסתעפויות' % GC,
 'Section through the G-code: support cylinders and hatched corbels': 'חתך דרך ה־%s: גלילי תמיכה וזיזים מקווקווים' % GC,
 'Layer 30 from above: double outer wall with fuzzy skin, support cylinders, and corbels joined into one line': 'שכבה 30 מלמעלה: דופן חיצונית כפולה עם מעטפת מחוספסת, גלילי תמיכה, וזיזים שמחוברים לקו אחד',
 'Layer 30, one continuous line · 2.5mm lines, 1.8mm layers, 88% flow': 'שכבה 30, קו רציף אחד · קווים של %s, שכבות של %s, זרימה של %s' % (B('2.5mm'), B('1.8mm'), B('88%')),
 # 15 moire
 'A moiré you turn by hand': 'מוארה (%s) שמסובבים ביד' % B('moiré'),
 'Two printed cylinders sit one inside the other. The inner one is clear PLA with coloured stripes on its inside face; the outer one has fine ribs on its outside. Turn the outer cylinder and the two sets of lines interfere, so a moiré moves through the light.':
   'שני גלילים מודפסים, אחד בתוך השני. הפנימי מ־PLA שקוף עם פסים צבעוניים בצדו הפנימי; לחיצוני צלעות דקות בצדו החיצוני. מסובבים את הגליל החיצוני, ושתי מערכות הקווים יוצרות יחד מוארה שנע באור.',
 'In development · Snapmaker U1, four heads · Python → G-code, no slicer · Nov 2026': 'בפיתוח · %s, ארבעה ראשים · Python ← %s, בלי סלייסר · %s' % (B('Snapmaker U1'), GC, B('11.2026')),
 'A printed test arc held against a lit lamp, its diagonal stripes glowing through the clear wall': 'קשת ניסוי מודפסת מוחזקת מול מנורה דולקת, הפסים האלכסוניים זוהרים דרך הדופן השקופה',
 '<b><i>Moiré lampshade, test arc</i></b> (2026; PLA) · against a lamp': '<b><i>אהיל מוארה, קשת ניסוי</i></b> (2026; PLA) · מול מנורה',
 # 16 moire pattern
 'Two patterns from one seed': 'שתי דוגמאות מגרעין&nbsp;אחד',
 'Claude wrote the generator per my instructions: both patterns drawn from one seed and written straight to G-code, the filament swapped inside each layer, and every stripe end softened into a ramp that never overlaps its neighbour.':
   'את המחולל כתב Claude לפי ההנחיות שלי: שתי הדוגמאות נגזרות מגרעין אחד ונכתבות ישר ל־%s, הפילמנט מתחלף בתוך כל שכבה, וכל קצה פס מתרכך לשיפוע שאף פעם לא חופף לשכן שלו.' % GC,
 'Three panels: the inner stripes, the outer ribs, and both nested, where the moiré appears': 'שלושה לוחות: הפסים הפנימיים, הצלעות החיצוניות, ושניהם זה בתוך זה, שם מופיע המוארה',
 'Inner stripes (64 lines at −23°), outer ribs (59 at −31°), and both nested: the moiré · seed 1340':
   'פסים פנימיים (64 קווים ב־%s), צלעות חיצוניות (59 ב־%s), ושניהם זה בתוך זה: המוארה · גרעין 1340' % (B('−23°'), B('−31°')),
 # 17 moire ramps
 'Ramps that drift, by rule': 'שיפועים שנודדים, לפי&nbsp;כלל',
 'Each stripe and rib is up to three lines deep. At its end every line stops a little short of the one beneath, so the end steps down as a ramp':
   'כל פס וכל צלע בעומק של עד שלושה קווים. בקצה, כל קו נעצר מעט לפני הקו שמתחתיו, וכך הקצה יורד במדרגות כמו שיפוע',
 'The first test rings used fixed 45° ends, one line width shorter per line. They read as hard steps':
   'בטבעות הניסוי הראשונות הקצוות היו בזווית קבועה של %s: כל קו קצר מקודמו ברוחב קו אחד. התוצאה נראתה כמו מדרגות חדות' % B('45°'),
 'So I coded the variance, with Claude: each ramp’s length follows smooth seeded noise, 0.8–2.8mm, swinging about every 22mm of height and changing at most 0.1mm per layer':
   'אז קודדתי את השונות, יחד עם Claude: אורך כל שיפוע נקבע לפי רעש חלק שנגזר מגרעין, בטווח %s, משתנה בערך כל %s לגובה, ולכל היותר ב־%s בין שכבה לשכבה' % (B('0.8–2.8mm'), B('22mm'), B('0.1mm')),
 'One rule keeps neighbours apart: two ramps facing each other across a gap may meet at the skin, never overlap. Where they would, both shorten by the same factor. Across the shade that touches 6.2% of the stripe gaps and 0.6% of the rib gaps':
   'כלל אחד מרחיק בין שכנים: שני שיפועים שפונים זה לזה משני צדי רווח יכולים להיפגש במעטפת, אבל אף פעם לא לחפוף. במקום שבו היו חופפים, שניהם מתקצרים באותו יחס. בכל האהיל זה קורה ב־%s מהרווחים בין הפסים וב־%s מהרווחים בין הצלעות' % (B('6.2%'), B('0.6%')),
 'One layer of the outer part from above: the first tests’ 45° rib ends against the soft ramps, with the no-overlap rule worked through': 'שכבה אחת של החלק החיצוני מלמעלה: קצוות הצלעות של %s מהניסויים הראשונים מול השיפועים הרכים, אחרי הפעלת כלל אי־החפיפה' % B('45°'),
 'One layer from above: fixed 45° ends, then soft ramps and the rule': 'שכבה אחת מלמעלה: קצוות קבועים של %s, ואחר כך שיפועים רכים והכלל' % B('45°'),
 'before: fixed 45° ends': 'לפני: קצוות קבועים של \u200e45°\u200e', 'after: ramps that drift': 'אחרי: שיפועים שנודדים',
 '30 × 28mm, seen from outside · inner, middle, outer line': '\u202a30 × 28mm\u202c, מבט מבחוץ · קו פנימי, אמצעי, חיצוני',  # plain text: it is drawn inside an SVG, where <bdi> does not work
 'The total effect, before and after · illustrative, drawn to the generator’s dimensions, range, and drift': 'האפקט הכולל, לפני ואחרי · להמחשה, משורטט לפי המידות, הטווח, והנדידה של המחולל',
 # footer
 'yardenamir.com': 'yardenamir.com',
}

# cover page (Parametric01), translated node by node by hebrew_pdf.hebrew()
COVER = {
 'PORTFOLIO 02 / 03 · PARAMETRIC OBJECTS': 'תיק עבודות %s · חפצים פרמטריים' % B('02 / 03'),
 'Grasshopper and Python scripts that encode pattern, randomness, and meaning into made things, shown step by step.':
   'סקריפטים ב־Grasshopper וב־Python שמקודדים דפוס, אקראיות, ומשמעות בחפצים, שלב אחר שלב.',
 'Terracotta etch': 'צריבה בטרקוטה', 'Woven seat': 'מושב קלוע', 'Mashrabiya screens · museum commission': 'מחיצות משרביה · הזמנה של מוזיאון',
 'G-code muddler': 'מבלבל %s' % GC, 'Clay candelabra': 'חנוכיית חימר', 'Moiré lampshade · in development': 'אהיל מוארה · בפיתוח',
 'Yarden Amir': 'ירדן עמיר', 'YARDEN AMIR': 'ירדן עמיר', 'PARAMETRIC OBJECTS': 'חפצים פרמטריים',
 'Rhino&nbsp;·': 'Rhino&nbsp;·', 'Grasshopper&nbsp;·': 'Grasshopper&nbsp;·', 'Python&nbsp;·': 'Python&nbsp;·', 'CNC&nbsp;·': 'CNC&nbsp;·',
 'laser&nbsp;·': 'לייזר&nbsp;·', '3D print&nbsp;·': 'הדפסת תלת־ממד&nbsp;·', '2021–now': '%s–היום' % B('2021'),
 'Terracotta dish': 'צלחת טרקוטה', '(2023; laser-etched terracotta)': '(2023; טרקוטה צרובה בלייזר)',
 'Terracotta dish covered in a laser-etched black pixel pattern': 'צלחת טרקוטה מכוסה בדוגמת פיקסלים שחורה צרובה בלייזר',
 'studio@yardenamir.com · +972 52-425-1299 · @yardenamirstudio': 'studio@yardenamir.com · %s · @yardenamirstudio' % B('+972 52-425-1299'),
}
