/* vectors_complex, level 3: cross product in R^3 */
COURSE_LEVEL("vectors_complex", {
  id: "C03", order: 3, icon: "✖️", title: "מכפלה וקטורית במרחב",
  goal: "לחשב מכפלה וקטורית, להשתמש בה לניצבות ולשטח, ולדעת שאין בה צמצום.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>ב-$\mathbb{R}^3$ (ורק שם) מוגדרת ה<b>מכפלה הווקטורית</b>, והתוצאה שלה היא <b>וקטור</b>:</p>
$$\vec u\times\vec v=\left(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1\right)$$
<ul>
<li>$\vec u\times\vec v$ ניצב גם ל-$\vec u$ וגם ל-$\vec v$.</li>
<li>$\|\vec u\times\vec v\|$ הוא השטח של המקבילית שהווקטורים פורשים.</li>
<li>$\vec v\times\vec u=-\left(\vec u\times\vec v\right)$ וגם $\vec u\times\vec u=\vec 0$.</li>
<li>עבור וקטורים שונים מאפס: $\vec u\times\vec v=\vec 0$ בדיוק כשהם מקבילים.</li>
</ul>
<div class="lesson-ex">דוגמה: $(1,2,3)\times(4,5,6)=(2\cdot6-3\cdot5,\ 3\cdot4-1\cdot6,\ 1\cdot5-2\cdot4)=(-3,6,-3)$. בדיקה: $(-3,6,-3)\cdot(1,2,3)=-3+12-9=0$.</div>
<div class="lesson-rule">🔑 מחפשים וקטור הניצב לשני וקטורים, למשל נורמל למישור שמכיל שני כיוונים? מכפלה וקטורית.</div>
<div class="lesson-trap">⚠️ אין צמצום: מ-$\vec a\times\vec b=\vec a\times\vec c$ נובע רק ש-$\vec a\times\left(\vec b-\vec c\right)=\vec 0$, כלומר $\vec b-\vec c$ מקביל ל-$\vec a$, ולא בהכרח $\vec b=\vec c$. גם הסדר חשוב: החלפת הסדר הופכת את הסימן.</div>
` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`חשבו את $(1,2,0)\times(0,1,3)$.`,
      options: [
        { id: "a", value: "$(6,-3,1)$" },
        { id: "b", value: "$(-6,3,-1)$" },
        { id: "c", value: "$(6,3,1)$" },
        { id: "d", value: "$(0,2,0)$" },
      ],
      correctId: "a",
      explanation: String.raw`לפי הנוסחה: $(2\cdot3-0\cdot1,\ 0\cdot0-1\cdot3,\ 1\cdot1-2\cdot0)=(6,-3,1)$. הווקטור $(-6,3,-1)$ הוא $(0,1,3)\times(1,2,0)$, בסדר ההפוך. ב-$(6,3,1)$ הסימן של הרכיב האמצעי שגוי, ו-$(0,2,0)$ הוא מכפלה רכיב-רכיב, שאינה מכפלה וקטורית.`,
      recap: "מכפלה וקטורית לפי הנוסחה, ובסדר הנכון." },
    { id: "C03-Q2",
      step: { type: "numeric",
        prompt: String.raw`מהו השטח של המקבילית שפורשים $(1,1,0)$ ו-$(1,-1,0)$ ?`,
        answer: 2, tol: 0,
        explain: String.raw`$(1,1,0)\times(1,-1,0)=(1\cdot0-0\cdot(-1),\ 0\cdot1-1\cdot0,\ 1\cdot(-1)-1\cdot1)=(0,0,-2)$, והאורך שלו $2$.` },
      recap: "שטח מקבילית = אורך המכפלה הווקטורית." },
    { id: "C03-Q3",
      question: String.raw`$\vec u$ ו-$\vec v$ שונים מאפס ו-$\vec u\times\vec v=\vec 0$. מה נכון בהכרח?`,
      options: [
        { id: "a", value: "הם מקבילים" },
        { id: "b", value: "הם ניצבים" },
        { id: "c", value: "יש להם אותו אורך" },
        { id: "d", value: String.raw`$\vec u\cdot\vec v=0$` },
      ],
      correctId: "a",
      explanation: String.raw`אורך המכפלה הווקטורית הוא שטח המקבילית, והשטח אפס רק כשהווקטורים על אותו ישר, כלומר מקבילים. ניצבות, שקולה ל-$\vec u\cdot\vec v=0$, נותנת דווקא שטח מקסימלי. אורך שווה לא קשור לכך: $(1,0,0)$ ו-$(0,1,0)$ שווים באורכם והמכפלה שלהם $(0,0,1)$.`,
      recap: "מכפלה וקטורית אפס = וקטורים מקבילים." },
    { id: "C03-Q4",
      step: { type: "numeric",
        prompt: String.raw`נתונים $\vec u=(1,2,3)$ ו-$\vec v=(4,5,6)$. חשבו את $\left(\vec u\times\vec v\right)\cdot\vec u$.`,
        answer: 0, tol: 0,
        explain: String.raw`$\vec u\times\vec v=(-3,6,-3)$, ו-$(-3,6,-3)\cdot(1,2,3)=-3+12-9=0$. זה תמיד יוצא אפס, כי המכפלה הווקטורית ניצבת לשני הגורמים.` },
      recap: "המכפלה הווקטורית ניצבת לשני הווקטורים." },
    { bankId: "20B-A-Q1c", recap: "אין צמצום במכפלה וקטורית: מספיק ש-b-c מקביל ל-a." },
  ],
});
