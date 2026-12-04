#!/usr/bin/env python3
"""Build phone-format versions of the portfolio PDFs from the canvas page sources.

Each landscape page is reflowed into one column on a 9:16 page: grids collapse to one
column (image galleries to two), images go full width at their natural shape, small
type is bumped up, running page numbers are dropped. Chrome paginates the result.
"""
import glob, os, re, subprocess, sys
NO_ORPHANS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'no-orphans.js')).read().replace("'#app *'", "'section.pg *'").replace(',#dock,#warn', '')
WRAP = 'section.pg :is(p,li,div,span,figcaption,td){text-wrap:pretty}section.pg :is(h1,h2,h3){text-wrap:balance}'

S = '/tmp/claude-0/-home-user/de665114-9855-5d3e-a296-c68bfd085cac/scratchpad/'
SRC = os.environ.get('PDF_SRC', S + 'flyer/project/')
OUT = S + 'pdfm/out/'
os.makedirs(OUT, exist_ok=True)
DOCS = {
    'lasers-ceramics': ['Ceramics%02d' % i for i in range(1, 11)],
    'lasers-ceramics-he': ['CeramicsHe%02d' % i for i in range(1, 11)],
    'parametric-objects': ['Parametric%02d' % i for i in range(1, 18)],
    'parametric-objects-he': ['ParametricHe%02d' % i for i in range(1, 18)],
    'aumbry-2.0': ['Aumbry%02d' % i for i in (1, 2, 3, 4, 6)],
    'aumbry-2.0-he': ['AumbryHe%02d' % i for i in (1, 2, 3, 4, 6)],
    'cv-yarden-amir': ['CV'],
    'cv-yarden-amir-he': ['CVHe'],
}
blob = {os.path.basename(p).split('.')[0]: p for p in glob.glob(S + 'pdfm/blob_m/*')}

