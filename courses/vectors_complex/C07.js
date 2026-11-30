/* vectors_complex, level 7: polar form, De Moivre, n-th roots */
COURSE_LEVEL("vectors_complex", {
  id: "C07", order: 7, icon: "🌀", title: "הצגה קוטבית, דה-מואבר ושורשים",
  goal: "לעבור להצגה קוטבית, להעלות בחזקה בנוסחת דה-מואבר, ולמצוא את כל n השורשים של משוואה.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>כל $z\neq0$ אפשר לכתוב כ-$z=r\,\mathrm{cis}\,\theta=r(\cos\theta+i\sin\theta)$, כאשר $r=|z|$ ו-$\theta$ היא הזווית מהציר הממשי החיובי (הארגומנט).</p>
<ul>
<li>כפל: הערכים המוחלטים מוכפלים והזוויות מתחברות. $r_1\mathrm{cis}\,\theta_1\cdot r_2\mathrm{cis}\,\theta_2=r_1r_2\,\mathrm{cis}(\theta_1+\theta_2)$.</li>
<li><b>דה-מואבר</b>: $\left(r\,\mathrm{cis}\,\theta\right)^n=r^n\mathrm{cis}(n\theta)$.</li>
<li><b>שורשים</b>: למשוואה $z^n=R\,\mathrm{cis}\,\varphi$ יש בדיוק $n$ פתרונות: $z_k=\sqrt[n]{R}\,\mathrm{cis}\frac{\varphi+2\pi k}{n}$ עבור $k=0,1,\dots,n-1$. כולם על מעגל ברדיוס $\sqrt[n]{R}$, בקודקודי מצולע משוכלל שמרכזו בראשית.</li>
</ul>
<div class="lesson-ex">דוגמה: $z^3=-8$. כאן $-8=8\,\mathrm{cis}\,\pi$, ולכן $z_k=2\,\mathrm{cis}\frac{\pi+2\pi k}{3}$: הזוויות $\frac\pi3$ ו-$\pi$ ו-$\frac{5\pi}3$, כלומר $1+\sqrt3\,i$ ו-$-2$ ו-$1-\sqrt3\,i$.</div>
<div class="lesson-rule">🔑 לפני שמוציאים שורש או מעלים בחזקה, עוברים להצגה קוטבית. משוואה כמו $z^4+8z=0$ מפרקים קודם: $z(z^3+8)=0$.</div>
<div class="lesson-trap">⚠️ הזווית היא לא תמיד $\arctan\frac ba$: לנקודה ברביע השני או השלישי מוסיפים $\pi$. ובלי $2\pi k$ מקבלים רק שורש אחד מתוך $n$.</div>
` },
  questions: [
    { id: "C07-Q1",
      question: String.raw`מהי ההצגה הקוטבית של $-1+i$ ?`,
      options: [
        { id: "a", value: String.raw`$\sqrt2\,\mathrm{cis}\frac{3\pi}{4}$` },
        { id: "b", value: String.raw`$\sqrt2\,\mathrm{cis}\left(-\frac{\pi}{4}\right)$` },
        { id: "c", value: String.raw`$2\,\mathrm{cis}\frac{3\pi}{4}$` },
        { id: "d", value: String.raw`$\sqrt2\,\mathrm{cis}\frac{\pi}{4}$` },
      ],
      correctId: "a",
      explanation: String.raw`$|{-1+i}|=\sqrt2$, והנקודה $(-1,1)$ ברביע השני, ולכן הזווית $\frac{3\pi}4$. הזווית $-\frac\pi4$ היא $\arctan\frac{1}{-1}$ בלי תיקון רביע, והיא מתאימה ל-$1-i$. הרדיוס $2$ שוכח את השורש. $\sqrt2\,\mathrm{cis}\frac\pi4$ הוא $1+i$.`,
      recap: "ארגומנט: בודקים את הרביע, לא רק arctan." },
    { id: "C07-Q2",
      question: String.raw`חשבו את $(1+i)^8$.`,
      options: [
        { id: "a", value: "$16$" },
        { id: "b", value: "$16i$" },
        { id: "c", value: "$-16$" },
        { id: "d", value: "$8$" },
      ],
      correctId: "a",
      explanation: String.raw`$1+i=\sqrt2\,\mathrm{cis}\frac\pi4$, ולפי דה-מואבר $(1+i)^8=\left(\sqrt2\right)^8\mathrm{cis}(2\pi)=16$. הזווית $2\pi$ נותנת מספר ממשי חיובי, ולכן לא $16i$ ולא $-16$. $8$ מתקבל אם מעלים את $\sqrt2$ בחזקת $6$ במקום $8$.`,
      recap: "דה-מואבר: הרדיוס בחזקה, הזווית כפול n." },
    { id: "C07-Q3",
      step: { type: "numeric",
        prompt: String.raw`כמה פתרונות שונים יש למשוואה $z^6=1-i$ ?`,
        answer: 6, tol: 0,
        explain: String.raw`למשוואה $z^n=w$ עם $w\neq0$ יש בדיוק $n$ פתרונות שונים, כאן $6$: $k=0,1,\dots,5$.` },
      recap: String.raw`למשוואה $z^n=w$ עם $w\neq0$ יש בדיוק $n$ פתרונות.` },
    { id: "C07-Q4",
      step: { type: "numeric",
        prompt: String.raw`מהו הערך המוחלט של כל אחד מהפתרונות של $z^4=16i$ ?`,
        answer: 2, tol: 0,
        explain: String.raw`$|z|^4=|16i|=16$, ולכן $|z|=\sqrt[4]{16}=2$. כל ארבעת הפתרונות על מעגל ברדיוס $2$.` },
      recap: "כל השורשים על מעגל ברדיוס השורש ה-n של |w|." },
    { bankId: "21A-A-Q2d", recap: "מוציאים z כגורם, ופותרים z³ = −8 בנוסחת השורשים." },
    { bankId: "22A-A-Q2e", recap: "שורשי היחידה: כפל בשורש רק מחליף את סדר המחוברים, ולכן הסכום 0." },
  ],
});
