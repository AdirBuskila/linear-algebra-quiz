/* matrix_inverse, level 8: boss - real exam questions */
COURSE_LEVEL("matrix_inverse", {
  id: "C08", order: 8, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות",
  goal: "לפתור שאלות מבחן על מטריצה הפיכה: הפכית בדירוג, מכפלת אלמנטריות והפיכות מתוך משוואה.",
  boss: true,
  source: "ai-verified",
  lesson: { html: String.raw`
<p>בשלב הזה כל השאלות מבחינות אמיתיות.</p>
<div class="lesson-rule">🔑 (1) הפכית של מטריצה מספרית: מדרגים את $(A|I)$ עד $(I|A^{-1})$, ובודקים $AA^{-1}=I$. (2) כמכפלה של אלמנטריות: לכל פעולה אלמנטרית אחת, ו-$A^{-1}=E_k\cdots E_1$. (3) הפיכות מתוך משוואה: מבודדים את $I$, מוציאים $A$ כגורם, ומחלקים בסקלר. (4) סימטריות של ההפכית: משחלפים את הביטוי שמצאתם.</div>
<div class="lesson-trap">⚠️ כששתי פעולות נעשות באותו שלב (למשל $R_2\to R_2-2R_1$ ו-$R_3\to R_3-3R_1$), כל אחת מקבלת אלמנטרית משלה במכפלה.</div>
` },
  questions: [
    { bankId: "25A-A-Q3a", recap: String.raw`מדרגים את $(A|I)$ עד $(I|A^{-1})$, ואלמנטרית לכל פעולה.` },
    { bankId: "25A-B-Q3a", recap: "פעולות כפולות באותו שלב נכתבות כשתי אלמנטריות." },
    { bankId: "24A-A-Q3a", recap: "R3 + R1, R1 + R2, חלוקה ב-2, ואז מאפסים מעל האלכסון." },
    { bankId: "24A-A-Q3b", recap: String.raw`$A^{-1}=E_5E_4E_3E_2E_1$ לפי סדר הפעולות.` },
    { bankId: "21A-A-Q1a", recap: String.raw`$A\left(A+A^T\right)=3I$, ולכן $A^{-1}=\frac13\left(A+A^T\right)$.` },
    { bankId: "21A-A-Q1b", recap: String.raw`משחלפים את $\frac13\left(A+A^T\right)$ ומקבלים אותו ביטוי.` },
  ],
});
