/* vectors_complex, level 2: dot product, angle, perpendicularity, normals of planes */
COURSE_LEVEL("vectors_complex", {
  id: "C02", order: 2, icon: "📐", title: "מכפלה סקלרית, זווית וניצבות",
  goal: "לחשב מכפלה סקלרית, למצוא זווית בין וקטורים, ולזהות ניצבות גם בין מישורים דרך הנורמלים.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>ה<b>מכפלה הסקלרית</b> של שני וקטורים ב-$\mathbb{R}^n$ היא <b>מספר</b>: $\vec u\cdot\vec v=u_1v_1+u_2v_2+\dots+u_nv_n$.</p>
<ul>
<li>$\vec u\cdot\vec u=\|\vec u\|^2$.</li>
<li>הזווית $\theta$ בין וקטורים שונים מאפס: $\cos\theta=\frac{\vec u\cdot\vec v}{\|\vec u\|\,\|\vec v\|}$.</li>
<li>$\vec u$ ו-$\vec v$ <b>ניצבים</b> בדיוק כאשר $\vec u\cdot\vec v=0$.</li>
<li>למישור $ax+by+cz=d$ יש <b>וקטור נורמל</b> $\vec n=(a,b,c)$, והוא ניצב למישור. שני מישורים ניצבים זה לזה בדיוק כשהנורמלים שלהם ניצבים, ומקבילים כשהנורמלים פרופורציוניים.</li>
</ul>
<div class="lesson-ex">דוגמה: $(1,2,2)\cdot(2,-1,0)=2-2+0=0$, ולכן הווקטורים ניצבים. בין $(1,0)$ לבין $(1,1)$ מתקבל $\cos\theta=\frac{1}{1\cdot\sqrt2}$, כלומר $\theta=45^\circ$.</div>
<div class="lesson-rule">🔑 ניצבות היא משוואה אחת: מכפלה סקלרית שווה אפס. כשיש פרמטר, פותרים את המשוואה הזאת.</div>
<div class="lesson-trap">⚠️ הסימן של המכפלה הסקלרית קובע את סוג הזווית: חיובית היא זווית חדה, אפס היא זווית ישרה, ושלילית היא זווית קהה.</div>
` },
  questions: [
    { id: "C02-Q1",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $(2,-1,3)\cdot(1,4,2)$.`,
        answer: 4, tol: 0,
        explain: String.raw`$2\cdot1+(-1)\cdot4+3\cdot2=2-4+6=4$.` },
      recap: "מכפלה סקלרית = סכום מכפלות הרכיבים." },
    { id: "C02-Q2",
      step: { type: "numeric",
        prompt: String.raw`עבור איזה ערך של $k$ הווקטורים $(k,2,-1)$ ו-$(3,k,4)$ ניצבים?`,
        answer: 0.8, tol: 0.001,
        explain: String.raw`$(k,2,-1)\cdot(3,k,4)=3k+2k-4=5k-4$. מאפסים: $5k-4=0$, ולכן $k=\frac45=0.8$.` },
      recap: "ניצבות: מכפלה סקלרית = 0, ופותרים לפרמטר." },
    { id: "C02-Q3",
      question: String.raw`מהי הזווית בין $(1,1,0)$ לבין $(0,1,1)$ ?`,
      options: [
        { id: "a", value: String.raw`$60^\circ$` },
        { id: "b", value: String.raw`$30^\circ$` },
        { id: "c", value: String.raw`$45^\circ$` },
        { id: "d", value: String.raw`$90^\circ$` },
      ],
      correctId: "a",
      explanation: String.raw`המכפלה הסקלרית היא $0+1+0=1$ ואורך כל וקטור $\sqrt2$, ולכן $\cos\theta=\frac{1}{\sqrt2\cdot\sqrt2}=\frac12$ ו-$\theta=60^\circ$. הזווית $90^\circ$ דורשת מכפלה סקלרית אפס, וזה לא המצב. $45^\circ$ מתקבלת אם מחלקים רק ב-$\sqrt2$ אחד, ו-$30^\circ$ מתאימה ל-$\cos\theta=\frac{\sqrt3}{2}$.`,
      recap: "cos של הזווית = מכפלה סקלרית חלקי מכפלת האורכים." },
    { id: "C02-Q4",
      question: String.raw`ידוע ש-$\vec u\cdot\vec v<0$ עבור שני וקטורים שונים מאפס. מה אפשר לומר על הזווית ביניהם?`,
      options: [
        { id: "a", value: String.raw`היא קהה: בין $90^\circ$ ל-$180^\circ$` },
        { id: "b", value: String.raw`היא חדה: בין $0^\circ$ ל-$90^\circ$` },
        { id: "c", value: String.raw`היא בדיוק $90^\circ$` },
        { id: "d", value: "אי אפשר לדעת בלי האורכים" },
      ],
      correctId: "a",
      explanation: String.raw`האורכים חיוביים, ולכן לפי $\cos\theta=\frac{\vec u\cdot\vec v}{\|\vec u\|\,\|\vec v\|}$ הסימן של $\cos\theta$ הוא הסימן של המכפלה הסקלרית. $\cos\theta<0$ פירושו זווית קהה. זווית חדה מתאימה למכפלה חיובית, וזווית ישרה למכפלה אפס. האורכים לא משנים את הסימן.`,
      recap: "מכפלה סקלרית שלילית = זווית קהה." },
    { bankId: "20A-A-Q1b", recap: "מישורים ניצבים: מכפלה סקלרית של הנורמלים = 0, ומכאן k." },
  ],
});
