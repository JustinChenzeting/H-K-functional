"""Build artifact/site/index.html from the paper: flatten, pandoc, post-process, wrap in the page template."""
import html
import pathlib
import re
import shutil
import subprocess

here = pathlib.Path(__file__).resolve().parent
root = here.parent
site = here / 'site'
(site / 'figs').mkdir(parents=True, exist_ok=True)

subprocess.run([str(root / '.venv/bin/python'), str(here / 'flatten.py')], check=True)
# Pandoc drops \path{...}; render it as code.
flat = here / 'flat.tex'
flat.write_text(re.sub(r'\\path\{([^}]*)\}', lambda m: '\\texttt{' + m.group(1).replace('_', '\\_') + '}', flat.read_text()))
subprocess.run(['pandoc', str(here / 'flat.tex'), '-f', 'latex', '-t', 'html5', '--math-method=katex',
                '--citeproc', '--bibliography', str(root / 'research/refs.bib'), '--section-divs',
                '--number-sections', '--shift-heading-level-by=1', '-o', str(here / 'body.html')], check=True)
body = (here / 'body.html').read_text()

# Labelled equations: KaTeX has no \label, so number them in document order, tag them, and point references at them.
eqs = list(dict.fromkeys(re.findall(r'\\label\{(eq:[^}]*)\}', body)))
for k, lab in enumerate(eqs, 1):
    body = body.replace(f'>[{lab}]</a>', f'>({k})</a>')
    i = body.find(f'\\label{{{lab}}}')
    start = body.rfind('<span class="math display">', 0, i)
    body = body[:start] + f'<span id="{lab}"></span>' + body[start:i] + f'\\tag{{{k}}}' + body[i + len(f'\\label{{{lab}}}'):]
left = re.findall(r'\[(?:sec|th|lem|cor|fig|tab|eq):[^\]]*\]', body)
assert not left, left

# Grade tags become chips.
def chip(m):
    text = ' '.join(m.group(1).split())
    kind = ('proved' if 'Proved' in text else 'imported' if 'Imported' in text else 'known' if text == '[Known]' else
            'numerical' if 'Numerical' in text else 'conjecture' if 'Conjecture' in text else 'other')
    return f'<span class="chip {kind}">{text.strip("[]")}</span>'
body = re.sub(r'<span class="nodecor">(\[[^\]]*\])</span>', chip, body)
body = re.sub(r'\[(Proved here|Imported|Numerical only|Conjecture|Known)\]',
              lambda m: chip(re.match(r'(.*)', '[' + m.group(1) + ']')), body)
body = re.sub(r'(<table.*?</table>)', r'<div class="scroll">\1</div>', body, flags=re.S)

# Drop the abstract heading pandoc emits (the page has its own summary) and the title block.
nav = []
for sid, num, title in re.findall(r'<section id="([^"]+)" class="level2"[^>]*>\s*<h2[^>]*><span class="header-section-number">([^<]*)</span>\s*(.*?)</h2>', body, re.S):
    t = re.sub(r'<[^>]+>', '', title)
    nav.append(f'<a href="#{sid}">{num}&nbsp;{html.escape(" ".join(t.split()), quote=False)}</a>')

for png in (root / 'experiments/figs/paper').glob('*.png'):
    shutil.copy(png, site / 'figs' / png.name)

abstract = subprocess.run(['pandoc', str(root / 'paper/abstract.tex'), '-f', 'latex', '-t', 'html5', '--math-method=katex'],
                          check=True, capture_output=True, text=True).stdout
template = (here / 'template.html').read_text()
# Section numbers on the page come from the LaTeX build.
secnum = dict(re.findall(r'\\newlabel\{(sec:[^}]*)\}\{\{([0-9.]+)\}', (root / 'paper/main.aux').read_text()))
template = re.sub(r'\{\{(sec:[^}]*)\}\}', lambda m: secnum[m.group(1)], template)
page = template.replace('<!--NAV-->', '\n'.join(nav)).replace('<!--BODY-->', body).replace('<!--ABSTRACT-->', abstract)
(site / 'index.html').write_text(page)
print(len(page), 'bytes;', len(nav), 'sections;', body.count('class="chip'), 'chips')
