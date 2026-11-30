/* determinants, level 7: proofs with determinants */
COURSE_LEVEL("determinants", {
  id: "C07", order: 7, icon: "🧠", title: "הוכחות עם דטרמיננטות",
  goal: "להפעיל דטרמיננטה על שני האגפים של משוואה מטריציונית ולהסיק הפיכות, סימן או ערך.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>הכלי המרכזי: מפעילים $\det$ על שני האגפים, ומשוואה במטריצות הופכת למשוואה במספרים.</p>
<ul>
<li>דומות: אם $A=P^{-1}BP$ אז $\det A=\frac{1}{\det P}\det B\det P=\det B$.</li>
<li>אנטי-סימטרית מסדר אי-זוגי: $\det A=\det(A^T)=\det(-A)=(-1)^n\det A=-\det A$, ולכן $\det A=0$.</li>
<li>הפיכות: $\det$ של מכפלה שונה מאפס בדיוק כשכל גורם שונה מאפס.</li>
<li>סימן: ריבוע של מספר ממשי שונה מאפס הוא חיובי.</li>
</ul>
<div class="lesson-ex">דוגמה: אין מטריצה ממשית $3\times3$ עם $A^2=-I$. אחרת $(\det A)^2=\det(-I)=(-1)^3=-1$, וריבוע של מספר ממשי אינו שלילי.</div>
<div class="lesson-rule">🔑 תבנית ההוכחה: $\det$ על שני האגפים, כפליות, ואז אלגברה של מספרים. מחלקים רק במה שידוע שאינו אפס (דטרמיננטה של מטריצה הפיכה).</div>
<div class="lesson-trap">⚠️ $\det(-A)=(-1)^n\det A$, לא $-\det A$. הזוגיות של $n$ קובעת.</div>
` },
  questions: [
    { id: "C07-Q1",
      question: String.raw`האם יש מטריצה ממשית $A$ מסדר $3\times3$ המקיימת $A^2=-I$ ?`,
      options: [
        { id: "a", value: String.raw`לא, כי אז $(\det A)^2=-1$` },
        { id: "b", value: String.raw`כן, למשל $A=-I$` },
        { id: "c", value: String.raw`כן, כל מטריצה אנטי-סימטרית` },
        { id: "d", value: String.raw`לא, כי אז $\det A=0$` },
      ],
      correctId: "a",
      explanation: String.raw`$\det(A^2)=(\det A)^2$ וגם $\det(-I)=(-1)^3=-1$, ואין מספר ממשי שריבועו $-1$. $A=-I$ נותנת $A^2=I$, לא $-I$. אנטי-סימטרית מסדר $3$ היא בעלת דטרמיננטה $0$, ואז $(\det A)^2=0\neq-1$. והנימוק "$\det A=0$" שגוי: מ-$A^2=-I$ דווקא נובע ש-$A$ הפיכה.`,
      recap: String.raw`דטרמיננטה על שני האגפים: $(\det A)^2=(-1)^n$.` },
    { bankId: "22A-A-Q1a", recap: "det על שני האגפים: (det C)²(det D)² = (det D)³, ולכן det D = (det C)² > 0." },
    { bankId: "23A-A-Q1d", recap: String.raw`$\det A=\det P^{-1}\cdot\det B\cdot\det P=\det B$.` },
    { bankId: "21A-B-Q1a", recap: String.raw`$\det A=\det(A^T)=\det(-A)=-\det A$ כש-$n$ אי-זוגי.` },
    { bankId: "21A-B-Q1b", recap: "det A · det B = det B ו-det A = 0, ולכן det B = 0." },
    { bankId: "22A-B-Q1a", recap: "det של הפכית מבטל את det של המטריצה." },
  ],
});