MOBILE_TEXT = {
    # Aumbry 2.0, page 4: on a phone each pair sits side by side, not one above the other
    'Original (top) → Aumbry 2.0 (below)': 'Original (left) → Aumbry 2.0 (right)',
    'המקור (למעלה) ← <bdi dir="ltr" style="white-space: nowrap">Aumbry 2.0</bdi> (למטה)': 'המקור (מימין) ← <bdi dir="ltr" style="white-space: nowrap">Aumbry 2.0</bdi> (משמאל)',
    # Lasers × ceramics, page 5: the swatch note is left out on a phone
    '<span>Swatches sampled from the photographed tiles</span>': '',
    '<span>הגוונים נדגמו מתצלומי האריחים</span>': '',
}
MOBILE_IMG = {
    '1fa3f7ef0c483bb716756dc57f8fa72c': '83575124f2d7549ad99cb325274e02ca',  # slicer section, English
    '772fefe59e3633d666826fd83cd0993c': '508354e77a923caf5f1e5fea41106148',  # layer 30, English
    'd8b03eed48b53c02ef448fef1f2d82c4': '8a119df4d7d6d4c59f292cab8879624b',  # slicer section, Hebrew
    'ac692f2881a26966fbc8c5c664ed60ee': '2cd3d875a08c431fead9d41f90ce0141',  # layer 30, Hebrew
    'd9dd9684a5a663d592995da3fcaa23d5': '5e3ee590387f754a500bae98be0412b8',  # moire panels, stacked
}
PW, PH = 420, 747          # CSS px; 9:16
CSS = """
@page { margin: 0; }
html, body { margin: 0; background: #FFFFFF; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
section.pg { padding: 30px 22px 34px; }
section.pg > div { width: auto !important; height: auto !important; min-height: 0 !important; padding: 0 !important;
  display: flex !important; flex-direction: column !important; gap: 20px !important; background: transparent !important; }
section.pg table { table-layout: auto !important; width: 100% !important; max-width: 100% !important; }
section.pg th { font-size: 9px !important; letter-spacing: 0 !important; }
section.pg td { white-space: nowrap; }
section.pg img { width: 100%% !important; height: auto !important; max-height: 540px; object-fit: cover; }
section.pg svg { max-width: 100% !important; height: auto !important; }
section.pg figure { max-width: 100% !important; min-width: 0 !important; }
section.pg figure, section.pg img, section.pg tr, section.pg li { break-inside: avoid; }
section.pg h1, section.pg h2 { break-after: avoid; }
section.pg table { font-size: 10px !important; }
section.pg th { white-space: normal !important; vertical-align: bottom; }
section.pg td, section.pg th { padding-left: 4px !important; padding-right: 4px !important; }
section.pg a { color: #262422; text-underline-offset: 2px; }
/* a column whose parts the desktop page spreads apart (space-between) keeps some room between them on a phone */
section.pg > div [style*="flex-direction: column; justify-content: space-between"] { gap: 28px !important; }
/* a picture narrower than the column (a plate, a cup) sits in the middle of it, not against one edge */
section.pg img[style*="display: block"] { margin-left: auto !important; margin-right: auto !important; }
/* pictures side by side in fixed boxes (contain) start at the top of their box, so their tops line up */
section.pg figure img[style*="object-fit: contain"] { object-position: 50% 0 !important; }
/* the first pencil sketch (Parametric objects, page 3) has a blank band over the top 7% of the scan: cropped off, so the
   drawing starts level with the drawings beside it */
section.pg figure img[src*="0d00e96f1a56ef21ea175dca0c845d02"] { aspect-ratio: 478 / 926; object-fit: cover !important; object-position: 50% 100% !important; }
/* Parametric objects, page 8: the tall DXF and the photo of the cut sheets share one line at the same height
   (their proportions, 141:1000 and 563:1000, fill 376px with a 20px gap at 504px tall); the joint close-up sits centred below */
section.pg figure:has(img[src*="b0d059bf0cb489b537117a937f7b8b3c"]) { width: 71px !important; }
section.pg img[src*="b0d059bf0cb489b537117a937f7b8b3c"] { width: 71px !important; height: 504px !important; }
section.pg figure:has(img[src*="74497b74491d143ea155761bbb13ca66"]) { width: 282px !important; }
section.pg img[src*="74497b74491d143ea155761bbb13ca66"] { width: 282px !important; height: 500px !important; }
/* the photo as tall as the panel border drawn in the DXF (500px; the border sits 2px inside the 504px image), a 10px gap, the two centred on each other and on the line */
section.pg div:has(> figure > img[src*="b0d059bf0cb489b537117a937f7b8b3c"]) { column-gap: 10px !important; justify-content: center !important; align-items: center !important; }
section.pg figure:has(img[src*="1a13b58771446b62f5eafb3862beb4e4"]) { margin-left: auto !important; margin-right: auto !important; }
/* Parametric objects, page 9 (installed): on a phone the text runs the full column from its start, the pictures sit
   centred below it, and the third picture (the screen beside the Infinity wall) is left out */
section.pg div[style*="justify-content: center; align-items: center; gap: 24px"]:has(img[src*="91f6e09dfa291dba0c72ede27fdca785"]) { flex-direction: column !important; align-items: stretch !important; gap: 28px !important; }
section.pg div[style*="justify-content: center; align-items: center; gap: 24px"]:has(img[src*="91f6e09dfa291dba0c72ede27fdca785"]) > div:first-child { width: auto !important; }
section.pg div[style*="justify-content: center; align-items: center; gap: 24px"]:has(img[src*="91f6e09dfa291dba0c72ede27fdca785"]) > div:last-child { justify-content: center !important; }
section.pg div[style*="justify-content: center; align-items: center; gap: 24px"]:has(img[src*="91f6e09dfa291dba0c72ede27fdca785"]) > div:last-child > div { align-items: center !important; }
section.pg figure:has(img[src*="8441d5b93624847715058d8b4dc0ba3a"]) { display: none !important; }
/* the stacked moire panels (page 16) are taller than the 540px cap on phone pictures: shown at full width */
section.pg img[src*="5e3ee590387f754a500bae98be0412b8"] { max-height: none !important; }
/* Parametric objects, page 3: the four drawn columns (the sketch's two, the stacked column, the Rhino screen) sit 40px apart
   (10% tighter than the 44px gap inside the sketch), the three pictures centred on the line */
section.pg figure:has(img[src*="77ce168cfef3e96504405bf90be10f60"]) { margin-inline-start: 5px !important; }
section.pg figure:has(img[src*="84522606cda3307b54ef78f845beb06d"]) { margin-inline-start: 11px !important; }
section.pg div:has(> figure > img[src*="0d00e96f1a56ef21ea175dca0c845d02"]) { justify-content: center !important; }
/* Aumbry 2.0, page 4: each feature shows its pair side by side, the original on the left (right in Hebrew) and
   Aumbry 2.0 beside it, captions under each; the down arrow between them goes */
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) { display: grid !important; grid-template-columns: 1fr 1fr; column-gap: 12px; row-gap: 6px; align-items: start; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(1) { grid-column: 1 / -1 !important; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(2) { grid-column: 1 !important; grid-row: 2; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(3) { grid-column: 1 !important; grid-row: 3; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(4) { display: none !important; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(5) { grid-column: 2 !important; grid-row: 2; }
/* the render beside each photo is recropped to the photo's 3:2, so the two are the same height */
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(5) img { aspect-ratio: 3 / 2 !important; object-fit: cover !important; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(6) { grid-column: 2 !important; grid-row: 3; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(7) { grid-column: 1 / -1 !important; grid-row: 4; }
section.pg div[style*="gap: 18px; align-items: start"] > div:has(> div > img) > :nth-child(n+8) { grid-column: 1 / -1 !important; }
/* the phone number never breaks, and reads left to right in Hebrew too */
section.pg a[href*="wa.me"] { white-space: nowrap; unicode-bidi: isolate; direction: ltr; }
/* a text column's 40px side padding kept it clear of the picture beside it on the desktop page; on a phone it only
   leaves a gap at the edge */
section.pg [style*="padding-right: 40px"] { padding-right: 0 !important; }
section.pg [style*="padding-left: 40px"] { padding-left: 0 !important; }
/* Parametric objects, page 2: the photo of the terracotta column is as wide as the close-up under it */
section.pg figure:has(img[src*="abafa0ce6fde50fc6d9c13d1f4bf7242"]) { width: 100% !important; }
section.pg img[src*="abafa0ce6fde50fc6d9c13d1f4bf7242"] { width: 100% !important; height: auto !important; max-height: none !important; }
/* a heading beside its text on the desktop page (a 40px gap between columns) sits right above it on a phone */
section.pg div[style*="gap: 40px; align-items: end"]:has(> div > h2) { row-gap: 14px !important; }
/* list numbers sit inside the column at its start (right in Hebrew), not hanging past the edge */
section.pg ol { padding-left: 0 !important; padding-right: 0 !important; padding-inline-start: 22px !important; }
/* the weave render (Parametric objects, page 4) is a crop: on a phone it takes its own height and fades out at the top and bottom */
section.pg img[src*="3f6ac3f4b589a886bd51a7735359b091"] { height: auto !important;
  -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 18%, #000 82%, transparent 100%);
  mask-image: linear-gradient(to bottom, transparent 0, #000 18%, #000 82%, transparent 100%); }
.mob-hide, svg.pencil { display: none !important; }
section.pg > div > * { flex: none !important; }
section.pg div[style*="text-align: right"], section.pg span[style*="text-align: right"] { text-align: left !important; }
section.pg [style*="align-items: flex-end"] { align-items: flex-start !important; }
""" 

