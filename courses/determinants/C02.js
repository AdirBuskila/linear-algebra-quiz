/* determinants, level 2: expansion along any row or column, triangular matrices */
COURSE_LEVEL("determinants", {
  id: "C02", order: 2, icon: "🧭", title: "פיתוח לפי כל שורה ועמודה",
  goal: "לבחור את השורה או העמודה עם הכי הרבה אפסים, ולחשב מיד דטרמיננטה של מטריצה משולשת.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>אפשר לפתח לפי <b>כל</b> שורה או עמודה, עם אותו לוח סימנים, והתוצאה תמיד אותה דטרמיננטה. לכן בוחרים את השורה או העמודה עם הכי הרבה אפסים.</p>
<ul>
<li>מטריצה <b>משולשת</b> (עליונה או תחתונה) ובפרט אלכסונית: הדטרמיננטה היא מכפלת איברי האלכסון.</li>
<li>שורה או עמודה של אפסים: הדטרמיננטה $0$.</li>
<li>$\det(A^T)=\det A$, ולכן כל מה שנכון לשורות נכון גם לעמודות.</li>
</ul>
<div class="lesson-ex">דוגמה: ב-$A=\begin{pmatrix}1&5&2\\0&3&0\\4&7&1\end{pmatrix}$ בשורה השנייה יש איבר אחד שאינו אפס, במקום $(2,2)$ שהסימן שלו $+$. לכן $\det A=3\cdot\begin{vmatrix}1&2\\4&1\end{vmatrix}=3\cdot(1-8)=-21$.</div>
<div class="lesson-rule">🔑 שורה או עמודה עם איבר אחד שאינו אפס מקטינה את הבעיה במימד אחד בצעד אחד.</div>
<div class="lesson-trap">⚠️ כשמפתחים לפי שורה אחרת, הסימן נקבע לפי המקום $(-1)^{i+j}$, לא לפי הסדר בשורה. בשורה השנייה הסימנים הם $-\ +\ -$.</div>
` },
  questions: [
    { id: "C02-Q1",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\det\begin{pmatrix}2&7&-1\\0&-3&4\\0&0&5\end{pmatrix}$.`,
        answer: -30, tol: 0,
        explain: String.raw`המטריצה משולשת עליונה, ולכן הדטרמיננטה היא מכפלת האלכסון: $2\cdot(-3)\cdot5=-30$.` },
      recap: "משולשת: מכפלת האלכסון." },
    { id: "C02-Q2",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\det\begin{pmatrix}2&9&1\\0&0&3\\1&4&2\end{pmatrix}$.`,
        answer: 3, tol: 0,
        explain: String.raw`מפתחים לפי השורה השנייה: האיבר היחיד שאינו אפס הוא $a_{23}=3$, והסימן במקום $(2,3)$ הוא $(-1)^5=-1$. המינור: $\begin{vmatrix}2&9\\1&4\end{vmatrix}=8-9=-1$. לכן $\det=-3\cdot(-1)=3$.` },
      recap: "פיתוח לפי שורה עם אפסים; הסימן לפי המקום." },
    { id: "C02-Q3",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\det\begin{pmatrix}1&2&0&3\\0&2&0&1\\4&1&5&2\\0&0&0&2\end{pmatrix}$.`,
        answer: 20, tol: 0,
        explain: String.raw`בעמודה השלישית יש איבר אחד שאינו אפס, $a_{33}=5$, בסימן $+$. המינור הוא $\det\begin{pmatrix}1&2&3\\0&2&1\\0&0&2\end{pmatrix}=1\cdot2\cdot2=4$ (משולשת). לכן $\det=5\cdot4=20$.` },
      recap: "4×4: מפתחים לפי העמודה עם הכי הרבה אפסים." },
    { id: "C02-Q4",
      question: String.raw`ב-$A$ ריבועית יש עמודה שכולה אפסים. מה ידוע על $\det A$ ?`,
      options: [
        { id: "a", value: String.raw`$\det A=0$` },
        { id: "b", value: String.raw`$\det A=1$` },
        { id: "c", value: "אי אפשר לדעת בלי שאר האיברים" },
        { id: "d", value: String.raw`$\det A$ שווה למכפלת האלכסון` },
      ],
      correctId: "a",
      explanation: String.raw`מפתחים לפי עמודת האפסים: כל מחובר הוא $0$ כפול מינור, ולכן $\det A=0$ בלי קשר לשאר. $1$ היא הדטרמיננטה של $I$. מכפלת האלכסון נכונה רק למטריצה משולשת, וגם אז היא $0$ כאן, כי אחד מאיברי האלכסון בעמודה הזאת הוא אפס.`,
      recap: "שורה או עמודה של אפסים → דטרמיננטה 0." },
  ],
});
