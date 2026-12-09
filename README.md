# МКУТ дипломын тайлан бичих skill — Хэрэглэх заавар

МУИС-ийн Мэдээлэл, компьютерын ухааны тэнхимийн албан ёсны дипломын ажлын **XeLaTeX загварыг** AI agent (Claude Code г.м.)-ээр бөглүүлж, тайлангаа монголоор бичүүлж, PDF болгох skill.

## 1. Юу хийдэг вэ
1. Таны сэдэв, зохиогч, удирдагч зэрэг мэдээллийг асууна
2. Загвараас шинэ төсөл үүсгэнэ (нүүр, зохиогчийн баталгаа, гарчиг, жагсаалтууд автоматаар)
3. Бүлгийн төлөвлөгөө санал болгоно, та батална
4. Таны материал (код, тэмдэглэл, өгөгдөл)-д тулгуурлан бүлгүүдийг бичнэ
5. `main.pdf` гаргаж, алдаа, дутуу зүйлийг шалгана

> **Анхаар:** Agent зөвхөн таны өгсөн материалаас ноорог бичнэ. Үр дүн, ишлэл, дүгнэлтийг заавал өөрөө шалга, удирдагчтайгаа зөвлө. Ажил таных байх ёстой (Зохиогчийн баталгаа).

## 2. Суулгах

### Claude Code
Skill хавтсыг хувийн skills хавтсанд хуулна:
```bash
mkdir -p ~/.claude/skills
cp -R mkut-thesis-report ~/.claude/skills/
```
Эсвэл зөвхөн нэг төсөлд: `<төсөл>/.claude/skills/mkut-thesis-report`.
Claude Code-ыг дахин эхлүүлнэ.

### Claude desktop / claude.ai
`mkut-thesis-report.zip` файлыг Settings → Capabilities (Skills) хэсгээс upload хийнэ.

### Бусад agent
`SKILL.md`-ийг системийн заавар болгон өгч, `scripts/`, `assets/`, `references/` хавтсыг agent-д хүртээмжтэй байрлуулна.

## 3. Орчин бэлдэх (PDF гаргахад)
Шаардлагатай: **XeLaTeX** (бүрэн TeX Live / MacTeX / MiKTeX), Python 3, фонт **Times New Roman**, **Arial**.

| Орчин | Суулгах |
|---|---|
| macOS | `brew install --cask mactex-no-gui` (бүрэн, ~5GB). Хөнгөн `basictex` бол дутуу багцыг `tlmgr install ...`-ээр нэмнэ |
| Windows | MiKTeX (багцыг автоматаар татна) эсвэл TeX Live |
| Linux | `sudo apt install texlive-full` + `ttf-mscorefonts-installer` (эсвэл `main.tex`-д Liberation фонт) |
| Суулгахгүй | [Overleaf](https://www.overleaf.com): төслийг upload → Menu → Compiler = **XeLaTeX** |

`basictex` дээр шаардлагатай нэмэлт багцууд:
```bash
sudo tlmgr install was greek-fontenc algorithms algorithmicx import nomencl subfiles tocloft realscripts xltxtra xunicode tipa
```
(`upgreek` нь `was` багцад ордог.)

## 4. Хэрэглэх

Agent-д ингэж хэлнэ:
> "МКУТ дипломын тайлангийн skill ашиглаад миний дипломын ажлын тайланг бичье. Сэдэв: ..., төсөл: /зам/төсөл"

Agent дараахыг асууна: сэдэв (монгол/англи), нэр, СиСи дугаар, удирдагч, огноо, ажлын төрөл, материалын байршил. Хариулсны дараа төлөвлөгөө гаргана → та батална → бичнэ → PDF гаргана.

Сайн үр дүнд хүрэх зөвлөгөө:
- Кодын репо/хавтсыг заавал өг; README, зураг, диаграм, тест үр дүнг агуулсан байвал сайн
- Бүлэг бүрийг хамт хянаж, "энэ хэсгийг дэлгэрүүл/товчил/өөрчил" гэж засуул
- Ашиглах ном, өгүүллээ өөрөө өг (agent ишлэл зохиохгүй)

## 5. Гараар ажиллуулах (agent-гүйгээр)
```bash
python3 scripts/init_report.py ~/thesis \
  --title "Сэдэв" --title-en "Topic" \
  --author "Овог Нэр" --supervisor "Др. Б.Бат" --sisi-id "22B1NUM0001" \
  --date "2026 оны 5 дугаар сар"
bash scripts/build.sh ~/thesis
```
Сонголтууд: `--cosupervisor`, `--author-short`, `--program`, `--degree`, `--department`, `--faculty`, `--university`, `--city`.

## 6. Төслийн бүтэц
```
thesis/
├─ main.tex          # мэдээлэл + бүх файлыг холбоно (preamble-ийг бүү засна)
├─ abstract.tex      # УДИРТГАЛ
├─ chapters/ch01.tex ... # бүлгүүд (нэмэх: main.tex-д \include)
├─ conclusion.tex    # ДҮГНЭЛТ
├─ bibliography.tex  # НОМ ЗҮЙ (\bibitem)
├─ appendix.tex      # ХАВСРАЛТ
├─ dics.sty, main-pre.tex   # албан ёсны формат (бүү засна)
└─ images/           # зургууд (өөрөө үүсгэнэ)
```

## 7. Түгээмэл асуулт
- **Хамтран удирдагч байхгүй:** `--cosupervisor` өгөхгүй. Нүүр хуудсанд "Хамтран удирдагч" мөр хоосон үлдэнэ; хэрэггүй бол `dics.sty` дотрох тэр мөрийг устгана.
- **Алдаа гарлаа:** `build.log` болон `references/troubleshooting.md`-г үз.
- **Сургууль, тэнхим өөр:** `--university --faculty --department` флагаар өөрчилнө.
- **Хуудас, захын зай өөрчилж болох уу:** Албан ёсны формат тул өөрчлөхгүй.

## 8. Skill-ийн бүтэц
```
mkut-thesis-report/
├─ SKILL.md          # agent-ийн ажлын заавар
├─ README.md         # энэ баримт
├─ scripts/          # init_report.py, build.sh
├─ assets/template/  # загвар
├─ assets/examples/  # анхны заавар загвар, жишээ зураг/код
└─ references/       # бичих удирдамж, бүтэц, LaTeX хэсгүүд, алдаа засах
```
