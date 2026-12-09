#!/usr/bin/env bash
# МКУТ тайланг XeLaTeX-ээр компайл хийж main.pdf гаргана.
# Хэрэглээ: bash build.sh [төслийн_хавтас]   (анхдагч нь одоогийн хавтас)
#
# Гарчиг, зургийн жагсаалт, ишлэл зөв гарахын тулд xelatex-ийг 3 удаа ажиллуулна.
# Алдаа гарвал логоос холбогдох мөрийг товч харуулна.
set -u
DIR="${1:-.}"
cd "$DIR" || { echo "Хавтас олдсонгүй: $DIR" >&2; exit 2; }
[ -f main.tex ] || { echo "main.tex олдсонгүй: $(pwd)" >&2; exit 2; }

if ! command -v xelatex >/dev/null 2>&1; then
  echo "АЛДАА: xelatex суугаагүй байна. Зааврын 'Орчин бэлдэх' хэсгийг үз:" >&2
  echo "  macOS: MacTeX (brew install --cask mactex-no-gui) | Windows: MiKTeX / TeX Live | эсвэл Overleaf (XeLaTeX)" >&2
  exit 2
fi

for pass in 1 2 3; do
  xelatex -interaction=nonstopmode -file-line-error main.tex > build.log 2>&1
  status=$?
  if [ $status -ne 0 ]; then
    echo "=== Компайл ${pass}-р удаад АМЖИЛТГҮЙ (exit $status) ==="
    grep -nE "^(\./)?[^ ]+:[0-9]+:|^! " build.log | head -15
    if grep -q "File \`.*\.sty' not found" build.log; then
      echo
      echo "Дутуу LaTeX багц байна:"
      grep -o "File \`[^']*' not found" build.log | sort -u
      echo "-> 'tlmgr install <багц>' эсвэл бүрэн MacTeX/TeX Live ашиглана (зааврын 'Орчин бэлдэх')."
    fi
    echo "Бүтэн лог: $(pwd)/build.log"
    exit 1
  fi
done

pages=$(grep -oE "Output written on main.pdf \([0-9]+ page" build.log | grep -oE "[0-9]+" | tail -1)
echo "OK: $(pwd)/main.pdf (${pages:-?} хуудас)"

echo "--- Анхаарах зүйлс ---"
grep -nE "undefined|Missing character" build.log | head -15 || true
grep -rn "TODO" --include=*.tex . | grep -v "^./main.tex" | head -20 | sed 's/^/TODO үлдсэн: /'
exit 0
