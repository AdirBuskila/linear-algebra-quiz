/* matrix_inverse, level 3: invertible matrices and matrix equations */
COURSE_LEVEL("matrix_inverse", {
  id: "C03", order: 3, icon: "🔓", title: "מטריצה הפיכה ומשוואות מטריציוניות",
  goal: "להכיר את תכונות ההפכית, להפוך מטריצה 2×2, ולחלץ X ממשוואה מטריציונית בסדר הנכון.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>מטריצה ריבועית $A$ <b>הפיכה</b> אם יש מטריצה $A^{-1}$ עם $AA^{-1}=A^{-1}A=I$. ההפכית יחידה, ובמטריצות ריבועיות מספיק לבדוק צד אחד: אם $AB=I$ אז גם $BA=I$.</p>
<ul>
<li>$(AB)^{-1}=B^{-1}A^{-1}$ (הסדר מתהפך), $(A^T)^{-1}=(A^{-1})^T$ וגם $(cA)^{-1}=\frac1cA^{-1}$ עבור $c\neq0$.</li>
<li>עבור $2\times2$: אם $ad-bc\neq0$ אז $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.</li>
<li>אין "חילוק" במטריצות. כופלים בהפכית <b>מצד מסוים</b>: מ-$AX=B$ מקבלים $X=A^{-1}B$ (כפל משמאל), ומ-$XA=B$ מקבלים $X=BA^{-1}$ (כפל מימין).</li>
</ul>
<div class="lesson-ex">דוגמה: $CXD=C+D$ עם $C$ ו-$D$ הפיכות. כופלים משמאל ב-$C^{-1}$: $XD=I+C^{-1}D$. כופלים מימין ב-$D^{-1}$: $X=D^{-1}+C^{-1}$.</div>
<div class="lesson-rule">🔑 להוכיח ש-$A$ <b>אינה</b> הפיכה: מניחים שהיא הפיכה, כופלים בהפכית ומגיעים לסתירה.</div>
<div class="lesson-trap">⚠️ כופלים את <b>שני</b> האגפים מאותו צד. $C^{-1}(C+D)=I+C^{-1}D$, ולא $I+DC^{-1}$.</div>
` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`מהי ההפכית של $\begin{pmatrix}2&1\\5&3\end{pmatrix}$ ?`,
      options: [
        { id: "a", value: String.raw`$\begin{pmatrix}3&-1\\-5&2\end{pmatrix}$` },
        { id: "b", value: String.raw`$\begin{pmatrix}2&-1\\-5&3\end{pmatrix}$` },
        { id: "c", value: String.raw`$\begin{pmatrix}-3&1\\5&-2\end{pmatrix}$` },
        { id: "d", value: String.raw`$\begin{pmatrix}\frac12&1\\\frac15&\frac13\end{pmatrix}$` },
      ],
      correctId: "a",
      explanation: String.raw`$ad-bc=6-5=1$, ולכן ההפכית היא $\begin{pmatrix}3&-1\\-5&2\end{pmatrix}$ (מחליפים את איברי האלכסון ומשנים סימן לאחרים). בדיקה: $\begin{pmatrix}2&1\\5&3\end{pmatrix}\begin{pmatrix}3&-1\\-5&2\end{pmatrix}=I$. האפשרות $\begin{pmatrix}2&-1\\-5&3\end{pmatrix}$ לא מחליפה את האלכסון. $\begin{pmatrix}-3&1\\5&-2\end{pmatrix}$ היא מינוס ההפכית. הפיכת כל איבר בנפרד אינה הפכית של מטריצה.`,
      recap: "2×2: מחליפים אלכסון, משנים סימן לשאר, מחלקים ב-ad − bc." },
    { id: "C03-Q2",
      question: String.raw`$A$ ו-$B$ הפיכות מאותו סדר. מהי $(AB)^{-1}$ ?`,
      options: [
        { id: "a", value: String.raw`$B^{-1}A^{-1}$` },
        { id: "b", value: String.raw`$A^{-1}B^{-1}$` },
        { id: "c", value: String.raw`$BA$` },
        { id: "d", value: String.raw`$A^{-1}+B^{-1}$` },
      ],
      correctId: "a",
      explanation: String.raw`$(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=AA^{-1}=I$. עם $A^{-1}B^{-1}$ מקבלים $ABA^{-1}B^{-1}$, שאינו $I$ בדרך כלל. $BA$ שוכחת להפוך. ההפכית של מכפלה אינה סכום של הפכיות.`,
      recap: String.raw`$(AB)^{-1}=B^{-1}A^{-1}$.` },
    { id: "C03-Q3",
      question: String.raw`$A$ ו-$B$ הפיכות ו-$AXB=C$. מהי $X$ ?`,
      options: [
        { id: "a", value: String.raw`$A^{-1}CB^{-1}$` },
        { id: "b", value: String.raw`$CA^{-1}B^{-1}$` },
        { id: "c", value: String.raw`$A^{-1}B^{-1}C$` },
        { id: "d", value: String.raw`$B^{-1}CA^{-1}$` },
      ],
      correctId: "a",
      explanation: String.raw`כופלים משמאל ב-$A^{-1}$ ומימין ב-$B^{-1}$: $A^{-1}AXBB^{-1}=A^{-1}CB^{-1}$, כלומר $X=A^{-1}CB^{-1}$. בשאר האפשרויות ההפכיות לא בצד הנכון: $A^{-1}$ חייבת להיות משמאל ל-$C$ ו-$B^{-1}$ מימין לה.`,
      recap: "מה שמשמאל ל-X מורידים בכפל משמאל, ומה שמימין בכפל מימין." },
    { bankId: "23B-B-Q1b", recap: String.raw`כפל משמאל ב-$A^{-1}$ ומימין ב-$B^{-1}$ נותן $X=B^{-1}+A^{-1}$.` },
    { bankId: "23A-B-Q1c", recap: "מניחים בשלילה שאחת הפיכה, כופלים בהפכית ומקבלים שהשנייה 0." },
  ],
});
