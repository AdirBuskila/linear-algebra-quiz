/* matrix_inverse, level 1: matrix operations - sum, scalar, product */
COURSE_LEVEL("matrix_inverse", {
  id: "C01", order: 1, icon: "🧱", title: "פעולות על מטריצות",
  goal: "לחבר מטריצות, לכפול בסקלר ולכפול מטריצות, ולזכור שהכפל אינו חילופי.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>מטריצה $A$ מסדר $m\times n$ היא טבלה של $m$ שורות ו-$n$ עמודות. האיבר בשורה $i$ ובעמודה $j$ מסומן $a_{ij}$.</p>
<ul>
<li><b>חיבור</b> (רק לאותו סדר) ו<b>כפל בסקלר</b>: איבר-איבר.</li>
<li><b>כפל</b> $AB$ מוגדר כשמספר העמודות של $A$ שווה למספר השורות של $B$. אם $A$ מסדר $m\times n$ ו-$B$ מסדר $n\times p$, אז $AB$ מסדר $m\times p$.</li>
<li>האיבר $(AB)_{ij}$ הוא המכפלה הסקלרית של שורה $i$ של $A$ בעמודה $j$ של $B$.</li>
<li>הכפל קיבוצי ($A(BC)=(AB)C$) ומפלג ($A(B+C)=AB+AC$), ו-$AI=IA=A$ עבור מטריצת היחידה $I$.</li>
</ul>
<div class="lesson-ex">דוגמה: $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ ו-$B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. אז $AB=\begin{pmatrix}2&1\\4&3\end{pmatrix}$ (העמודות התחלפו), אבל $BA=\begin{pmatrix}3&4\\1&2\end{pmatrix}$ (השורות התחלפו). כלומר $AB\neq BA$.</div>
<div class="lesson-rule">🔑 הכפל <b>אינו חילופי</b>. לכן $(A+B)^2=A^2+AB+BA+B^2$, ורק כש-$AB=BA$ אפשר לכתוב $2AB$.</div>
<div class="lesson-trap">⚠️ $AB=0$ לא אומר ש-$A=0$ או ש-$B=0$. למשל $\begin{pmatrix}0&1\\0&0\end{pmatrix}^2=0$.</div>
` },
  questions: [
    { id: "C01-Q1",
      question: String.raw`$A$ מסדר $2\times3$ ו-$B$ מסדר $3\times4$. מהו הסדר של $AB$ ?`,
      options: [
        { id: "a", value: String.raw`$2\times4$` },
        { id: "b", value: String.raw`$3\times3$` },
        { id: "c", value: String.raw`$4\times2$` },
        { id: "d", value: "המכפלה לא מוגדרת" },
      ],
      correctId: "a",
      explanation: String.raw`המימדים הפנימיים ($3$ ו-$3$) שווים, ולכן המכפלה מוגדרת, והסדר שלה הוא המימדים החיצוניים: $2\times4$. $3\times3$ לוקח את המימדים הפנימיים, ו-$4\times2$ הוא הסדר של $(AB)^T$ או של $B^TA^T$.`,
      recap: "(m×n)(n×p) = m×p." },
    { id: "C01-Q2",
      step: { type: "numeric",
        prompt: String.raw`$A=\begin{pmatrix}1&2\\3&-1\end{pmatrix}$ ו-$B=\begin{pmatrix}2&0\\1&5\end{pmatrix}$. מהו האיבר בשורה $2$ ובעמודה $1$ של $AB$ ?`,
        answer: 5, tol: 0,
        explain: String.raw`שורה $2$ של $A$ היא $(3,-1)$ ועמודה $1$ של $B$ היא $(2,1)$. המכפלה: $3\cdot2+(-1)\cdot1=5$.` },
      recap: String.raw`האיבר $(i,j)$ של $AB$ הוא שורה $i$ של $A$ כפול עמודה $j$ של $B$.` },
    { id: "C01-Q3",
      question: String.raw`נתון $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$. מהי $A^2$ ?`,
      options: [
        { id: "a", value: String.raw`$\begin{pmatrix}0&0\\0&0\end{pmatrix}$` },
        { id: "b", value: String.raw`$\begin{pmatrix}0&1\\0&0\end{pmatrix}$` },
        { id: "c", value: String.raw`$\begin{pmatrix}1&0\\0&1\end{pmatrix}$` },
        { id: "d", value: String.raw`$\begin{pmatrix}0&0\\0&1\end{pmatrix}$` },
      ],
      correctId: "a",
      explanation: String.raw`$(A^2)_{11}=0\cdot0+1\cdot0=0$ וגם $(A^2)_{12}=0\cdot1+1\cdot0=0$, והשורה השנייה של $A$ כולה אפס. לכן $A^2=0$ אף ש-$A\neq0$. מכפלה איבר-איבר הייתה נותנת את $A$ עצמה, וזה לא כפל מטריצות.`,
      recap: "ייתכן A² = 0 כש-A ≠ 0." },
    { id: "C01-Q4",
      question: String.raw`עבור מטריצות ריבועיות כלשהן $A$ ו-$B$ מאותו סדר, $(A+B)^2$ שווה תמיד ל:`,
      options: [
        { id: "a", value: String.raw`$A^2+AB+BA+B^2$` },
        { id: "b", value: String.raw`$A^2+2AB+B^2$` },
        { id: "c", value: String.raw`$A^2+B^2$` },
        { id: "d", value: String.raw`$A^2+2BA+B^2$` },
      ],
      correctId: "a",
      explanation: String.raw`$(A+B)(A+B)=A^2+AB+BA+B^2$ לפי חוק הפילוג. $A^2+2AB+B^2$ ו-$A^2+2BA+B^2$ נכונים רק כש-$AB=BA$. $A^2+B^2$ נכון רק כש-$AB+BA=0$.`,
      recap: "בלי חילופיות: AB + BA, לא 2AB." },
    { bankId: "19A-A-Q5c", recap: "מטריצה אלכסונית עם ±1 על האלכסון, לא שתיהן אותו סימן." },
  ],
});
