/* matrix_inverse, level 4: invertibility from a polynomial equation */
COURSE_LEVEL("matrix_inverse", {
  id: "C04", order: 4, icon: "🧲", title: "הפיכות מתוך משוואה",
  goal: "להוכיח שמטריצה הפיכה ולמצוא את ההפכית שלה כביטוי בה, כשנתונה משוואה פולינומית.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>כשנתונה משוואה כמו $A^3-5A-4I=0$, לא צריך לדעת מה $A$. המטרה: להגיע לצורה $A\cdot M=I$, ואז $A^{-1}=M$.</p>
<ol>
<li>מעבירים את האיבר עם $I$ לאגף אחד: $A^3-5A=4I$.</li>
<li>מוציאים $A$ כגורם משותף: $A(A^2-5I)=4I$.</li>
<li>מחלקים בסקלר: $A\cdot\frac14(A^2-5I)=I$, ולכן $A^{-1}=\frac14(A^2-5I)$.</li>
</ol>
<p>כל פולינום ב-$A$ מתחלף עם $A$, ולכן מספיק לבדוק צד אחד.</p>
<div class="lesson-ex">דוגמה: $A^2+A+I=0$. אז $A(A+I)=-I$, כלומר $A(-A-I)=I$ ו-$A^{-1}=-A-I$. ומהנתון $-A-I=A^2$, כלומר $A^{-1}=A^2$.</div>
<div class="lesson-rule">🔑 השיטה עובדת כשהאיבר החופשי (המקדם של $I$) שונה מאפס. אם הוא אפס, כמו ב-$A^2=A$, ההפיכות לא מובטחת.</div>
<div class="lesson-trap">⚠️ אל תשכחו את הסקלר: מ-$A(A^2-5I)=4I$ ההפכית היא $\frac14(A^2-5I)$, לא $A^2-5I$. ופתיחת סוגריים: $(A-I)^2=A^2-2A+I$ (כאן מותר $2A$, כי $A$ ו-$I$ מתחלפות).</div>
` },
  questions: [
    { id: "C04-Q1",
      question: String.raw`$A$ מקיימת $A^2+2A-3I=0$. מהי $A^{-1}$ ?`,
      options: [
        { id: "a", value: String.raw`$\frac13(A+2I)$` },
        { id: "b", value: String.raw`$-\frac13(A+2I)$` },
        { id: "c", value: String.raw`$\frac13(A-2I)$` },
        { id: "d", value: String.raw`$A+2I$` },
      ],
      correctId: "a",
      explanation: String.raw`$A^2+2A=3I$, כלומר $A(A+2I)=3I$, ולכן $A\cdot\frac13(A+2I)=I$. הסימן מינוס מתקבל אם מעבירים את $3I$ לאגף בלי לשנות סימן. $\frac13(A-2I)$ טועה בסימן של $2A$. $A+2I$ שוכחת לחלק ב-$3$.`,
      recap: "מוציאים A כגורם, ומחלקים במקדם של I." },
    { id: "C04-Q2",
      question: String.raw`$A$ ריבועית, $A^2=A$ וגם $A\neq I$. האם $A$ הפיכה?`,
      options: [
        { id: "a", value: "לא, אילו הייתה הפיכה היינו מקבלים $A=I$" },
        { id: "b", value: "כן, ו-$A^{-1}=A$" },
        { id: "c", value: String.raw`כן, כי $A\neq0$` },
        { id: "d", value: "אי אפשר לדעת" },
      ],
      correctId: "a",
      explanation: String.raw`נניח ש-$A$ הפיכה. כופלים את $A^2=A$ ב-$A^{-1}$ ומקבלים $A=I$, בסתירה לנתון. לכן $A$ אינה הפיכה. $A^{-1}=A$ פירושו $A^2=I$, ומ-$A^2=A$ היה נובע $A=I$. $A\neq0$ אינו מספיק להפיכות, למשל $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ מקיימת $A^2=A$ ואינה הפיכה.`,
      recap: "A² = A ו-A ≠ I → A לא הפיכה." },
    { bankId: "23A-B-Q1a", recap: "A − A³ = I, כלומר A(I − A²) = I." },
    { bankId: "23B-B-Q1c", recap: "A(A² − 5I) = 4I, ומחלקים ב-4." },
    { bankId: "24A-A-Q1a", recap: "A(−A − I) = I, ומהנתון −A − I = A²." },
    { bankId: "22A-A-Q1b", recap: "(A − I)² = −(A − I), ואז כופלים בהפכית של A − I." },
  ],
});
