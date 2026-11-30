/* matrix_inverse, level 6: computing the inverse by row reduction (A|I) */
COURSE_LEVEL("matrix_inverse", {
  id: "C06", order: 6, icon: "🪜", title: "חישוב ההפכית בדירוג",
  goal: "לחשב הפכית בדירוג של המטריצה המורחבת (A|I), ולזהות מתי המטריצה אינה הפיכה.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>כותבים את $A$ ולידה את $I$, ומדרגים את <b>כל</b> השורה עד שבצד שמאל מתקבלת $I$:</p>
$$\left(A\,\middle|\,I\right)\ \longrightarrow\ \left(I\,\middle|\,A^{-1}\right)$$
<p>למה זה עובד? אם $E_k\cdots E_1A=I$ אז $E_k\cdots E_1=A^{-1}$, ואת אותן פעולות ביצענו גם על $I$ שבצד ימין.</p>
<div class="lesson-ex">דוגמה: $A=\begin{pmatrix}1&2\\3&7\end{pmatrix}$.
$$\left(\begin{array}{cc|cc}1&2&1&0\\3&7&0&1\end{array}\right)\xrightarrow{R_2\to R_2-3R_1}\left(\begin{array}{cc|cc}1&2&1&0\\0&1&-3&1\end{array}\right)\xrightarrow{R_1\to R_1-2R_2}\left(\begin{array}{cc|cc}1&0&7&-2\\0&1&-3&1\end{array}\right)$$
ולכן $A^{-1}=\begin{pmatrix}7&-2\\-3&1\end{pmatrix}$. בדיקה: $AA^{-1}=I$.</div>
<div class="lesson-rule">🔑 אם במהלך הדירוג מופיעה בצד שמאל שורת אפסים, $A$ <b>אינה</b> הפיכה ועוצרים.</div>
<div class="lesson-trap">⚠️ רק פעולות <b>שורה</b>, ועל שני הצדדים יחד. פעולת עמודה או פעולה רק על צד שמאל הורסות את התוצאה.</div>
` },
  questions: [
    { id: "C06-Q1",
      step: { type: "order",
        prompt: String.raw`סדרו את שלבי החישוב של ההפכית של $A=\begin{pmatrix}1&2\\3&7\end{pmatrix}$.`,
        lines: [
          String.raw`כותבים את $(A|I)$ עם השורות $(1\ \ 2\,|\,1\ \ 0)$ ו-$(3\ \ 7\,|\,0\ \ 1)$`,
          String.raw`$R_2\to R_2-3R_1$ נותן את השורה $(0\ \ 1\,|\,-3\ \ 1)$`,
          String.raw`$R_1\to R_1-2R_2$ נותן את השורה $(1\ \ 0\,|\,7\ \ -2)$`,
          String.raw`קוראים מצד ימין: $A^{-1}=\begin{pmatrix}7&-2\\-3&1\end{pmatrix}$`,
        ],
        explain: String.raw`קודם מאפסים מתחת לאלכסון, אחר כך מעליו, ורק כשבצד שמאל יש $I$ קוראים את ההפכית מצד ימין. הפעולה $R_1\to R_1-2R_2$ משתמשת בשורה השנייה החדשה, ולכן היא אחרי $R_2\to R_2-3R_1$.` },
      recap: "מדרגים למטה, אחר כך למעלה, וקוראים מימין." },
    { id: "C06-Q2",
      question: String.raw`בזמן הדירוג של $(A|I)$ התקבלה בצד שמאל שורה שכולה אפסים. מה אפשר להסיק?`,
      options: [
        { id: "a", value: String.raw`$A$ אינה הפיכה` },
        { id: "b", value: String.raw`$A$ הפיכה וההפכית שלה מכילה שורת אפסים` },
        { id: "c", value: "צריך להחליף שורות ולהמשיך, ובסוף תתקבל $I$" },
        { id: "d", value: String.raw`$A=0$` },
      ],
      correctId: "a",
      explanation: String.raw`שורת אפסים בצד שמאל פירושה שהצורה המדורגת של $A$ אינה $I$, ולכן $A$ אינה הפיכה. למטריצה הפיכה אין הפכית עם שורת אפסים, כי אז $A^{-1}A$ הייתה מכילה שורת אפסים ולא הייתה $I$. החלפת שורות לא מעלימה שורת אפסים. ו-$A$ לא חייבת להיות אפס, מספיק ששורה אחת תלויה באחרות.`,
      recap: "שורת אפסים בצד שמאל → לא הפיכה." },
    { id: "C06-Q3",
      step: { type: "numeric",
        prompt: String.raw`מהו האיבר בשורה $2$ ובעמודה $1$ של ההפכית של $\begin{pmatrix}1&0&0\\2&1&0\\0&0&1\end{pmatrix}$ ?`,
        answer: -2, tol: 0,
        explain: String.raw`זו האלמנטרית של $R_2\to R_2+2R_1$. ההפכית מבצעת $R_2\to R_2-2R_1$, ולכן האיבר הוא $-2$. בדירוג: $R_2\to R_2-2R_1$ על $(A|I)$ נותן מיד $(I|A^{-1})$.` },
      recap: "הפכית של אלמנטרית: הפעולה ההפוכה." },
    { bankId: "22A-A-Q3a", recap: "(A|I): R3 − R1, R2 − R3, R1 − R2, ואז R2/3." },
    { bankId: "23A-A-Q3a", recap: "מאפסים מתחת לאלכסון, אחר כך מעליו, וקוראים את ההפכית." },
    { bankId: "22B-B-Q3a", recap: "R3 − 3R1, חלוקה ב-3, ואז מאפסים מעל האלכסון." },
  ],
});
