/* matrix_inverse, level 2: transpose, trace, symmetric and antisymmetric matrices */
COURSE_LEVEL("matrix_inverse", {
  id: "C02", order: 2, icon: "🔁", title: "שחלוף, עקבה ומטריצות סימטריות",
  goal: "לשחלף מטריצות ומכפלות, לחשב עקבה, ולזהות מטריצה סימטרית ואנטי-סימטרית.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>ה<b>משוחלפת</b> $A^T$ מתקבלת מהפיכת שורות לעמודות: $(A^T)_{ij}=a_{ji}$. כללים:</p>
<ul>
<li>$(A^T)^T=A$ וגם $(A+B)^T=A^T+B^T$ וגם $(cA)^T=cA^T$.</li>
<li>$(AB)^T=B^TA^T$: הסדר מתהפך.</li>
<li>$A$ <b>סימטרית</b> אם $A^T=A$, ו<b>אנטי-סימטרית</b> אם $A^T=-A$. באנטי-סימטרית האלכסון כולו אפס, כי $a_{ii}=-a_{ii}$.</li>
</ul>
<p>ה<b>עקבה</b> $\mathrm{tr}(A)$ של מטריצה ריבועית היא סכום איברי האלכסון. מתקיים $\mathrm{tr}(A+B)=\mathrm{tr}(A)+\mathrm{tr}(B)$ וגם $\mathrm{tr}(cA)=c\,\mathrm{tr}(A)$ וגם $\mathrm{tr}(A^T)=\mathrm{tr}(A)$ וגם $\mathrm{tr}(AB)=\mathrm{tr}(BA)$.</p>
<div class="lesson-ex">דוגמה: כדי לבדוק אם $CD$ אנטי-סימטרית כש-$C$ ו-$D$ סימטריות, מחשבים $(CD)^T=D^TC^T=DC$ ומשווים ל-$-CD$.</div>
<div class="lesson-rule">🔑 שאלת "סימטרית או לא": מחשבים את המשוחלפת עם $(AB)^T=B^TA^T$ ומשתמשים בנתונים.</div>
<div class="lesson-trap">⚠️ העקבה אינה כפלית: בדרך כלל $\mathrm{tr}(AB)\neq\mathrm{tr}(A)\,\mathrm{tr}(B)$. וגם $(AB)^T\neq A^TB^T$.</div>
` },
  questions: [
    { id: "C02-Q1",
      step: { type: "numeric",
        prompt: String.raw`$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ ו-$B=\begin{pmatrix}2&0\\1&1\end{pmatrix}$. חשבו את $\mathrm{tr}(AB)$.`,
        answer: 8, tol: 0,
        explain: String.raw`$AB=\begin{pmatrix}4&2\\10&4\end{pmatrix}$, והעקבה $4+4=8$. שימו לב: $\mathrm{tr}(A)\,\mathrm{tr}(B)=5\cdot3=15$, מספר אחר.` },
      recap: "עקבה = סכום האלכסון; היא לא כפלית." },
    { id: "C02-Q2",
      question: String.raw`עבור $A$ ו-$B$ שהמכפלה $AB$ שלהן מוגדרת, $(AB)^T$ שווה ל:`,
      options: [
        { id: "a", value: String.raw`$B^TA^T$` },
        { id: "b", value: String.raw`$A^TB^T$` },
        { id: "c", value: String.raw`$BA$` },
        { id: "d", value: String.raw`$AB$` },
      ],
      correctId: "a",
      explanation: String.raw`השחלוף הופך את סדר הגורמים: $(AB)^T=B^TA^T$. $A^TB^T$ לרוב אפילו לא מוגדרת (למשל $A$ מסדר $2\times3$ ו-$B$ מסדר $3\times4$). $BA$ ו-$AB$ שוכחות את השחלוף.`,
      recap: String.raw`$(AB)^T=B^TA^T$.` },
    { id: "C02-Q3",
      question: "איזו מהמטריצות הבאות אנטי-סימטרית?",
      options: [
        { id: "a", value: String.raw`$\begin{pmatrix}0&2\\-2&0\end{pmatrix}$` },
        { id: "b", value: String.raw`$\begin{pmatrix}1&2\\-2&1\end{pmatrix}$` },
        { id: "c", value: String.raw`$\begin{pmatrix}0&2\\2&0\end{pmatrix}$` },
        { id: "d", value: String.raw`$\begin{pmatrix}0&-2\\-2&0\end{pmatrix}$` },
      ],
      correctId: "a",
      explanation: String.raw`ב-$\begin{pmatrix}0&2\\-2&0\end{pmatrix}$ האלכסון אפס ו-$a_{21}=-a_{12}$, ולכן $A^T=-A$. ב-$\begin{pmatrix}1&2\\-2&1\end{pmatrix}$ האלכסון לא אפס. $\begin{pmatrix}0&2\\2&0\end{pmatrix}$ ו-$\begin{pmatrix}0&-2\\-2&0\end{pmatrix}$ סימטריות.`,
      recap: String.raw`אנטי-סימטרית: אלכסון אפס וגם $a_{ji}=-a_{ij}$.` },
    { bankId: "24A-A-Q1c", recap: "דוגמה נגדית קטנה: שתי מטריצות אלכסוניות שמכפלתן אפס." },
    { bankId: "22A-B-Q3c", recap: String.raw`$(CD)^T=DC=-CD$, ולכן $CD$ אנטי-סימטרית.` },
  ],
});