JS = r"""
(() => {
  const root = (s) => s.firstElementChild;
  document.querySelectorAll('section.pg').forEach((sec) => {
    const r = root(sec);
    sec.querySelectorAll('*').forEach((el) => {
      const st = el.getAttribute('style') || '';
      // grids: one column; image galleries of 3+ keep two
      // a narrow label column (years, categories) beside its items fits a phone as it is
      const gtc = el.style.gridTemplateColumns || '';
      const labelCol = /^\d+px minmax\(0(px)?,\s?1fr\)$/.test(gtc) && parseFloat(gtc) <= 80;
      if (getComputedStyle(el).display === 'grid' && !labelCol && el.style.gridTemplateColumns) {  // the page's own grids, not this stylesheet's
        const kids = [...el.children];
        const imgOnly = kids.every((k) => k.tagName === 'IMG' || (k.querySelector('img') && k.textContent.trim().length < 140));
        const allHaveImg = kids.every((k) => k.tagName === 'IMG' || k.querySelector('img'));
        const pairs = kids.every((k) => k.querySelectorAll('img').length >= 2);
        const cols = !pairs && ((kids.length >= 3 && imgOnly) || (kids.length >= 4 && allHaveImg)) ? 2 : 1;
        el.style.setProperty('grid-template-columns', 'repeat(' + cols + ', minmax(0, 1fr))', 'important');
        el.style.setProperty('grid-template-rows', 'none', 'important');
        el.style.setProperty('height', 'auto', 'important');
        kids.forEach((k) => {
          const span = /span/.test(k.getAttribute('style') || '') && cols === 2;
          k.style.setProperty('grid-column', span ? '1 / -1' : 'auto', 'important'); k.style.setProperty('grid-row', 'auto', 'important');
          // a cell never keeps its desktop pixel width: it fills its track
          if (k.style.width.endsWith('px')) { k.style.setProperty('width', 'auto', 'important'); k.style.setProperty('min-width', '0', 'important'); }
        });
      }
      // side-by-side flex rows wrap instead of squeezing
      const cs = getComputedStyle(el);
      const lead = el.firstElementChild;
      const labelRow = lead && /flex: none/.test(lead.getAttribute('style') || '') && parseFloat(lead.style.width) <= 80;
      if (cs.display === 'flex' && cs.flexDirection === 'row' && !labelRow) el.style.setProperty('flex-wrap', 'wrap', 'important');
      // a text column given a fixed desktop width (250px beside the pictures) runs the full phone column instead
      if (el.tagName === 'DIV' && el.style.width.endsWith('px') && parseFloat(el.style.width) >= 180 && parseFloat(el.style.width) <= 360
          && el.querySelector('h1, h2, p') && !el.querySelector('img, svg, figure, table')) {
        el.style.setProperty('width', '100%', 'important'); el.style.setProperty('flex', '1 1 100%', 'important');
      }
      // nothing wider than the column, nothing locked to a desktop height
      const w = parseFloat(el.style.width);
      if (el.style.width.endsWith('px') && w > 360 && el.tagName !== 'svg') el.style.setProperty('width', '100%', 'important');
      if (el.style.maxWidth && parseFloat(el.style.maxWidth) > 360) el.style.setProperty('max-width', '100%', 'important');
      if (el.tagName !== 'IMG' && el.style.height.endsWith('px') && parseFloat(el.style.height) > 60) el.style.setProperty('height', 'auto', 'important');
      // an outer drawing wider than the column scales down to it, keeping its proportions
      if (el.tagName.toLowerCase() === 'svg' && !el.ownerSVGElement && parseFloat(el.getAttribute('width')) > 360) { el.style.setProperty('width', '100%', 'important'); el.style.setProperty('height', 'auto', 'important'); }
      // small print a step larger
      const fs = parseFloat(el.style.fontSize);
      if (fs && fs <= 12.5) el.style.setProperty('font-size', (fs + 1.5) + 'px', 'important');
      if (fs && fs > 60) el.style.setProperty('font-size', Math.round(fs * 0.86) + 'px', 'important');
    });
    // drop running page numbers; drop a footer that only held the site name
    sec.querySelectorAll('span, div').forEach((el) => {
      if (el.children.length === 0 && /^\d{2}$/.test(el.textContent.trim())) {
        el.classList.add('mob-hide');
        const row = el.parentElement;
        if (row && /^yardenamir\.com$/.test(row.textContent.replace(/\d{2}\s*$/, '').trim())) row.classList.add('mob-hide');
      }
    });
  });
  // a row of fixed-width figures where one fills a line but two would not fit (183px each, a 24px gap, a 376px column)
  // goes into pairs: each figure takes half the line, and its picture scales with it, keeping its proportions
  document.querySelectorAll('section.pg div').forEach((row) => {
    const kids = [...row.children];
    if (kids.length < 2 || !kids.every((k) => k.tagName === 'FIGURE')) return;
    const cs = getComputedStyle(row);
    if (cs.display !== 'flex' || cs.flexDirection !== 'row') return;
    const box = row.getBoundingClientRect().width, gap = parseFloat(cs.columnGap) || 0;
    const w = Math.max(...kids.map((k) => k.getBoundingClientRect().width));
    if (Math.min(...kids.map((k) => k.getBoundingClientRect().width)) < w * 0.9) return;  // only a set of equal figures
    if (2 * w + gap <= box + 1 || w < box * 0.4 || w > box * 0.9) return;  // two fit already, or they are small, or each already fills the line  // two already fit, or they are small enough to share a line anyway
    row.style.setProperty('column-gap', '16px', 'important');
    kids.forEach((k) => {
      k.style.setProperty('width', 'calc(50% - 8px)', 'important');
      const im = k.querySelector('img');
      if (im) { im.style.setProperty('width', '100%', 'important'); im.style.setProperty('height', 'auto', 'important'); }
    });
  });
  // a title wider than its box on a phone (a line held together, as in "ככלי מלאכה") steps down until it fits; measured once
  // the fonts have loaded, since the fallback font is narrower
  const fitTitles = () => document.querySelectorAll('section.pg h1').forEach((h) => {
    let fs = parseFloat(getComputedStyle(h).fontSize);
    const over = () => { const r = document.createRange(); r.selectNodeContents(h); return r.getBoundingClientRect().width > h.getBoundingClientRect().width + 1 || h.scrollWidth > h.clientWidth + 1; };
    while (over() && fs > 30) { fs -= 2; h.style.setProperty('font-size', fs + 'px', 'important'); }
  });
  // an image wider than its box (a desktop pixel width inside a phone column) shrinks to the box, keeping its proportions
  document.querySelectorAll('section.pg img').forEach((im) => {
    const box = im.parentElement.getBoundingClientRect().width;
    if (im.getBoundingClientRect().width > box + 1) { im.style.setProperty('width', '100%', 'important'); im.style.setProperty('height', 'auto', 'important'); }
  });
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => {
    fitTitles();
    window.__heights = [...document.querySelectorAll('section.pg')].map((sec) => Math.ceil(sec.getBoundingClientRect().height));
    document.body.dataset.ready = '1';
  });
})();
"""


