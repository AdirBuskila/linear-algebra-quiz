/* determinants, level 3: row operations and the determinant */
COURSE_LEVEL("determinants", {
  id: "C03", order: 3, icon: "🪄", title: "פעולות שורה ודטרמיננטה",
  goal: "לדעת איך כל פעולת שורה משנה את הדטרמיננטה, ולחשב דטרמיננטה בדירוג למשולשת.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>שלוש פעולות השורה משפיעות על הדטרמיננטה כך:</p>
<ul>
<li><b>החלפת שתי שורות</b>: הדטרמיננטה מחליפה סימן.</li>
<li><b>הכפלת שורה ב-$c$</b>: הדטרמיננטה מוכפלת ב-$c$.</li>
<li><b>הוספת כפולה של שורה לשורה אחרת</b>: הדטרמיננטה לא משתנה.</li>
</ul>
<p>מכאן: שתי שורות שוות או פרופורציוניות נותנות $0$, ועבור $A$ מסדר $n\times n$ מתקיים $\det(cA)=c^n\det A$, כי כל אחת מ-$n$ השורות מוכפלת ב-$c$.</p>
<div class="lesson-ex">דוגמה: $\begin{vmatrix}0&2&4\\1&1&1\\2&3&5\end{vmatrix}$. מחליפים $R_1\leftrightarrow R_2$ (סימן מתהפך), ואז $R_3\to R_3-2R_1$ נותן $\begin{vmatrix}1&1&1\\0&2&4\\0&1&3\end{vmatrix}$. מוציאים $2$ מהשורה השנייה ומבצעים $R_3\to R_3-R_2$: נשארת משולשת עם אלכסון $1,1,1$. לכן $\det=-2\cdot1=-2$.</div>
<div class="lesson-rule">🔑 מדרגים למשולשת, ובדרך סופרים: מינוס לכל החלפה, ומקדם לכל שורה שהוצאתם ממנה גורם.</div>
<div class="lesson-trap">⚠️ $\det(2A)$ אינה $2\det A$ אלא $2^n\det A$. ו-$R_i\to 3R_i-R_j$ <b>כן</b> משנה את הדטרמיננטה, פי $3$.</div>
` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`$\det A=4$, ו-$B$ התקבלה מ-$A$ בהחלפת השורה הראשונה והשלישית. מהי $\det B$ ?`,
      options: [
        { id: "a", value: "$-4$" },
        { id: "b", value: "$4$" },
        { id: "c", value: "$0$" },
        { id: "d", value: "$\\frac14$" },
      ],
      correctId: "a",
      explanation: String.raw`החלפת שתי שורות הופכת את הסימן: $\det B=-4$. $4$ מתאים להוספת כפולה של שורה, שלא משנה את הדטרמיננטה. $0$ מתקבל רק משורות תלויות, ו-$\frac14$ היא הדטרמיננטה של $A^{-1}$.`,
      recap: "החלפת שורות → מינוס." },
    { id: "C03-Q2",
      step: { type: "numeric",
        prompt: String.raw`$A$ מסדר $4\times4$ ו-$\det A=3$. חשבו את $\det(2A)$.`,
        answer: 48, tol: 0,
        explain: String.raw`$\det(2A)=2^4\det A=16\cdot3=48$. כל אחת מארבע השורות מוכפלת ב-$2$.` },
      recap: String.raw`$\det(cA)=c^n\det A$.` },
    { id: "C03-Q3",
      step: { type: "numeric",
        prompt: String.raw`$A$ מסדר $3\times3$ ו-$\det A=5$. מבצעים $R_2\to R_2+7R_1$ ואחר כך $R_3\to2R_3$. מהי הדטרמיננטה של המטריצה שהתקבלה?`,
        answer: 10, tol: 0,
        explain: String.raw`הפעולה הראשונה לא משנה את הדטרמיננטה, והשנייה מכפילה אותה ב-$2$: $5\cdot2=10$.` },
      recap: "הוספת כפולה: אין שינוי; הכפלת שורה ב-c: פי c." },
    { id: "C03-Q4",
      question: String.raw`מהי $\det\begin{pmatrix}1&2&3\\2&4&6\\5&1&7\end{pmatrix}$ ?`,
      options: [
        { id: "a", value: "$0$" },
        { id: "b", value: "$-2$" },
        { id: "c", value: "$14$" },
        { id: "d", value: "$2$" },
      ],
      correctId: "a",
      explanation: String.raw`השורה השנייה היא פי $2$ מהראשונה. $R_2\to R_2-2R_1$ לא משנה את הדטרמיננטה ויוצר שורת אפסים, ולכן $\det=0$. שאר המספרים הם תוצאה של טעות חישוב, כי אין צורך לחשב בכלל.`,
      recap: "שורות פרופורציוניות → דטרמיננטה 0." },
    { id: "C03-Q5",
      step: { type: "numeric",
        prompt: String.raw`חשבו בדירוג את $\det\begin{pmatrix}1&2&1\\2&5&3\\1&4&4\end{pmatrix}$.`,
        answer: 1, tol: 0,
        explain: String.raw`$R_2\to R_2-2R_1$ ו-$R_3\to R_3-R_1$ נותנים את השורות $(0,1,1)$ ו-$(0,2,3)$. אחר כך $R_3\to R_3-2R_2$ נותן $(0,0,1)$. אין שינוי בדטרמיננטה, והאלכסון הוא $1,1,1$: $\det=1$.` },
      recap: "מדרגים למשולשת בלי לשנות את הדטרמיננטה, וכופלים את האלכסון." },
  ],
});
