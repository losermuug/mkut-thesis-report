#!/usr/bin/env python3
"""МКУТ тайлангийн төслийг template-аас үүсгэж, мэдээллийг нь бөглөнө.

Жишээ:
  python3 init_report.py ./my-thesis \
      --title "Сэдвийн нэр" --title-en "Topic in English" \
      --author "Овог Нэр" --author-short "О.Нэр" \
      --supervisor "Др. Б.Бат" --sisi-id "22B1NUM0001"

Зөвхөн Python 3 стандарт сан ашиглана.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template"

# Сургуулийн нийтлэг утгууд (template-ийн анхны утга). Өөр бол --флагаар дарна.
DEFAULTS = {
    "university": "МОНГОЛ УЛСЫН ИХ СУРГУУЛЬ",
    "faculty": "МЭДЭЭЛЛИЙН ТЕХНОЛОГИ, ЭЛЕКТРОНИКИЙН СУРГУУЛЬ",
    "department": "МЭДЭЭЛЭЛ, КОМПЬЮТЕРЫН УХААНЫ ТЭНХИМ",
    "degree": "Бакалаврын судалгааны ажил",
    "program": "Мэдээллийн технологи (D061303)",
    "city": "Улаанбаатар",
}

LATEX_SPECIAL = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
    "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def tex_escape(s: str) -> str:
    return "".join(LATEX_SPECIAL.get(c, c) for c in s)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dest", help="Шинэ төслийн хавтас (байхгүй эсвэл хоосон байх ёстой)")
    p.add_argument("--title", required=True, help="Ажлын сэдэв (монголоор)")
    p.add_argument("--title-en", default="", help="Ажлын англи нэр")
    p.add_argument("--author", required=True, help="Овог нэр бүтнээр")
    p.add_argument("--author-short", default="", help="Товчилсон нэр, жишээ нь Б.Болд")
    p.add_argument("--supervisor", required=True, help="Удирдагч (зэрэг цол, овгийн эхний үсэг, нэр)")
    p.add_argument("--cosupervisor", default="", help="Хамтран удирдагч (байхгүй бол хоосон)")
    p.add_argument("--sisi-id", default="", help="Оюутны СиСи дугаар")
    p.add_argument("--date", default="", help='Жишээ нь "2026 оны 5 дугаар сар"')
    for k, v in DEFAULTS.items():
        p.add_argument(f"--{k}", default=v)
    a = p.parse_args()

    dest = Path(a.dest).expanduser().resolve()
    if dest.exists() and any(dest.iterdir()):
        print(f"АЛДАА: {dest} хоосон биш байна. Өөр хавтас сонгоно уу.", file=sys.stderr)
        return 1
    if not TEMPLATE.is_dir():
        print(f"АЛДАА: template олдсонгүй: {TEMPLATE}", file=sys.stderr)
        return 1

    shutil.copytree(TEMPLATE, dest, dirs_exist_ok=True)

    author_short = a.author_short
    if not author_short:  # "Овог Нэр" -> "О.Нэр"
        parts = a.author.split()
        author_short = f"{parts[0][0]}.{parts[-1]}" if len(parts) >= 2 else a.author

    values = {
        "TITLE": a.title, "TITLE_EN": a.title_en, "AUTHOR": a.author,
        "AUTHOR_SHORT": author_short, "SUPERVISOR": a.supervisor,
        "COSUPERVISOR": a.cosupervisor, "SISI_ID": a.sisi_id,
        "UNIVERSITY": a.university, "FACULTY": a.faculty,
        "DEPARTMENT": a.department, "DEGREE": a.degree,
        "PROGRAM": a.program, "CITY": a.city, "DATE": a.date,
    }

    main_tex = dest / "main.tex"
    text = main_tex.read_text(encoding="utf-8")
    for key, val in values.items():
        text = text.replace(f"@@{key}@@", tex_escape(val))
    left = re.findall(r"@@[A-Z_]+@@", text)
    if left:
        print(f"АЛДАА: бөглөгдөөгүй placeholder үлдлээ: {left}", file=sys.stderr)
        return 1
    main_tex.write_text(text, encoding="utf-8")

    print(f"Төсөл үүслээ: {dest}")
    print("Дараагийн алхам: chapters/*.tex, abstract.tex, conclusion.tex, bibliography.tex-д бичиж,")
    print(f"  bash {Path(__file__).resolve().parent / 'build.sh'} {dest}  командаар PDF гаргана.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
