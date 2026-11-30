/* vectors_complex, level 1: vectors in R^n - addition, scalar multiple, norm, linear combination */
COURSE_LEVEL("vectors_complex", {
  id: "C01", order: 1, icon: "🏹", title: "וקטורים: חיבור, כפל בסקלר ואורך",
  goal: "לחבר וקטורים, לכפול בסקלר, לחשב אורך ווקטור יחידה, ולכתוב וקטור כצירוף לינארי.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>וקטור ב-$\mathbb{R}^n$ הוא רשימה סדורה של $n$ מספרים ממשיים, למשל $\vec u=(1,2,-2)\in\mathbb{R}^3$. ב-$\mathbb{R}^2$ וב-$\mathbb{R}^3$ אפשר לצייר אותו כחץ מהראשית לנקודה.</p>
<ul>
<li><b>חיבור</b> רכיב-רכיב: $(u_1,\dots,u_n)+(v_1,\dots,v_n)=(u_1+v_1,\dots,u_n+v_n)$.</li>
<li><b>כפל בסקלר</b>: $c\vec u=(cu_1,\dots,cu_n)$.</li>
<li><b>אורך</b> (נורמה): $\|\vec u\|=\sqrt{u_1^2+\dots+u_n^2}$.</li>
<li><b>וקטור יחידה</b> בכיוון $\vec u\neq\vec 0$ הוא $\frac{\vec u}{\|\vec u\|}$, ואורכו $1$.</li>
<li><b>צירוף לינארי</b> של $\vec u$ ו-$\vec v$ הוא כל וקטור מהצורה $a\vec u+b\vec v$ עם סקלרים $a$ ו-$b$.</li>
</ul>
<div class="lesson-ex">דוגמה: $\vec u=(1,2,-2)$ ו-$\vec v=(3,0,1)$. אז $\vec u+\vec v=(4,2,-1)$ וגם $2\vec u-\vec v=(-1,4,-5)$. האורך: $\|\vec u\|=\sqrt{1+4+4}=3$, ולכן וקטור היחידה בכיוון $\vec u$ הוא $\left(\frac13,\frac23,-\frac23\right)$.</div>
<div class="lesson-rule">🔑 חיבור וכפל בסקלר עובדים רכיב-רכיב. אורך מחשבים בשורש של סכום הריבועים, ומחלקים באורך כדי לקבל וקטור יחידה.</div>
<div class="lesson-trap">⚠️ האורך של סכום אינו סכום האורכים: בדרך כלל $\|\vec u+\vec v\|\neq\|\vec u\|+\|\vec v\|$. וגם אי אפשר לחבר וקטורים ממימדים שונים.</div>
` },
  questions: [
    { id: "C01-Q1",
      step: { type: "numeric",
        prompt: String.raw`נתונים $\vec u=(2,-1,3)$ ו-$\vec v=(1,4,-2)$. מהו הרכיב השני של $3\vec u-2\vec v$ ?`,
        answer: -11, tol: 0,
        explain: String.raw`הרכיב השני: $3\cdot(-1)-2\cdot4=-3-8=-11$. הווקטור כולו הוא $3\vec u-2\vec v=(4,-11,13)$.` },
      recap: "כפל בסקלר וחיסור מחשבים רכיב-רכיב." },
    { id: "C01-Q2",
      step: { type: "numeric",
        prompt: String.raw`מהו האורך של הווקטור $(2,-1,2,4)\in\mathbb{R}^4$ ?`,
        answer: 5, tol: 0,
        explain: String.raw`$\sqrt{2^2+(-1)^2+2^2+4^2}=\sqrt{4+1+4+16}=\sqrt{25}=5$.` },
      recap: "אורך = שורש סכום הריבועים של הרכיבים." },
    { id: "C01-Q3",
      question: String.raw`מהו וקטור היחידה בכיוון $(3,0,-4)$ ?`,
      options: [
        { id: "a", value: String.raw`$\left(\frac35,0,-\frac45\right)$` },
        { id: "b", value: String.raw`$\left(\frac{3}{25},0,-\frac{4}{25}\right)$` },
        { id: "c", value: String.raw`$\left(\frac13,0,-\frac14\right)$` },
        { id: "d", value: String.raw`$\left(\frac37,0,-\frac47\right)$` },
      ],
      correctId: "a",
      explanation: String.raw`האורך הוא $\sqrt{9+0+16}=5$, ומחלקים כל רכיב ב-$5$. האפשרות $\left(\frac{3}{25},0,-\frac{4}{25}\right)$ מחלקת בריבוע האורך, $25$, והאורך שלה $\frac15$. האפשרות $\left(\frac13,0,-\frac14\right)$ הופכת כל רכיב בנפרד, וזה לא וקטור באותו כיוון. האפשרות $\left(\frac37,0,-\frac47\right)$ מחלקת בסכום הערכים המוחלטים $7$ במקום באורך.`,
      recap: "וקטור יחידה = הווקטור חלקי האורך שלו." },
    { id: "C01-Q4",
      step: { type: "numeric",
        prompt: String.raw`מחפשים סקלרים $a$ ו-$b$ כך ש-$a(1,2)+b(3,1)=(7,4)$. מהו $b$ ?`,
        answer: 2, tol: 0,
        explain: String.raw`רכיב-רכיב: $a+3b=7$ וגם $2a+b=4$. מהמשוואה השנייה $a=\frac{4-b}{2}$, ובהצבה בראשונה $\frac{4-b}{2}+3b=7$, כלומר $4+5b=14$ ולכן $b=2$ ו-$a=1$. בדיקה: $(1,2)+2(3,1)=(7,4)$.` },
      recap: "צירוף לינארי = מערכת משוואות על המקדמים, משוואה לכל רכיב." },
    { id: "C01-Q5",
      question: String.raw`נתונים $\vec u=(1,0)$ ו-$\vec v=(0,1)$. מהו $\|\vec u+\vec v\|$ ?`,
      options: [
        { id: "a", value: String.raw`$\sqrt2$` },
        { id: "b", value: "$2$" },
        { id: "c", value: "$1$" },
        { id: "d", value: "$0$" },
      ],
      correctId: "a",
      explanation: String.raw`$\vec u+\vec v=(1,1)$ ואורכו $\sqrt{1+1}=\sqrt2$. התשובה $2$ היא סכום האורכים $\|\vec u\|+\|\vec v\|$, והוא שווה לאורך הסכום רק כשהווקטורים באותו כיוון. התשובה $1$ שוכחת את אחד הרכיבים, והתשובה $0$ מתאימה רק לווקטור האפס.`,
      recap: "האורך של סכום אינו סכום האורכים." },
  ],
});
