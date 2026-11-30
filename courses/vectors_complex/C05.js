/* vectors_complex, level 5: modulus, conjugate, geometric meaning in the complex plane */
COURSE_LEVEL("vectors_complex", {
  id: "C05", order: 5, icon: "🎯", title: "ערך מוחלט ופירוש גיאומטרי",
  goal: "לחשב ערך מוחלט, להשתמש בזהות של מספר כפול צמודו, ולתרגם ביטויים במרוכבים לנקודות, מרחקים ומעגלים.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>את $z=a+bi$ מציירים כנקודה $(a,b)$ ב<b>מישור המרוכב</b>: ציר אופקי ממשי וציר אנכי מדומה. כך מספר מרוכב הוא בעצם וקטור ב-$\mathbb{R}^2$.</p>
<ul>
<li><b>ערך מוחלט</b>: $|z|=\sqrt{a^2+b^2}$, המרחק של $z$ מהראשית.</li>
<li>$z\bar z=|z|^2$ (מספר ממשי שאינו שלילי).</li>
<li>$|zw|=|z|\,|w|$ וגם $\left|\frac zw\right|=\frac{|z|}{|w|}$.</li>
<li>$z+\bar z=2\,\mathrm{Re}\,z$ וגם $z-\bar z=2i\,\mathrm{Im}\,z$.</li>
<li>$\bar z$ הוא השיקוף של $z$ ביחס לציר הממשי.</li>
<li>$|z-w|$ הוא המרחק בין הנקודות $z$ ו-$w$. לכן הקבוצה $|z-z_0|=r$ היא מעגל שמרכזו $z_0$ ורדיוסו $r$.</li>
</ul>
<div class="lesson-ex">דוגמה: $|3-4i|=\sqrt{9+16}=5$. ובלי לפתוח סוגריים: $\left|(1+i)^4\right|=|1+i|^4=\left(\sqrt2\right)^4=4$.</div>
<div class="lesson-rule">🔑 ערך מוחלט של מכפלה או מנה מחשבים מהערכים המוחלטים של הגורמים, בלי לכפול קודם.</div>
<div class="lesson-trap">⚠️ $|a+bi|$ אינו $a+b$, ובדרך כלל $|z+w|\neq|z|+|w|$. ובקבוצה $|z+1|=2$ המרכז הוא $-1$, כי $|z+1|=|z-(-1)|$.</div>
` },
  questions: [
    { id: "C05-Q1",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\left|(3+4i)(4-3i)\right|$.`,
        answer: 25, tol: 0,
        explain: String.raw`$|3+4i|=5$ וגם $|4-3i|=5$, ולכן הערך המוחלט של המכפלה הוא $5\cdot5=25$. בדיקה בפתיחה: $(3+4i)(4-3i)=24+7i$, ו-$\sqrt{576+49}=25$.` },
      recap: "|zw| = |z|·|w|." },
    { id: "C05-Q2",
      question: String.raw`נתון $z=2-3i$. חשבו את $z\bar z$.`,
      options: [
        { id: "a", value: "$13$" },
        { id: "b", value: "$-5$" },
        { id: "c", value: "$4+9i$" },
        { id: "d", value: "$13i$" },
      ],
      correctId: "a",
      explanation: String.raw`$z\bar z=(2-3i)(2+3i)=4-9i^2=4+9=13=|z|^2$. התוצאה $-5$ מתקבלת כשמחשבים $4-9$, כלומר שוכחים ש-$i^2=-1$. המכפלה $z\bar z$ תמיד ממשית, ולכן $4+9i$ ו-$13i$ לא ייתכנו.`,
      recap: "z כפול הצמוד = |z| בריבוע, תמיד ממשי." },
    { id: "C05-Q3",
      question: String.raw`מהי הקבוצה $\{z\in\mathbb{C}:\ |z-(1+i)|=2\}$ במישור המרוכב?`,
      options: [
        { id: "a", value: String.raw`מעגל שמרכזו $(1,1)$ ורדיוסו $2$` },
        { id: "b", value: String.raw`מעגל שמרכזו $(-1,-1)$ ורדיוסו $2$` },
        { id: "c", value: String.raw`מעגל שמרכזו $(1,1)$ ורדיוסו $4$` },
        { id: "d", value: "ישר" },
      ],
      correctId: "a",
      explanation: String.raw`$|z-z_0|$ הוא המרחק מ-$z_0=1+i$, כלומר מהנקודה $(1,1)$. כל הנקודות במרחק $2$ ממנה הן מעגל ברדיוס $2$. המרכז $(-1,-1)$ מתאים ל-$|z+(1+i)|$. הרדיוס $4$ היה נכון למשוואה $|z-(1+i)|^2=16$. ישר מתקבל ממשוואה כמו $|z-z_1|=|z-z_2|$, לא מזו.`,
      recap: "|z − z0| = r הוא מעגל סביב z0 ברדיוס r." },
    { id: "C05-Q4",
      question: String.raw`במישור המרוכב, הנקודה $\bar z$ מתקבלת מ-$z$ על ידי:`,
      options: [
        { id: "a", value: "שיקוף ביחס לציר הממשי" },
        { id: "b", value: "שיקוף ביחס לציר המדומה" },
        { id: "c", value: "שיקוף ביחס לראשית" },
        { id: "d", value: String.raw`שיקוף ביחס לישר $y=x$` },
      ],
      correctId: "a",
      explanation: String.raw`$a+bi\mapsto a-bi$ משאיר את $x=a$ והופך את הסימן של $y=b$: שיקוף ביחס לציר הממשי. שיקוף ביחס לציר המדומה הוא $-\bar z=-a+bi$. שיקוף ביחס לראשית הוא $-z$. שיקוף ביחס לישר $y=x$ מחליף בין $a$ ל-$b$ ונותן $b+ai=i\bar z$.`,
      recap: "צמוד = שיקוף בציר הממשי." },
    { id: "C05-Q5",
      step: { type: "numeric",
        prompt: String.raw`מהו המרחק במישור המרוכב בין $1+2i$ לבין $4-2i$ ?`,
        answer: 5, tol: 0,
        explain: String.raw`המרחק הוא $|(1+2i)-(4-2i)|=|-3+4i|=\sqrt{9+16}=5$.` },
      recap: "המרחק בין z ל-w הוא |z − w|." },
  ],
});
