/* matrix_inverse, level 5: elementary matrices */
COURSE_LEVEL("matrix_inverse", {
  id: "C05", order: 5, icon: "🧬", title: "מטריצות אלמנטריות",
  goal: "לבנות מטריצה אלמנטרית לפעולת שורה, להפוך אותה, ולתאר דירוג ככפל במטריצות אלמנטריות.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p><b>מטריצה אלמנטרית</b> $E$ היא מה שמתקבל מ-$I$ אחרי פעולת שורה אחת. הכפל $EA$ מבצע את אותה פעולת שורה על $A$.</p>
<ul>
<li>החלפת שורות $R_i\leftrightarrow R_j$: ההפכית היא אותה החלפה.</li>
<li>הכפלת שורה $R_i\to cR_i$ עם $c\neq0$: ההפכית היא $R_i\to\frac1cR_i$.</li>
<li>$R_i\to R_i+cR_j$: ההפכית היא $R_i\to R_i-cR_j$.</li>
</ul>
<p>דירוג $A$ לצורה מדורגת $R$ בפעולות $E_1$ ואחר כך $E_2$ וכן הלאה עד $E_k$ הוא בדיוק $E_k\cdots E_2E_1A=R$. כל אלמנטרית הפיכה, ולכן $A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}R$.</p>
<div class="lesson-ex">דוגמה ב-$3\times3$: לפעולה $R_3\to R_3+2R_1$ מתאימה $E=\begin{pmatrix}1&0&0\\0&1&0\\2&0&1\end{pmatrix}$ (מבצעים אותה על $I$), וההפכית $E^{-1}=\begin{pmatrix}1&0&0\\0&1&0\\-2&0&1\end{pmatrix}$.</div>
<div class="lesson-rule">🔑 כפל <b>משמאל</b> באלמנטרית הוא פעולת <b>שורה</b>. כפל מימין פועל על העמודות.</div>
<div class="lesson-trap">⚠️ כדי לכתוב את $A$ עצמה (ולא את $R$) כמכפלה, משתמשים ב<b>הפכיות</b> של האלמנטריות ובסדר הפוך. זאת הטעות שבגללה פתרונות רשמיים נכתבים לפעמים עם תיקון.</div>
` },
  questions: [
    { id: "C05-Q1",
      question: String.raw`איזו מטריצה אלמנטרית מסדר $3\times3$ מבצעת את הפעולה $R_3\to R_3-2R_1$ ?`,
      options: [
        { id: "a", value: String.raw`$\begin{pmatrix}1&0&0\\0&1&0\\-2&0&1\end{pmatrix}$` },
        { id: "b", value: String.raw`$\begin{pmatrix}1&0&-2\\0&1&0\\0&0&1\end{pmatrix}$` },
        { id: "c", value: String.raw`$\begin{pmatrix}1&0&0\\0&1&0\\2&0&1\end{pmatrix}$` },
        { id: "d", value: String.raw`$\begin{pmatrix}-2&0&0\\0&1&0\\0&0&1\end{pmatrix}$` },
      ],
      correctId: "a",
      explanation: String.raw`מבצעים את הפעולה על $I$: לשורה השלישית $(0,0,1)$ מוסיפים $-2(1,0,0)$ ומקבלים $(-2,0,1)$. המטריצה עם $-2$ בפינה הימנית העליונה מבצעת $R_1\to R_1-2R_3$. זו עם $+2$ מבצעת $R_3\to R_3+2R_1$, היא ההפכית. $\begin{pmatrix}-2&0&0\\0&1&0\\0&0&1\end{pmatrix}$ מכפילה את השורה הראשונה ב-$-2$.`,
      recap: "אלמנטרית = הפעולה מבוצעת על I." },
    { id: "C05-Q2",
      question: String.raw`מהי ההפכית של $E=\begin{pmatrix}1&0\\3&1\end{pmatrix}$ ?`,
      options: [
        { id: "a", value: String.raw`$\begin{pmatrix}1&0\\-3&1\end{pmatrix}$` },
        { id: "b", value: String.raw`$\begin{pmatrix}1&-3\\0&1\end{pmatrix}$` },
        { id: "c", value: String.raw`$\begin{pmatrix}1&0\\\frac13&1\end{pmatrix}$` },
        { id: "d", value: String.raw`$\begin{pmatrix}1&0\\3&1\end{pmatrix}$` },
      ],
      correctId: "a",
      explanation: String.raw`$E$ מבצעת $R_2\to R_2+3R_1$, וההפך הוא $R_2\to R_2-3R_1$, כלומר $\begin{pmatrix}1&0\\-3&1\end{pmatrix}$. בדיקה: המכפלה היא $I$. $\begin{pmatrix}1&-3\\0&1\end{pmatrix}$ פועלת על השורה הראשונה. $\frac13$ מתאים להפכית של הכפלת שורה, לא של הוספת כפולה. $E$ עצמה אינה ההפכית של עצמה, כי $E^2$ מוסיפה $6R_1$.`,
      recap: String.raw`ההפכית של $R_i\to R_i+cR_j$ היא $R_i\to R_i-cR_j$.` },
    { id: "C05-Q3",
      question: String.raw`$E=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}$ ו-$A$ מסדר $3\times3$. מה עושה הכפל $EA$ ?`,
      options: [
        { id: "a", value: "מחליף את השורה הראשונה והשנייה של $A$" },
        { id: "b", value: "מחליף את העמודה הראשונה והשנייה של $A$" },
        { id: "c", value: "מחליף את השורה הראשונה והשלישית של $A$" },
        { id: "d", value: "משחלף את $A$" },
      ],
      correctId: "a",
      explanation: String.raw`$E$ התקבלה מ-$I$ בהחלפת $R_1$ ו-$R_2$, וכפל משמאל מבצע את אותה פעולת שורה על $A$. החלפת העמודות היא הכפל מימין $AE$. החלפת השורה הראשונה והשלישית דורשת אלמנטרית אחרת, ושחלוף אינו פעולת שורה.`,
      recap: "EA = פעולת שורה; AE = פעולת עמודה." },
    { id: "C05-Q4",
      step: { type: "numeric",
        prompt: String.raw`$E=\begin{pmatrix}1&0&0\\0&5&0\\0&0&1\end{pmatrix}$. מהו האיבר בשורה $2$ ובעמודה $2$ של $E^{-1}$ ?`,
        answer: 0.2, tol: 0.001,
        explain: String.raw`$E$ מכפילה את $R_2$ ב-$5$, וההפכית מכפילה ב-$\frac15=0.2$.` },
      recap: String.raw`ההפכית של $R_i\to cR_i$ היא $R_i\to\frac1cR_i$.` },
    { bankId: "21B-B-Q1a", recap: String.raw`מדרגים בשלוש פעולות, ואז $A=E_1^{-1}E_2^{-1}E_3^{-1}R$.` },
  ],
});
