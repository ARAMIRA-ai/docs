#!/usr/bin/env python3
"""Build exports/ARAMIRA.ai-installation-guide.pdf from docs/ (needs pandoc + Chrome)."""
import re, subprocess, os, sys, tempfile, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
PAGES = ['install/index.md','install/download.md','install/virtualbox.md','install/proxmox.md','install/azure.md',
         'first-run/setup.md','first-run/network-and-names.md','reference/network.md','reference/troubleshooting.md']
CSS = """body{font-family:Inter,Helvetica,Arial,sans-serif;font-size:10.5pt;line-height:1.45;margin:0;color:#1a1a1a}
h1{font-size:20pt;border-bottom:2px solid #7f9cf5;padding-bottom:4px}h2{font-size:14pt;margin-top:1.4em}h3{font-size:12pt}
code{font-family:Menlo,Consolas,monospace;font-size:9pt;background:#f2f3f7;padding:1px 3px;border-radius:3px}
pre{background:#f2f3f7;padding:8px;border-radius:4px;white-space:pre-wrap;word-break:break-all}pre code{background:none;padding:0}
table{border-collapse:collapse;margin:8px 0;font-size:9.5pt}th,td{border:1px solid #ccd;padding:4px 6px;text-align:left;vertical-align:top}th{background:#eef0fa}
img{max-width:100%;max-height:120mm;display:block;margin:6px auto;border:1px solid #ccd}
blockquote{border-left:3px solid #7f9cf5;margin:8px 0;padding:2px 10px;background:#f6f7fc}
.cover{text-align:center;padding-top:200px}@page{size:A4;margin:16mm 18mm}"""
month = datetime.date.today().strftime('%B %Y')
parts = [f'<div class="cover"><h1 style="border:none">ARAMIRA.ai</h1><p style="font-size:14pt">Installation and first-run guide</p><p>Beta, {month} · support@aramira.ai</p></div>']
def slug(t):
    t = re.sub(r'[^\w\s-]', '', t.lower(), flags=re.U).strip()
    return re.sub(r'[-\s]+', '-', t)

pid = {p: 'p%d' % i for i, p in enumerate(PAGES)}

def resolve(target, cur):
    """Map a link target in page `cur` to an anchor in the combined document."""
    if re.match(r'^[a-z]+:', target):
        return target
    path, _, frag = target.partition('#')
    if path:
        full = os.path.normpath(os.path.join(os.path.dirname(cur), path))
        if full not in pid:
            return None
        page = full
    else:
        page = cur
    return '#' + pid[page] + ('-' + frag if frag else '')

for p in PAGES:
    s = open(os.path.join(DOCS, p)).read()
    s = re.sub(r'^---\n.*?\n---\n', '', s, flags=re.S)
    s = re.sub(r'<!--.*?-->\n?', '', s, flags=re.S)
    d = os.path.join(DOCS, p.split('/')[0])
    s = re.sub(r'\]\(images/', f']({d}/images/', s)
    out, fence = [], False
    for line in s.split('\n'):
        if line.lstrip().startswith('```'):
            fence = not fence
        m = None if fence else re.match(r'^(#{1,6})\s+(.*?)\s*$', line)
        if m:
            line = f"{m.group(1)} {m.group(2)} {{#{pid[p]}-{slug(m.group(2))}}}"
        out.append(line)
    s = '\n'.join(out)
    def fix(m):
        if m.group(0).startswith('!'):
            return m.group(0)
        r = resolve(m.group(2), p)
        return m.group(1)[1:-1] if r is None else f'{m.group(1)}({r})'
    s = re.sub(r'!?(\[[^\]]*\])\(([^)\s]+)\)', fix, s)
    s = re.sub(r'\]\((#[^)]*)\)', lambda m: '](' + m.group(1) + ')', s)
    s = f'<div id="{pid[p]}"></div>\n\n' + s
    parts.append(s)
md = '\n\n<div style="page-break-after:always"></div>\n\n'.join(parts)
tmp = tempfile.mkdtemp()
open(f'{tmp}/all.md','w').write(md); open(f'{tmp}/style.css','w').write(CSS)
subprocess.run(['pandoc', f'{tmp}/all.md', '-s', '--metadata', 'pagetitle=ARAMIRA.ai installation guide',
                '-c', f'{tmp}/style.css', '--embed-resources', '-o', f'{tmp}/guide.html'], check=True)
html = open(f'{tmp}/guide.html').read()
ids = set(re.findall(r'id="([^"]+)"', html))
bad = [h for h in re.findall(r'href="#([^"]*)"', html) if h not in ids]
if bad:
    print('Unresolved internal links:', sorted(set(bad)), file=sys.stderr)
out = os.path.join(ROOT, 'exports', 'ARAMIRA.ai-installation-guide.pdf')
os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',
                f'--print-to-pdf={out}', f'{tmp}/guide.html'], check=True, stderr=subprocess.DEVNULL, timeout=180)
print(out)
