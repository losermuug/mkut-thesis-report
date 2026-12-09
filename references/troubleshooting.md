# Алдаа засах

| Шинж тэмдэг | Шалтгаан / Засвар |
|---|---|
| `File 'xxx.sty' not found` | Дутуу багц. `tlmgr install <багц>`; MacTeX/TeX Live бүрэн хувилбар аль хэдийн бүгдийг агуулна. Basic хувилбарт: `upgreek`→багц `was`, `puenc-greek.def`→`greek-fontenc`, `algorithm`→`algorithms`, `algpseudocode`→`algorithmicx`, `import`, `nomencl`, `subfiles`, `tocloft`, `realscripts`, `xltxtra`, `xunicode`, `tipa`. |
| `The font "Times New Roman" cannot be found` | Linux дээр фонт байхгүй. `main.tex`-д `\setmainfont{Liberation Serif}` (эсвэл `TeX Gyre Termes`) болгож, `\setsansfont{Liberation Sans}`. |
| Ишлэл `[?]`, `Reference undefined` | Дахин build хий (3 удаа). Label/bibitem түлхүүрийн нэрийг шалга. |
| `Missing character` | Фонтод байхгүй тэмдэгт (emoji, тусгай тэмдэг). Орлуулах эсвэл арилга. |
| `Undefined control sequence` | Командын нэр буруу эсвэл `\_`, `\%` escape хийгээгүй. |
| `Runaway argument` / `Missing }` | `{}` хаалт тэнцэхгүй. Алдааны мөр дээрх `.tex`-ийг шалга. |
| `File 'images/x.png' not found` | Зургийн зам main.tex-ээс харьцангуй. Файлын нэр, том/жижиг үсгийг шалга. |
| `Overfull \hbox` | Мөр хэт урт (ихэвчлэн URL, код). Анхааруулга, ихэнхдээ хамаагүй. `\url{}` эсвэл `breaklines` ашигла. |
| Нүүр хуудасны `Overfull` (main-pre) | Загварын анхны ёс; үл тоо. |
| Overleaf | Menu → Compiler → **XeLaTeX** сонго. |
