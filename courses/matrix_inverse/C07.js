/* matrix_inverse, level 7: the inverse as a product of elementary matrices */
COURSE_LEVEL("matrix_inverse", {
  id: "C07", order: 7, icon: "🧩", title: "ההפכית כמכפלת מטריצות אלמנטריות",
  goal: "לכתוב את ההפכית, ואת המטריצה עצמה, כמכפלה של מטריצות אלמנטריות בסדר הנכון.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>אם הדירוג של $A$ ל-$I$ השתמש בפעולות $E_1$ ואחר כך $E_2$ וכן הלאה עד $E_k$, אז $E_k\cdots E_2E_1A=I$. מכאן:</p>
$$A^{-1}=E_k\cdots E_2E_1$$
<p>ובהיפוך של שני האגפים:</p>
$$A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}$$
<p>הפעולה <b>האחרונה</b> עומדת <b>הכי משמאל</b> ב-$A^{-1}$.</p>
<div class="lesson-ex">דוגמה: $A=\begin{pmatrix}1&2\\3&7\end{pmatrix}$ דורגה ב-$R_2\to R_2-3R_1$ ואחר כך ב-$R_1\to R_1-2R_2$. כלומר $E_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix}$ ו-$E_2=\begin{pmatrix}1&-2\\0&1\end{pmatrix}$, ו-$A^{-1}=E_2E_1=\begin{pmatrix}7&-2\\-3&1\end{pmatrix}$. ואת $A$ עצמה: $A=E_1^{-1}E_2^{-1}=\begin{pmatrix}1&0\\3&1\end{pmatrix}\begin{pmatrix}1&2\\0&1\end{pmatrix}$.</div>
<div class="lesson-rule">🔑 שאלת מבחן טיפוסית: "מצאו את $A^{-1}$ וכתבו אותה כמכפלה של אלמנטריות". מדרגים את $(A|I)$ פעם אחת, רושמים לכל פעולה את האלמנטרית שלה, וכותבים אותן מהאחרונה לראשונה.</div>
<div class="lesson-trap">⚠️ $E_1E_2\cdots E_k$ (סדר הביצוע משמאל לימין) היא טעות: בדרך כלל זו לא $A^{-1}$. ובכתיבת $A$ צריך את ההפכיות, לא את האלמנטריות עצמן.</div>
` },
  questions: [
    { id: "C07-Q1",
      question: String.raw`$A$ דורגה ל-$I$ בפעולה $E_1$ ואחריה בפעולה $E_2$. מהי $A^{-1}$ ?`,
      options: [
        { id: "a", value: String.raw`$E_2E_1$` },
        { id: "b", value: String.raw`$E_1E_2$` },
        { id: "c", value: String.raw`$E_1^{-1}E_2^{-1}$` },
        { id: "d", value: String.raw`$E_2^{-1}E_1^{-1}$` },
      ],
      correctId: "a",
      explanation: String.raw`$E_2E_1A=I$, ולכן $A^{-1}=E_2E_1$. $E_1E_2$ היא סדר הפעולות הפוך. $E_1^{-1}E_2^{-1}$ היא $A$ עצמה, ו-$E_2^{-1}E_1^{-1}$ היא ההפכית של $E_1E_2$.`,
      recap: String.raw`$A^{-1}=E_k\cdots E_1$ והפעולה האחרונה משמאל.` },
    { id: "C07-Q2",
      question: String.raw`$A$ דורגה ל-$I$ בפעולה $E_1$ ואחריה בפעולה $E_2$. איך כותבים את $A$ כמכפלה של אלמנטריות?`,
      options: [
        { id: "a", value: String.raw`$A=E_1^{-1}E_2^{-1}$` },
        { id: "b", value: String.raw`$A=E_2^{-1}E_1^{-1}$` },
        { id: "c", value: String.raw`$A=E_2E_1$` },
        { id: "d", value: String.raw`$A=E_1E_2$` },
      ],
      correctId: "a",
      explanation: String.raw`$A=(A^{-1})^{-1}=(E_2E_1)^{-1}=E_1^{-1}E_2^{-1}$. $E_2^{-1}E_1^{-1}$ מתהפך בסדר הלא נכון. $E_2E_1$ היא $A^{-1}$, ו-$E_1E_2$ אינה קשורה ל-$A$ בדרך כלל.`,
      recap: String.raw`$A=E_1^{-1}\cdots E_k^{-1}$.` },
    { id: "C07-Q3",
      step: { type: "numeric",
        prompt: String.raw`$E_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix}$ ו-$E_2=\begin{pmatrix}1&-2\\0&1\end{pmatrix}$. מהו האיבר בשורה $1$ ובעמודה $1$ של $E_2E_1$ ?`,
        answer: 7, tol: 0,
        explain: String.raw`שורה $1$ של $E_2$ היא $(1,-2)$ ועמודה $1$ של $E_1$ היא $(1,-3)$: $1\cdot1+(-2)(-3)=7$. כצפוי, $E_2E_1=\begin{pmatrix}7&-2\\-3&1\end{pmatrix}$ היא ההפכית של $\begin{pmatrix}1&2\\3&7\end{pmatrix}$.` },
      recap: "מכפלת האלמנטריות מהאחרונה לראשונה נותנת את ההפכית." },
    { bankId: "22A-A-Q3b", recap: String.raw`$E_4E_3E_2E_1A=I$, ולכן $A^{-1}=E_4E_3E_2E_1$.` },
    { bankId: "23A-A-Q3b", recap: "כותבים את האלמנטריות מהפעולה האחרונה לראשונה." },
    { bankId: "21A-B-Q3a", recap: "מדרגים (A|I), ולכל פעולה רושמים את האלמנטרית שלה." },
  ],
});
