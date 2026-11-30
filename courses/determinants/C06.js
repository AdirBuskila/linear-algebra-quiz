/* determinants, level 6: the adjoint matrix and the inverse */
COURSE_LEVEL("determinants", {
  id: "C06", order: 6, icon: "🪞", title: "המטריצה המצורפת וההפכית",
  goal: "לבנות את המטריצה המצורפת מהמשלימים האלגבריים, ולחשב בעזרתה את ההפכית.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>מטריצת המשלימים $C$ מכילה במקום $(i,j)$ את $C_{ij}=(-1)^{i+j}M_{ij}$. ה<b>מצורפת</b> היא המשוחלפת שלה: $\mathrm{adj}(A)=C^T$.</p>
<ul>
<li>$A\cdot\mathrm{adj}(A)=\det A\cdot I$.</li>
<li>לכן אם $\det A\neq0$: $A^{-1}=\frac{1}{\det A}\mathrm{adj}(A)$.</li>
<li>עבור $2\times2$: $\mathrm{adj}\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.</li>
<li>$\det(\mathrm{adj}\,A)=(\det A)^{n-1}$ עבור $A$ מסדר $n$.</li>
</ul>
<div class="lesson-ex">דוגמה: איבר בודד של ההפכית. $(A^{-1})_{ij}=\frac{C_{ji}}{\det A}$, שימו לב להיפוך האינדקסים. עבור $A=\begin{pmatrix}2&1&0\\1&1&0\\0&0&1\end{pmatrix}$ מתקבל $\det A=1$, ו-$(A^{-1})_{12}=C_{21}=-\begin{vmatrix}1&0\\0&1\end{vmatrix}=-1$.</div>
<div class="lesson-rule">🔑 השיטה נוחה במיוחד כשיש פרמטר: את ההפכית מקבלים כנוסחה בפרמטר, עבור כל ערך שבו $\det A\neq0$.</div>
<div class="lesson-trap">⚠️ לא לשכוח לשחלף: האיבר $(i,j)$ של $\mathrm{adj}(A)$ הוא $C_{ji}$ ולא $C_{ij}$. ולא לשכוח את הסימנים של לוח השחמט.</div>
` },
  questions: [
    { id: "C06-Q1",
      question: String.raw`מהי $\mathrm{adj}\begin{pmatrix}4&1\\2&3\end{pmatrix}$ ?`,
      options: [
        { id: "a", value: String.raw`$\begin{pmatrix}3&-1\\-2&4\end{pmatrix}$` },
        { id: "b", value: String.raw`$\begin{pmatrix}3&-2\\-1&4\end{pmatrix}$` },
        { id: "c", value: String.raw`$\begin{pmatrix}\frac{3}{10}&-\frac{1}{10}\\-\frac{2}{10}&\frac{4}{10}\end{pmatrix}$` },
        { id: "d", value: String.raw`$\begin{pmatrix}3&1\\2&4\end{pmatrix}$` },
      ],
      correctId: "a",
      explanation: String.raw`עבור $2\times2$ מחליפים את איברי האלכסון ומשנים סימן לשני האחרים: $\begin{pmatrix}3&-1\\-2&4\end{pmatrix}$. $\begin{pmatrix}3&-2\\-1&4\end{pmatrix}$ היא מטריצת המשלימים בלי שחלוף. המטריצה עם המכנה $10$ היא כבר ההפכית, כלומר המצורפת חלקי $\det=10$. $\begin{pmatrix}3&1\\2&4\end{pmatrix}$ שוכחת את הסימנים.`,
      recap: "adj = משוחלפת מטריצת המשלימים." },
    { id: "C06-Q2",
      step: { type: "numeric",
        prompt: String.raw`$A=\begin{pmatrix}2&1&0\\1&1&0\\0&0&1\end{pmatrix}$. מהו האיבר בשורה $2$ ובעמודה $2$ של $A^{-1}$ ?`,
        answer: 2, tol: 0,
        explain: String.raw`$\det A=1\cdot(2\cdot1-1\cdot1)=1$. $(A^{-1})_{22}=C_{22}=+\begin{vmatrix}2&0\\0&1\end{vmatrix}=2$. בדיקה: ההפכית היא $\begin{pmatrix}1&-1&0\\-1&2&0\\0&0&1\end{pmatrix}$.` },
      recap: String.raw`$\left(A^{-1}\right)_{ij}=\frac{C_{ji}}{\det A}$.` },
    { id: "C06-Q3",
      question: String.raw`$A$ מסדר $3\times3$ ו-$\det A\neq0$. איזה איבר עומד במקום $(1,3)$ של $\mathrm{adj}(A)$ ?`,
      options: [
        { id: "a", value: String.raw`$C_{31}$` },
        { id: "b", value: String.raw`$C_{13}$` },
        { id: "c", value: String.raw`$M_{31}$ בלי סימן` },
        { id: "d", value: String.raw`$a_{31}$` },
      ],
      correctId: "a",
      explanation: String.raw`$\mathrm{adj}(A)=C^T$, ולכן במקום $(1,3)$ עומד $C_{31}$. $C_{13}$ שוכח את השחלוף. כאן $C_{31}=(+1)M_{31}$ כי $3+1$ זוגי, אבל ככלל הסימן נדרש. $a_{31}$ הוא איבר של $A$, לא של המצורפת.`,
      recap: "adj(A) במקום (i, j) = Cji." },
    { id: "C06-Q4",
      step: { type: "numeric",
        prompt: String.raw`$A$ מסדר $3\times3$ ו-$\det A=3$. חשבו את $\det(\mathrm{adj}\,A)$.`,
        answer: 9, tol: 0,
        explain: String.raw`מ-$A\,\mathrm{adj}(A)=3I$: $\det A\cdot\det(\mathrm{adj}\,A)=3^3$, כלומר $3\det(\mathrm{adj}\,A)=27$ ו-$\det(\mathrm{adj}\,A)=9=(\det A)^{2}$.` },
      recap: String.raw`$\det(\mathrm{adj}\,A)=(\det A)^{n-1}$.` },
    { bankId: "19A-A-Q5b", recap: String.raw`$\det A=7$, ולכן $A^{-1}=\frac17\mathrm{adj}(A)$.` },
    { bankId: "20A-A-Q3b", recap: "תשעה משלימים, משחלפים, ומחלקים ב-det = 2." },
  ],
});
