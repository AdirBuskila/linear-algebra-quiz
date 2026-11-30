/* determinants, level 1: 2x2 determinant, minors, cofactors, expansion along the first row */
COURSE_LEVEL("determinants", {
  id: "C01", order: 1, icon: "🔲", title: "דטרמיננטה 2×2 ופיתוח לפי שורה",
  goal: "לחשב דטרמיננטה 2×2, למצוא מינור ומשלים אלגברי, ולפתח דטרמיננטה 3×3 לפי השורה הראשונה.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>עבור $2\times2$: $\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$.</p>
<ul>
<li>ה<b>מינור</b> $M_{ij}$ הוא הדטרמיננטה של המטריצה שמתקבלת מ-$A$ במחיקת שורה $i$ ועמודה $j$.</li>
<li>ה<b>משלים האלגברי</b> הוא $C_{ij}=(-1)^{i+j}M_{ij}$. הסימנים יוצרים לוח שחמט שמתחיל ב-$+$ בפינה השמאלית העליונה.</li>
<li><b>פיתוח לפי השורה הראשונה</b>: $\det A=a_{11}C_{11}+a_{12}C_{12}+a_{13}C_{13}$.</li>
</ul>
$$\begin{pmatrix}+&-&+\\-&+&-\\+&-&+\end{pmatrix}$$
<div class="lesson-ex">דוגמה: $A=\begin{pmatrix}1&2&3\\0&4&5\\1&0&6\end{pmatrix}$.
$$\det A=1\cdot\begin{vmatrix}4&5\\0&6\end{vmatrix}-2\cdot\begin{vmatrix}0&5\\1&6\end{vmatrix}+3\cdot\begin{vmatrix}0&4\\1&0\end{vmatrix}=24-2\cdot(-5)+3\cdot(-4)=22$$</div>
<div class="lesson-rule">🔑 כל איבר בשורה כפול המינור שלו, עם סימן לפי לוח השחמט, ומחברים.</div>
<div class="lesson-trap">⚠️ הטעות הנפוצה: לשכוח את המינוס של האיבר האמצעי, או את הסימן הפנימי של המינור עצמו (כאן $0\cdot6-5\cdot1=-5$).</div>
` },
  questions: [
    { id: "C01-Q1",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\begin{vmatrix}3&-2\\4&5\end{vmatrix}$.`,
        answer: 23, tol: 0,
        explain: String.raw`$3\cdot5-(-2)\cdot4=15+8=23$.` },
      recap: "ad − bc, בזהירות עם הסימנים." },
    { id: "C01-Q2",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\det\begin{pmatrix}2&1&0\\1&3&1\\0&1&4\end{pmatrix}$ בפיתוח לפי השורה הראשונה.`,
        answer: 18, tol: 0,
        explain: String.raw`$2\cdot(3\cdot4-1\cdot1)-1\cdot(1\cdot4-1\cdot0)+0=2\cdot11-4=18$.` },
      recap: "פיתוח לפי שורה: + − + עם המינורים." },
    { id: "C01-Q3",
      question: String.raw`במטריצה $3\times3$, מה הקשר בין המשלים האלגברי $C_{23}$ למינור $M_{23}$ ?`,
      options: [
        { id: "a", value: String.raw`$C_{23}=-M_{23}$` },
        { id: "b", value: String.raw`$C_{23}=M_{23}$` },
        { id: "c", value: String.raw`$C_{23}=M_{32}$` },
        { id: "d", value: String.raw`$C_{23}=a_{23}M_{23}$` },
      ],
      correctId: "a",
      explanation: String.raw`$C_{23}=(-1)^{2+3}M_{23}=-M_{23}$, כי $2+3=5$ אי-זוגי. $C_{23}=M_{23}$ נכון רק כש-$i+j$ זוגי. $M_{32}$ הוא מינור של מקום אחר. והמשלים אינו כולל את האיבר עצמו: $a_{23}$ מופיע רק בסכום הפיתוח.`,
      recap: String.raw`$C_{ij}=(-1)^{i+j}M_{ij}$.` },
    { id: "C01-Q4",
      step: { type: "numeric",
        prompt: String.raw`מהו המינור $M_{12}$ של $\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}$ ?`,
        answer: -2, tol: 0,
        explain: String.raw`מוחקים שורה $1$ ועמודה $2$ ונשארים עם $\begin{vmatrix}4&6\\7&10\end{vmatrix}=40-42=-2$. (המשלים האלגברי הוא $C_{12}=+2$.)` },
      recap: "מינור: מוחקים שורה ועמודה ומחשבים." },
    { id: "C01-Q5",
      step: { type: "findbug",
        prompt: String.raw`בחישוב הבא יש שורה שגויה אחת. איזו?`,
        lines: [
          String.raw`מפתחים לפי השורה הראשונה של $A=\begin{pmatrix}1&2&3\\0&4&5\\1&0&6\end{pmatrix}$`,
          String.raw`$\det A=1\cdot(4\cdot6-5\cdot0)+2\cdot(0\cdot6-5\cdot1)+3\cdot(0\cdot0-4\cdot1)$`,
          String.raw`$=24-10-12$`,
          String.raw`$=2$`,
        ],
        bugIndex: 1,
        explain: String.raw`לאיבר האמצעי של השורה הראשונה הסימן הוא מינוס, $C_{12}=-M_{12}$. הפיתוח הנכון: $24-2\cdot(-5)+3\cdot(-4)=22$. שתי השורות האחרונות רק ממשיכות את הטעות.` },
      recap: "בפיתוח לפי שורה ראשונה: + − +." },
  ],
});
