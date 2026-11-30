/* vectors_complex, level 6: square roots of a complex number and quadratic equations over C */
COURSE_LEVEL("vectors_complex", {
  id: "C06", order: 6, icon: "🌱", title: "שורש ריבועי ומשוואה ריבועית",
  goal: "למצוא שורש ריבועי של מספר מרוכב בעזרת a+bi, ולפתור משוואה ריבועית עם מקדמים מרוכבים.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>נוסחת השורשים $z_{1,2}=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$ עובדת גם מעל $\mathbb{C}$. הקושי היחיד: לחשב $\sqrt{w}$ כש-$w$ מרוכב.</p>
<p><b>שורש ריבועי של</b> $w=c+di$: מחפשים $x+yi$ עם $(x+yi)^2=w$. משווים חלקים, ומוסיפים את משוואת הערך המוחלט:</p>
$$x^2-y^2=c,\qquad 2xy=d,\qquad x^2+y^2=|w|$$
<p>מחיבור וחיסור של הראשונה והשלישית מקבלים את $x^2$ ואת $y^2$, ואת הסימנים קובעת המשוואה $2xy=d$. יש תמיד שני שורשים, $\pm(x+yi)$.</p>
<div class="lesson-ex">דוגמה: $\sqrt{7-24i}$. כאן $|w|=25$, ולכן $x^2=\frac{7+25}{2}=16$ ו-$y^2=\frac{25-7}{2}=9$. מ-$2xy=-24<0$ הסימנים הפוכים: $\pm(4-3i)$. בדיקה: $(4-3i)^2=16-24i-9=7-24i$.</div>
<div class="lesson-rule">🔑 במשוואה עם מקדמים <b>ממשיים</b> ודיסקרימיננטה שלילית השורשים זוג צמודים: למשל $z^2+2z+2=0$ נותן $z=\frac{-2\pm\sqrt{-4}}{2}=-1\pm i$.</div>
<div class="lesson-trap">⚠️ אל תוציאו שורש מכל חלק בנפרד: $\sqrt{c+di}\neq\sqrt c+\sqrt{d}\,i$. ובדקו תמיד בהצבה, כי טעות בסימן של $y$ נפוצה.</div>
` },
  questions: [
    { id: "C06-Q1",
      question: String.raw`מהם הפתרונות של $z^2+4z+13=0$ ?`,
      options: [
        { id: "a", value: String.raw`$z=-2\pm3i$` },
        { id: "b", value: String.raw`$z=2\pm3i$` },
        { id: "c", value: String.raw`$z=-2\pm3$` },
        { id: "d", value: String.raw`$z=-4\pm6i$` },
      ],
      correctId: "a",
      explanation: String.raw`הדיסקרימיננטה היא $16-52=-36$ ו-$\sqrt{-36}=6i$, ולכן $z=\frac{-4\pm6i}{2}=-2\pm3i$. $2\pm3i$ שוכח את המינוס של $-b$. $-2\pm3$ מתעלם מכך שהדיסקרימיננטה שלילית. $-4\pm6i$ שוכח לחלק ב-$2a=2$.`,
      recap: "דיסקרימיננטה שלילית: השורש שלה מדומה, והפתרונות זוג צמודים." },
    { id: "C06-Q2",
      question: String.raw`מהם השורשים הריבועיים של $3+4i$ ?`,
      options: [
        { id: "a", value: String.raw`$\pm(2+i)$` },
        { id: "b", value: String.raw`$\pm(2-i)$` },
        { id: "c", value: String.raw`$\pm(1+2i)$` },
        { id: "d", value: String.raw`$\pm\left(\sqrt3+2i\right)$` },
      ],
      correctId: "a",
      explanation: String.raw`$(2+i)^2=4+4i+i^2=3+4i$. לעומת זאת $(2-i)^2=3-4i$ (הסימן של החלק המדומה הפוך), $(1+2i)^2=-3+4i$ (הסימן של החלק הממשי הפוך), ו-$\left(\sqrt3+2i\right)^2=-1+4\sqrt3\,i$: שורש מכל חלק בנפרד לא עובד.`,
      recap: "שורש ריבועי: x²−y²=c, 2xy=d, ובודקים בהצבה." },
    { id: "C06-Q3",
      step: { type: "numeric",
        prompt: String.raw`מחפשים $x+yi$ עם $(x+yi)^2=-5+12i$. מהו $x^2$ ?`,
        answer: 4, tol: 0,
        explain: String.raw`$|{-5+12i}|=\sqrt{25+144}=13$. אז $x^2-y^2=-5$ וגם $x^2+y^2=13$, ובחיבור $2x^2=8$, כלומר $x^2=4$ (ו-$y^2=9$). השורשים: $\pm(2+3i)$.` },
      recap: "x² = (c + |w|)/2." },
    { bankId: "23B-B-Q2d", recap: "נוסחת השורשים, ואז שורש של 7−24i בשיטת a+bi." },
    { bankId: "22B-B-Q2d", recap: "ניצבות = מכפלה סקלרית 0, ומשוואה ריבועית עם שורשים מרוכבים." },
  ],
});
