/* vectors_complex, level 4: complex numbers - algebraic form, arithmetic, conjugate, division */
COURSE_LEVEL("vectors_complex", {
  id: "C04", order: 4, icon: "🔣", title: "מספרים מרוכבים: פעולות וצמוד",
  goal: "לחבר, לכפול ולחלק מספרים מרוכבים בצורה אלגברית, ולהשתמש בצמוד.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>מספר מרוכב הוא $z=a+bi$ כאשר $a$ ו-$b$ ממשיים ו-$i^2=-1$. החלק הממשי הוא $\mathrm{Re}\,z=a$ והחלק המדומה הוא $\mathrm{Im}\,z=b$ (מספר ממשי, בלי $i$).</p>
<ul>
<li>חיבור: מחברים חלק ממשי לחוד וחלק מדומה לחוד.</li>
<li>כפל: פותחים סוגריים ומציבים $i^2=-1$.</li>
<li>חזקות של $i$ חוזרות כל ארבע: $i,\ -1,\ -i,\ 1$. לכן מחשבים את המעריך בחלוקה ב-$4$.</li>
<li>ה<b>צמוד</b> של $z=a+bi$ הוא $\bar z=a-bi$. מתקיים $\overline{z+w}=\bar z+\bar w$ וגם $\overline{zw}=\bar z\,\bar w$.</li>
<li>חילוק: כופלים מונה ומכנה בצמוד של המכנה, כי $(c+di)(c-di)=c^2+d^2$ ממשי.</li>
</ul>
<div class="lesson-ex">דוגמה: $(2+3i)(1-i)=2-2i+3i-3i^2=5+i$. וחילוק: $\frac{7-i}{3+i}=\frac{(7-i)(3-i)}{(3+i)(3-i)}=\frac{20-10i}{10}=2-i$.</div>
<div class="lesson-rule">🔑 שני מספרים מרוכבים שווים בדיוק כשהחלקים הממשיים שווים וגם החלקים המדומים שווים. כך פותרים משוואה עם $z$ ועם $\bar z$: מציבים $z=a+bi$ ומשווים חלקים.</div>
<div class="lesson-trap">⚠️ הטעות הנפוצה בכפל: לשכוח ש-$i^2=-1$ ולהשאיר $+bd$ במקום $-bd$.</div>
` },
  questions: [
    { id: "C04-Q1",
      question: String.raw`חשבו את $(3-2i)(1+4i)$.`,
      options: [
        { id: "a", value: "$11+10i$" },
        { id: "b", value: "$-5+10i$" },
        { id: "c", value: "$3-8i$" },
        { id: "d", value: "$11-10i$" },
      ],
      correctId: "a",
      explanation: String.raw`$(3-2i)(1+4i)=3+12i-2i-8i^2=3+10i+8=11+10i$. התוצאה $-5+10i$ מתקבלת כשמציבים $i^2=+1$. התוצאה $3-8i$ כופלת רק ממשי בממשי ומדומה במדומה. ב-$11-10i$ הסימן של החלק המדומה הפוך.`,
      recap: "כופלים כל איבר בכל איבר, ו-$i^2=-1$." },
    { id: "C04-Q2",
      step: { type: "numeric",
        prompt: String.raw`מהו החלק המדומה של $\frac{2+i}{1-i}$ ?`,
        answer: 1.5, tol: 0.001,
        explain: String.raw`כופלים בצמוד של המכנה: $\frac{(2+i)(1+i)}{(1-i)(1+i)}=\frac{2+2i+i+i^2}{2}=\frac{1+3i}{2}$. החלק המדומה הוא $\frac32=1.5$.` },
      recap: "חילוק: כופלים מונה ומכנה בצמוד של המכנה." },
    { id: "C04-Q3",
      question: String.raw`חשבו את $i^{2027}$.`,
      options: [
        { id: "a", value: "$-i$" },
        { id: "b", value: "$i$" },
        { id: "c", value: "$-1$" },
        { id: "d", value: "$1$" },
      ],
      correctId: "a",
      explanation: String.raw`$2027=4\cdot506+3$, ולכן $i^{2027}=\left(i^4\right)^{506}i^3=i^3=-i$. השארית $1$ הייתה נותנת $i$, השארית $2$ נותנת $-1$, והשארית $0$ נותנת $1$.`,
      recap: "חזקות של i: לפי השארית בחלוקה ב-4." },
    { id: "C04-Q4",
      question: String.raw`מהו הצמוד של $(1+i)^2$ ?`,
      options: [
        { id: "a", value: "$-2i$" },
        { id: "b", value: "$2i$" },
        { id: "c", value: "$2$" },
        { id: "d", value: "$-2$" },
      ],
      correctId: "a",
      explanation: String.raw`$(1+i)^2=1+2i+i^2=2i$, והצמוד הוא $-2i$. אפשר גם $\overline{(1+i)^2}=(1-i)^2=-2i$. $2i$ הוא המספר עצמו, בלי הצמדה. $2$ ו-$-2$ מתקבלים אם שוכחים את האיבר האמצעי $2i$ בפתיחת הריבוע.`,
      recap: "צמוד של מכפלה = מכפלת הצמודים." },
    { id: "C04-Q5",
      step: { type: "numeric",
        prompt: String.raw`המספר $z$ מקיים $z+2\bar z=6-i$. מהו $\mathrm{Re}\,z$ ?`,
        answer: 2, tol: 0,
        explain: String.raw`מציבים $z=a+bi$: $a+bi+2(a-bi)=3a-bi$. משווים ל-$6-i$: $3a=6$ ו-$-b=-1$, כלומר $a=2$ ו-$b=1$. לכן $z=2+i$ ו-$\mathrm{Re}\,z=2$.` },
      recap: "משוואה עם z ועם הצמוד: מציבים a+bi ומשווים חלקים." },
  ],
});