def page_html(fn):
    h = open(SRC + fn + '.dc.html').read()
    inner = h.split('<x-dc>', 1)[1].split('</x-dc>', 1)[0]
    inner = re.sub(r'<helmet>[\s\S]*?</helmet>', '', inner).strip()
    def sub(m):
        p = blob.get(m.group(1))
        assert p, 'missing image ' + m.group(1)
        return 'file://' + p
    # drawings with labels too small on a phone have phone copies (mobile_drawings.py): the legend below the drawing,
    # the moire panels stacked; English and Hebrew
    for desk, phone in MOBILE_TEXT.items():
        inner = inner.replace(desk, phone)
    for desk, phone in MOBILE_IMG.items():
        inner = inner.replace('/_blob/' + desk, '/_blob/' + phone)
    inner = re.sub(r'/_blob/([0-9a-f]{32})', sub, inner)
    # the canvas pages are fixed-size boards; make each a flowing section
    return '<section class="pg">' + inner + '</section>'


def build(doc, files):
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500;700&family=David+Libre:wght@400;500;700&family=IBM+Plex+Sans+Hebrew:wght@400;500;700&display=swap" rel="stylesheet">'
            '<style>' + CSS + WRAP + '</style></head><body>' + ''.join(page_html(f) for f in files)
            + '<script>' + NO_ORPHANS + '</script><script>' + JS + '</script></body></html>')
    path = OUT + doc + '-mobile.html'
    open(path, 'w').write(html)
    return path


