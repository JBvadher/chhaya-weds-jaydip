"""Build every version of the invitation from site.html.

    python3 source/build.py

Writes, for each version in versions.py: index.html, gu/index.html and the two
calendar files (chhaya-weds-jaydip.ics). Fonts are trimmed to the characters each
page uses and embedded, so every page is a single file.

Needs Python 3 with fontTools and brotli (pip install fonttools brotli), Node.js
(the calendar files are made by the page's own calendar code), and the fonts:
    cd source && npm install
"""
import base64, io, pathlib, re, subprocess, sys
from fontTools import subset
from fontTools.ttLib import TTFont

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))
import gu  # noqa: E402
from versions import VERSIONS  # noqa: E402

F = SRC / 'node_modules' / '@fontsource'
LATIN = [*range(0x20, 0x7F), *range(0xA0, 0x100), 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2009, 0x200B]


def sub(path, text=None, unicodes=None):
    f = TTFont(path, recalcTimestamp=False)  # no build time inside the fonts: the same source always builds the same files
    o = subset.Options(); o.layout_features = ['*']; o.flavor = 'woff2'; o.notdef_outline = True; o.name_IDs = ['*']
    s = subset.Subsetter(options=o)
    s.populate(text=text or '', unicodes=(unicodes or []) + [0x20, 0x200C, 0x200D, 0x25CC])
    s.subset(f); b = io.BytesIO(); f.flavor = 'woff2'; f.save(b); return b.getvalue()


def face(fam, w, data, style='normal'):
    return f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(data).decode()}) format('woff2')}}"


def latin_faces():
    return [
        face('Great Vibes', 400, sub(f'{F}/great-vibes/files/great-vibes-latin-400-normal.woff2', unicodes=LATIN)),
        face('Cinzel', 600, sub(f'{F}/cinzel/files/cinzel-latin-600-normal.woff2', unicodes=LATIN)),
        face('Cormorant Garamond', 500, sub(f'{F}/cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2', unicodes=LATIN)),
        face('Cormorant Garamond', 600, sub(f'{F}/cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2', unicodes=LATIN)),
        face('Cormorant Garamond', 500, sub(f'{F}/cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2', unicodes=LATIN), 'italic'),
        face('Cormorant Garamond', 600, sub(f'{F}/cormorant-garamond/files/cormorant-garamond-latin-600-italic.woff2', unicodes=LATIN), 'italic'),
    ]


def visible_text(src):
    # characters that can show on the page: markup text and script strings, not path data
    return re.sub(r'<path[^>]*>', '', src)


def english(src):
    t = visible_text(src)
    deva = set(re.findall(r'[ऀ-ॿ]', t)); guj = set(re.findall(r'[઀-૿]', t))
    faces = latin_faces() + [
        face('Rasa', 600, sub(f'{F}/rasa/files/rasa-gujarati-600-normal.woff2', text=''.join(sorted(guj)) + ' ')),
        face('Tiro Devanagari Sanskrit', 400, sub(f'{F}/tiro-devanagari-sanskrit/files/tiro-devanagari-sanskrit-devanagari-400-normal.woff2', text=''.join(sorted(deva)) + '॥।')),
    ]
    return src.replace('/*FONTS*/', '\n'.join(faces))


def gujarati(page):
    t = visible_text(page)
    guj = ''.join(sorted(set(re.findall(r'[઀-૿।॥]', t)))) + ' '
    faces = latin_faces() + [
        face('Noto Serif Gujarati', 500, sub(f'{F}/noto-serif-gujarati/files/noto-serif-gujarati-gujarati-500-normal.woff2', text=guj)),
        face('Noto Serif Gujarati', 600, sub(f'{F}/noto-serif-gujarati/files/noto-serif-gujarati-gujarati-600-normal.woff2', text=guj)),
        face('Rasa', 600, sub(f'{F}/rasa/files/rasa-gujarati-600-normal.woff2', text=guj)),
        face('Rasa', 700, sub(f'{F}/rasa/files/rasa-gujarati-700-normal.woff2', text=guj)),
        face('Tiro Devanagari Sanskrit', 400, sub(f'{F}/tiro-devanagari-sanskrit/files/tiro-devanagari-sanskrit-devanagari-400-normal.woff2', text=''.join(sorted(set(re.findall(r'[\u0900-\u097F]', t)))) + '॥।')),
    ]
    return page.replace('/*FONTS*/', '\n'.join(faces))


def apply(text, pairs, where):
    for old, new, n in pairs:
        c = text.count(old)
        if c != n:
            raise SystemExit(f'{where}: expected {n} of {old[:80]!r}, found {c}')
        text = text.replace(old, new)
    return text


def calendar(page):
    """The page's calendar file, made by the page's own code (icsText) run in Node."""
    def grab(pattern):
        m = re.search(pattern, page, re.S)
        if not m:
            raise SystemExit('calendar: could not find ' + pattern[:40])
        return m.group(0)
    js = '\n'.join([
        grab(r'const W = \{.*?\n\};'),
        grab(r'const L = \{.*?/\* ---------- end of words ---------- \*/'),
        grab(r'const ist = [^\n]*'), grab(r'const utc = [^\n]*'), grab(r'const where = [^\n]*'),
        grab(r'function icsText\(\) \{.*?\n\}\n'),
        'process.stdout.write(icsText());',
    ])
    return subprocess.run(['node', '-e', js], capture_output=True, check=True).stdout  # bytes, CRLF kept


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        data = data.encode('utf-8')
    path.write_bytes(data)


def main():
    site = (SRC / 'site.html').read_text(encoding='utf-8')
    gu_base, left = gu.make(site)
    if left:
        raise SystemExit('English names left on the Gujarati page: ' + ', '.join(left))
    for v in VERSIONS:
        d = ROOT / v['folder'] if v['folder'] else ROOT
        en = english(apply(site, v['en'], v['name'] + ', English'))
        g = gujarati(apply(gu_base, v['gu'], v['name'] + ', Gujarati'))
        write(d / 'index.html', en)
        write(d / 'gu' / 'index.html', g)
        write(d / 'chhaya-weds-jaydip.ics', calendar(en))
        write(d / 'gu' / 'chhaya-weds-jaydip.ics', calendar(g))
        print(f"{v['name']:6} /{v['folder'] + '/' if v['folder'] else ''}  English {len(en.encode()) // 1024} KB, Gujarati {len(g.encode()) // 1024} KB, calendars written")


if __name__ == '__main__':
    main()
