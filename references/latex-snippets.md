# LaTeX хэсгүүд (энэ загварт шалгагдсан)

Үнэ цэнэтэй жишээнүүд `assets/examples/original-tutorial-main.tex`-д бий. Compile: **XeLaTeX** (pdfLaTeX биш).

## Бүтэц
```latex
\chapter{Бүлгийн нэр}
\section{Дэд бүлэг}
\subsection{Дэд дэд бүлэг}      % секцийн дугаарлалт 2 түвшин хүртэл
```
Шинэ мөр/цогцолбор: хоосон мөр үлдээнэ. `\\` зөвхөн шаардлагатай үед.

## Хэлбэржилт
`\textbf{тод}` `\textit{налуу}` `\underline{доогуур зураас}` `\texttt{код}` `\url{https://...}`
Тусгай тэмдэгтүүд: `\% \& \_ \# \$ \{ \}`

## Жагсаалт
```latex
\begin{itemize} \item ... \end{itemize}
\begin{enumerate} \item ... \end{enumerate}
```

## Зураг (нэр доор, label заавал)
```latex
\begin{figure}[h]
\centering
\includegraphics[width=0.8\textwidth]{images/arch.png}
\caption{Системийн архитектур}
\label{fig:arch}
\end{figure}
```
Бичвэрт: `Зураг \ref{fig:arch}`. Зургийг `images/` хавтсанд хадгалж, вектор формат (pdf/svg→pdf) илүү.

## Хүснэгт (нэр дээр)
```latex
\begin{table}[h]
\centering
\caption{Үр дүнгийн харьцуулалт}
\label{tab:result}
\begin{tabular}{|l|c|c|}
\hline
\textbf{Арга} & \textbf{Нарийвчлал} & \textbf{Хугацаа} \\ \hline
A & 0.91 & 12 мс \\ \hline
\end{tabular}
\end{table}
```
Хүснэгт үүсгэгч: https://www.tablesgenerator.com/

## Код
```latex
\begin{lstlisting}[language=Python, caption=Жишээ код, frame=single]
print("hello")
\end{lstlisting}
\lstinputlisting[language=C, firstline=1, lastline=10, caption=Файлаас]{src/hello.c}
```
Код доторх кирилл тэмдэгт алдаа өгвөл коммент/мөрийг англиар бич эсвэл хавсралтад файлаас оруул.

## Алгоритм (хийсвэр код)
```latex
\begin{megaalgorithm}
\caption{Алгоритмын нэр}\label{alg:x}
\begin{algorithmic}[1]
\Function{traverse}{$parentId$}\Comment{тайлбар}
\State $n \gets 0$
\If{$n == 0$} \State \textbf{return} \EndIf
\For{$i = 0$ \textbf{to} $n$} \State \Call{traverse}{$i$} \EndFor
\EndFunction
\end{algorithmic}
\end{megaalgorithm}
```

## Томьёо
`$x^2$` мөр доторх, `\begin{equation} ... \label{eq:a} \end{equation}` тусдаа, `\eqref{eq:a}`-аар заана.

## Ишлэл, зүүлт
- `bibliography.tex`: `\bibitem{key} Зохиогч, Гарчиг, Хэвлэлийн газар, Он, \url{...}`
- Бичвэрт: `... \cite{key}`
- Зүүлт: `\footnote{Тайлбар}`

## Шинэ бүлэг нэмэх
`chapters/ch04.tex` үүсгээд `main.tex` дотор `\include{chapters/ch03}`-ийн дараа `\include{chapters/ch04}` нэм.

## Дутуу байгаа мэдээлэл
`% TODO: ...` коммент үлдээнэ (build.sh үлдсэн TODO-г жагсаана). Зохиомол өгөгдөл бүү бич.