if __name__ == '__main__':
    only = sys.argv[1:] or list(DOCS)
    paths = {d: build(d, DOCS[d]) for d in only}
    js = """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const [doc,p] of Object.entries(%s)) {
  const pg=await b.newPage({viewport:{width:%d,height:900}});
  await pg.goto('file://'+p,{waitUntil:'networkidle'});await pg.waitForFunction(()=>document.body.dataset.ready==='1');
  await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
  const hs=await pg.evaluate(()=>window.__heights);
  for (let i=0;i<hs.length;i++){
    const h=await pg.evaluate((i)=>{document.querySelectorAll('section.pg').forEach((s,j)=>s.style.display=j===i?'':'none');return Math.ceil(document.querySelectorAll('section.pg')[i].getBoundingClientRect().height);},i);
    await pg.pdf({path:'%s'+doc+'-part'+String(i).padStart(2,'0')+'.pdf',width:'%dpx',height:(h+4)+'px',printBackground:true});
    hs[i]=h;
  }
  await pg.close();console.log('pdf',doc,hs.join(','));
}
await b.close()})()""" % (repr(paths).replace("'", '"'), PW, OUT, PW)
    open(OUT + 'print.js', 'w').write(js)
    subprocess.run(['node', OUT + 'print.js'], check=True)
    for d in only:
        parts = sorted(glob.glob(OUT + d + '-part*.pdf'))
        subprocess.run(['pdfunite'] + parts + [OUT + d + '-mobile.pdf'], check=True)
        for x in parts: os.remove(x)
