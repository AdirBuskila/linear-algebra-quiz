/* determinants, level 8: boss - real exam questions */
COURSE_LEVEL("determinants", {
  id: "C08", order: 8, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות",
  goal: "לפתור שאלות דטרמיננטה מבחינות קודמות: הפיכות עם פרמטר ממשי ומרוכב, הפכית במצורפת ותכונות.",
  boss: true,
  source: "ai-verified",
  lesson: { html: String.raw`
<p>בשלב הזה כל השאלות מבחינות אמיתיות.</p>
<div class="lesson-rule">🔑 (1) הפיכות עם פרמטר: $\det A$ כפולינום, פירוק, ומוציאים את השורשים, גם מרוכבים. (2) הפכית עם פרמטר: $A^{-1}=\frac{1}{\det A}\mathrm{adj}(A)$. (3) נתונה משוואה מטריציונית: $\det$ על שני האגפים, ו-$\det(cA)=c^n\det A$. (4) "תמיד הפיכה?": דטרמיננטה של מכפלה, או דוגמה נגדית.</div>
<div class="lesson-trap">⚠️ מ-$(\det A)^2=c$ נובע רק $\det A=\pm\sqrt c$. אל תבחרו סימן בלי נימוק.</div>
` },
  questions: [
    { bankId: "21A-A-Q3a", recap: "det = −6(a − 2)(6a + 7)." },
    { bankId: "22A-B-Q3a", recap: "det = 27 − 3a, והפכית בעזרת adj עבור a ≠ 9." },
    { bankId: "22A-B-Q2d", recap: "det = z² + 2z + 2, ושורשיו −1 ± i." },
    { bankId: "22B-A-Q2d", recap: "det = 2 − iz³, ופותרים z³ = −2i בהצגה קוטבית." },
    { bankId: "21A-A-Q1c", recap: "2A² = 3I, ולכן |A|² = 27/8 ו-|A| = ±√(27/8)." },
    { bankId: "25B-A-Q6c", recap: "BC תמיד הפיכה; B + C ו-αC לא תמיד." },
  ],
});
