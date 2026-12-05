r"""Flatten paper/main.tex for pandoc: expand \input, rewrite \imported{src}{stmt} as a quote block."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
search = [root/'paper', root/'theory']
def find(name):
    for d in search:
        p = d/(name if name.endswith('.tex') else name+'.tex')
        if p.exists(): return p
    raise FileNotFoundError(name)
def expand(text):
    return re.sub(r'\\input\{([^}]*)\}', lambda m: expand(find(m.group(1)).read_text()), text)
def group(s, i):
    assert s[i] == '{', s[i:i+40]
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '{' and s[j-1] != '\\': depth += 1
        elif s[j] == '}' and s[j-1] != '\\':
            depth -= 1
            if depth == 0: return s[i+1:j], j+1
    raise ValueError('unbalanced')
def rewrite_imported(s):
    out, i = [], 0
    while True:
        k = s.find('\\imported{', i)
        if k < 0: out.append(s[i:]); break
        if s[k-1:k] == '\\' or s[k:k+len('\\imported{')] != '\\imported{': out.append(s[i:k+1]); i = k+1; continue
        out.append(s[i:k])
        a, j = group(s, k+len('\\imported'))
        while s[j].isspace(): j += 1
        b, j = group(s, j)
        out.append('\n\\begin{importedthm}\\textbf{Imported theorem (' + a + ').} ' + b + '\\end{importedthm}\n')
        i = j
    return ''.join(out)
src = (root/'paper'/'main.tex').read_text()
body = expand(src)
body = re.sub(r'\\newcommand\{\\imported\}\[2\]\{.*\n', '', body)
body = rewrite_imported(body)
body = body.replace('\\tableofcontents', '')
# Non-floating captioned minipages (\captionof) become figures for pandoc.
body = body.replace('\\par\\medskip\\noindent\\begin{minipage}{\\linewidth}\\centering', '\\begin{figure}\\centering')
body = body.replace('\\captionof{figure}', '\\caption').replace('\\end{minipage}\\par\\medskip', '\\end{figure}')
body = re.sub(r'\\includegraphics(\[[^]]*\])?\{([^}]*)\.pdf\}', lambda m: '\\includegraphics{figs/'+m.group(2)+'.png}', body)
(root/'artifact'/'flat.tex').write_text(body)
print(len(body), body.count('importedthm')//2, 'imported boxes')
