#!/usr/bin/env bash
# Build ulang SEMUA ebook (Part 1–4 + ebook lengkap) dalam 3 bahasa. Butuh: python3, node + playwright, fonts-noto-cjk.
set -euo pipefail
cd "$(dirname "$0")"
for p in 1 2 3 4; do
  echo "== Part $p"
  (cd ebook-part$p && python3 illustrations.py >/dev/null && python3 build.py >/dev/null && node render_pdf.js >/dev/null)
done
echo "== Ebook lengkap"
(cd ebook-lengkap && python3 build_full.py >/dev/null && node render_pdf.js >/dev/null)
ls -1 ebook-part*/out/*.pdf ebook-lengkap/out/*.pdf
