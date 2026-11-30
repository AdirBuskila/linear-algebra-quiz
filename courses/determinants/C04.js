/* determinants, level 4: multiplicativity, transpose, inverse */
COURSE_LEVEL("determinants", {
  id: "C04", order: 4, icon: "✳️", title: "תכונות: מכפלה, שחלוף והפכית",
  goal: "לחשב דטרמיננטה של ביטוי במטריצות בעזרת כפליות, שחלוף, הפכית וכפל בסקלר.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>עבור מטריצות ריבועיות מסדר $n$:</p>
<ul>
<li>$\det(AB)=\det A\cdot\det B$, ולכן $\det(A^k)=(\det A)^k$.</li>
<li>$\det(A^T)=\det A$.</li>
<li>$A$ הפיכה בדיוק כש-$\det A\neq0$, ואז $\det(A^{-1})=\frac{1}{\det A}$.</li>
<li>$\det(cA)=c^n\det A$.</li>
</ul>
<div class="lesson-ex">דוגמה: $A$ ו-$B$ מסדר $3\times3$ עם $\det A=2$ ו-$\det B=-1$. אז $\det\left(2A^{-1}B^TA^2\right)=2^3\cdot\frac12\cdot(-1)\cdot2^2=-16$.</div>
<div class="lesson-rule">🔑 מפרקים את הביטוי לגורמים, מחשבים דטרמיננטה לכל גורם, וכופלים. הסקלר יוצא בחזקת $n$.</div>
<div class="lesson-trap">⚠️ אין כלל לסכום: בדרך כלל $\det(A+B)\neq\det A+\det B$. ובמשוואה כמו $2AB=-3I$ גם הצד הימני מקבל חזקה: $\det(-3I)=(-3)^n$.</div>
` },
  questions: [
    { id: "C04-Q1",
      step: { type: "numeric",
        prompt: String.raw`$A$ ו-$B$ מסדר $3\times3$ עם $\det A=2$ ו-$\det B=-1$. חשבו את $\det\left(A^2B^{-1}\right)$.`,
        answer: -4, tol: 0,
        explain: String.raw`$\det(A^2)=2^2=4$ וגם $\det(B^{-1})=\frac{1}{-1}=-1$, ולכן $4\cdot(-1)=-4$.` },
      recap: "det של מכפלה = מכפלת הדטרמיננטות." },
    { id: "C04-Q2",
      question: String.raw`$A$ ו-$B$ מסדר $2\times2$ עם $\det A=\det B=1$. מה אפשר לומר על $\det(A+B)$ ?`,
      options: [
        { id: "a", value: "היא לא נקבעת רק מהנתונים האלה" },
        { id: "b", value: "$\\det(A+B)=2$" },
        { id: "c", value: "$\\det(A+B)=1$" },
        { id: "d", value: "$\\det(A+B)=4$" },
      ],
      correctId: "a",
      explanation: String.raw`עבור $A=B=I$ מתקבל $\det(2I)=4$, ועבור $A=I$ ו-$B=-I$ (גם לה דטרמיננטה $1$ בסדר $2$) מתקבל $\det(0)=0$. שתי דוגמאות עם אותם נתונים ותוצאות שונות, ולכן אין נוסחה לסכום. $2$ הוא "$\det A+\det B$", שאינו כלל נכון.`,
      recap: "אין כלל ל-det(A + B)." },
    { bankId: "19A-A-Q5d", recap: String.raw`$3^5$ מהסקלר, ואז כל גורם בנפרד; $\det C^T$ ו-$\det C^{-1}$ מתבטלים.` },
    { bankId: "22A-B-Q1b", recap: "det(2AB) = det(−3I) = 3⁴ ≠ 0." },
    { bankId: "22A-B-Q1c", recap: "2⁴ · 2 · det B = 3⁴." },
    { bankId: "22A-B-Q1d", recap: String.raw`$\det\left(B^{-1}\right)=\frac{1}{\det B}$.` },
  ],
});
