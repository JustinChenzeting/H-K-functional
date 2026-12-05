#!/bin/bash
# Rebuild arxiv/arxiv_source.tar.gz and the PDF from paper/ and theory/ (run from the project root after latexmk in paper/).
set -euo pipefail
root=$(pwd); B=$(mktemp -d); S=arxiv/src
rm -rf "$S/main.tex" "$S/figs"; mkdir -p "$S/figs"
cp theory/*.tex "$B/"; cp -r theory/phase4 theory/phase5 "$B/"; cp paper/*.tex paper/main.bbl "$B/"
sed -i '' '/\\def\\input@path/d; s#\\graphicspath{{../experiments/figs/paper/}}#\\graphicspath{{figs/}}#; s#\\bibliography{../research/refs}#\\bibliography{refs}#' "$B/main.tex"
(cd "$B" && latexpand --empty-comments --expand-bbl main.bbl main.tex) > "$S/main.tex"
for f in $(grep -o 'includegraphics[^{]*{[^}]*}' "$S/main.tex" | sed 's/.*{//; s/}//' | sort -u); do cp "experiments/figs/paper/$f" "$S/figs/"; done
tar -czf arxiv/arxiv_source.tar.gz -C "$S" .
cp paper/main.pdf arxiv/Chen_HK_universal_functional.pdf
rm -rf "$B"
