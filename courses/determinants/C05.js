/* determinants, level 5: invertibility with a parameter */
COURSE_LEVEL("determinants", {
  id: "C05", order: 5, icon: "🎚️", title: "הפיכות עם פרמטר",
  goal: "למצוא את ערכי הפרמטר שעבורם מטריצה הפיכה: דטרמיננטה כפולינום, פירוק, והוצאת השורשים.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>$A$ הפיכה בדיוק כש-$\det A\neq0$. כשיש פרמטר:</p>
<ul>
<li>מחשבים את $\det A$ כפולינום בפרמטר. כדאי קודם לבצע פעולות שורה שלא משנות את הדטרמיננטה כדי ליצור אפסים.</li>
<li>מפרקים לגורמים ומוצאים את השורשים.</li>
<li>התשובה: $A$ הפיכה לכל ערך <b>חוץ</b> מהשורשים.</li>
</ul>
<div class="lesson-ex">דוגמה: $A=\begin{pmatrix}1&1&1\\1&a&1\\1&1&a\end{pmatrix}$. מבצעים $R_2\to R_2-R_1$ ו-$R_3\to R_3-R_1$ ומקבלים משולשת עם אלכסון $1$ ו-$a-1$ ו-$a-1$. לכן $\det A=(a-1)^2$, ו-$A$ הפיכה לכל $a\neq1$.</div>
<div class="lesson-rule">🔑 אותה שיטה עובדת גם עם פרמטר מרוכב: פותרים $\det A=0$ מעל $\mathbb{C}$ ומוציאים את כל הפתרונות.</div>
<div class="lesson-trap">⚠️ אל תחלקו שורה בביטוי עם פרמטר (כמו $a-1$) בלי לבדוק בנפרד את המקרה שבו הוא אפס. עדיף לפרק את הדטרמיננטה ולא לחלק.</div>
` },
  questions: [
    { id: "C05-Q1",
      question: String.raw`עבור אילו ערכי $a$ המטריצה $\begin{pmatrix}a&2\\2&a\end{pmatrix}$ הפיכה?`,
      options: [
        { id: "a", value: String.raw`$a\neq\pm2$` },
        { id: "b", value: String.raw`$a\neq2$` },
        { id: "c", value: String.raw`$a\neq0$` },
        { id: "d", value: String.raw`$a=\pm2$` },
      ],
      correctId: "a",
      explanation: String.raw`$\det=a^2-4=(a-2)(a+2)$, והוא מתאפס ב-$a=2$ וב-$a=-2$. לכן הפיכה לכל $a\neq\pm2$. $a\neq2$ שוכח את השורש השלילי. $a\neq0$ בודק את האלכסון במקום את הדטרמיננטה. $a=\pm2$ הם בדיוק הערכים שבהם היא **לא** הפיכה.`,
      recap: "הפיכה ⇔ det ≠ 0: מוציאים את כל השורשים." },
    { id: "C05-Q2",
      step: { type: "numeric",
        prompt: String.raw`עבור איזה ערך של $k$ המטריצה $\begin{pmatrix}1&2&0\\0&1&k\\1&0&2\end{pmatrix}$ אינה הפיכה?`,
        answer: -1, tol: 0,
        explain: String.raw`פיתוח לפי השורה הראשונה: $1\cdot(1\cdot2-k\cdot0)-2\cdot(0\cdot2-k\cdot1)+0=2+2k$. מתאפס ב-$k=-1$.` },
      recap: "מאפסים את הדטרמיננטה ופותרים לפרמטר." },
    { bankId: "19A-A-Q5a", recap: "det = −(a² + 4a − 12), ולכן a ≠ −6, 2." },
    { bankId: "20B-A-Q4a", recap: "פיתוח לפי השורה השלישית: 4(a − 2)(a − 1)." },
    { bankId: "21B-B-Q3a", recap: "פעולות שורה קודם, ואז פירוק: −(k + 1)(k − 1)³." },
    { bankId: "20A-A-Q3a", recap: "det = −2a(a − 2), ולכן a ≠ 0, 2." },
  ],
});
