#!/usr/bin/env python3
"""docs/manual/manual.html and docs/quickstart.html -> one-file HTML and PDF.
usage: build_docs.py OUT_DIR      (Microsoft Edge prints; needs pypdfium2 for the page numbers)

{{shot:name|caption}} embeds docs/img/name.png."""
import base64, html, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDGE = "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"


def build(src, pages):
    t = src.read_text(encoding='utf-8').replace('@@CSS@@', (ROOT / 'docs/manual/manual.css').read_text())
    ch = re.findall(r'<h1 class="chapter" id="(\w+)"><small>([^<]+)</small>([^<]+)</h1>', t)
    t = t.replace('@@TOC@@', '<ol>' + ''.join('<li><a href="#%s">%s: %s</a><span class="dots"></span><span class="pg">%s</span></li>' % (i, n, x, pages.get(i, '')) for i, n, x in ch) + '</ol>')

    def fig(m):
        b = base64.b64encode((ROOT / 'docs/img' / (m[1] + '.png')).read_bytes()).decode()
        return '<figure><img src="data:image/png;base64,%s" alt="%s"><figcaption>%s</figcaption></figure>' % (b, html.escape(m[2]), m[2])
    t = re.sub(r'\{\{shot:(\w+)\|([^}]*)\}\}', fig, t)
    assert '@@' not in t and '{{' not in t
    return t, ch


def win(p): return subprocess.run(['wslpath', '-w', str(p)], capture_output=True, text=True, check=True).stdout.strip()


def pdf(h, p):
    p.unlink(missing_ok=True)
    subprocess.run([EDGE, '--headless', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + win(p), 'file:///' + win(h).replace('\\', '/')], capture_output=True, timeout=45)
    assert p.exists(), 'no PDF'


def main():
    import pypdfium2
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for src, name in ((ROOT / 'docs/quickstart.html', 'LA-S3000XL-Quick-Start'), (ROOT / 'docs/manual/manual.html', 'LA-S3000XL-Manual-v2.10')):
        h, p, pages = out / (name + '.html'), out / (name + '.pdf'), {}
        for _ in range(2):
            t, ch = build(src, pages); h.write_text(t, encoding='utf-8'); pdf(h, p)
            doc = pypdfium2.PdfDocument(str(p)); text = [doc[i].get_textpage().get_text_range() for i in range(len(doc))]
            if not ch: break
            for i, n, x in ch:
                pages[i] = next(k + 1 for k, v in enumerate(text) if k > 1 and n.upper() in [l.strip().upper() for l in v.splitlines()[:3]])
        print(name, len(doc), 'pages', pages)


if __name__ == '__main__':
    main()
