# -*- coding: utf-8 -*-
"""B03 · בסיס ומימד — video script (build: tools/video/vid.py B03).

Source: courses/basis_dim/C03.js (goal: recognise a basis, the standard dimensions, n vectors in dimension n).
Exam anchor: 21A-B-Q1d (build a basis of R^3 that contains a basis of the column space of C, C singular), an open
part (bank key None) no guided quiz uses. The column-space basis it needs (21A-B-Q1c, a=0: {(1,5,2),(0,0,1)}) is
recalled on the way; neither part is a quiz item. Trap (bank pitfall): adding a vector that is already in the span
(here (1,5,3) = c1 + c3), and checking only that the new vector is nonzero.
Avoided on purpose: every C03 quiz item (dim M2x3, dim R3[x], the four R^3 sets incl. (1,1,0),(0,1,1),(1,0,1),
the R2[x] sets incl. 1+x, x+x^2, 1+x^2, extending {(1,0,0,0),(1,1,0,0)}, Sp{(1,1),(2,2),(3,3)}) and the lesson's
(1,2),(3,4) / (1,2),(3,6). Worked examples are new: {(1,2,0),(0,1,3),(1,0,1)} basis of R^3 (det 7);
{1-x, x-x^2, 1-x^2} three vectors in R2[x] but dependent ((1-x)+(x-x^2) = 1-x^2), so not a basis.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_basis_dim as bd

X = sp.symbols("x")

# ---------------------------------------------------------------- example 1: basis of R^3 by determinant
V1 = sp.Matrix([[1, 2, 0], [0, 1, 3], [1, 0, 1]])
assert V1.det() == 7
assert 1 * (1 * 1 - 3 * 0) == 1 and -2 * (0 * 1 - 3 * 1) == 6 and 1 + 6 == 7

# ---------------------------------------------------------------- example 2: three polynomials, dependent
p1, p2, p3 = 1 - X, X - X ** 2, 1 - X ** 2
assert sp.expand(p1 + p2 - p3) == 0
coords = lambda p: [sp.Poly(p, X).coeff_monomial(X ** i) for i in range(3)]
PM = sp.Matrix([coords(p1), coords(p2), coords(p3)])
assert PM == sp.Matrix([[1, -1, 0], [0, 1, -1], [1, 0, -1]]) and PM.det() == 0 and PM.rank() == 2

# ---------------------------------------------------------------- exam 21A-B-Q1d
Q = BANK["21A-B-Q1d"]
assert Q["contextId"] == "21A-B-c1b" and Q.get("correctId") is None
a = sp.symbols("a")
C = sp.Matrix([[1, 0, 0], [5, a, 0], [2, a, 1]])
assert C.det() == a
C0 = C.subs(a, 0)
c1, c2, c3 = C0[:, 0], C0[:, 1], C0[:, 2]
assert c2 == sp.zeros(3, 1) and C0.rank() == 2 and c1.row_join(c3).rank() == 2
e2 = sp.Matrix([0, 1, 0])
NB = c1.row_join(c3).row_join(e2)
assert NB == sp.Matrix([[1, 0, 0], [5, 0, 1], [2, 1, 0]]) and NB.det() == -1
assert 1 * (0 * 0 - 1 * 1) == -1
bad = sp.Matrix([1, 5, 3])
assert bad == c1 + c3 and c1.row_join(c3).row_join(bad).det() == 0          # the trap: nonzero, still in the span
assert "-1\\neq0" in Q["solution"].replace(" ", "")

# ---------------------------------------------------------------- stage pieces
DIMS = bd.lines("dm", ["\\dim\\mathbb{R}^n=n", "\\dim M_{m\\times n}=mn", "\\dim\\mathbb{R}_n[x]=n+1"], size=48, gap=34)
EX1 = bd.lines("e1", ["\\{(1,2,0),\\ (0,1,3),\\ (1,0,1)\\}", bd.pmat(V1),
                      "1\\cdot(1-0)-2\\cdot(0-3)+0=7\\neq0"], size=44, gap=30)
EX2 = bd.lines("e2", ["\\{1-x,\\ \\ x-x^2,\\ \\ 1-x^2\\}", "1-x\\ \\to\\ (1,-1,0)", "x-x^2\\ \\to\\ (0,1,-1)",
                      "1-x^2\\ \\to\\ (1,0,-1)", "(1-x)+(x-x^2)=1-x^2"], size=42, gap=22)
EXM = bd.lines("x", ["C=\\begin{pmatrix}1&0&0\\\\5&a&0\\\\2&a&1\\end{pmatrix},\\ \\ \\det C=a",
                     "a=0:\\ \\ C=\\begin{pmatrix}1&0&0\\\\5&0&0\\\\2&0&1\\end{pmatrix}",
                     "\\left\\{" + bd.col([1, 5, 2]) + "," + bd.col([0, 0, 1]) + "\\right\\}",
                     "\\begin{vmatrix}1&0&0\\\\5&0&1\\\\2&1&0\\end{vmatrix}=1\\cdot(0-1)=-1\\neq0"], size=36, gap=22)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>$C=\\begin{{pmatrix}}1&0&0\\\\5&a&0\\\\2&a&1\\end{{pmatrix}}$. '
        'בנו בסיס של $\\mathbb{R}^3$ שמכיל בסיס של מרחב העמודות של $C$, כאשר $C$ איננה הפיכה.</div>')

title = Scene("title", "", [
    P("בסרטון הזה נגדיר בסיס ומימד."),
    P("נכיר את המימדים של המרחבים המוכרים, ונלמד קיצור דרך חשוב: כמה וקטורים, באיזה מימד."),
    P("ובסוף נשלים קבוצה לבסיס של המרחב כולו, בשאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">B03 · תת-מרחבים, בסיס ומימד</div><h1>בסיס ומימד</h1>'
         '<p>לזהות בסיס, לדעת את המימדים הסטנדרטיים, ולהשתמש בכלל: n וקטורים ב-n מימדים.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("בסיס של מרחב הוא קבוצה שמקיימת שני דברים: היא פורשת את המרחב, והיא בלתי תלויה.", do=show("i-1")),
    P("כלומר, כל וקטור הוא צירוף שלה, ואין בה אף וקטור מיותר.", hold=0.2),
    P("למרחב יש הרבה בסיסים, אבל בכולם אותו מספר וקטורים. המספר הזה הוא המימד.", do=show("i-2")),
    P("המימד של $\\mathbb{R}^n$ הוא $n$.", say="המימד של אָר אֶן הוא אֶן.", do=show("dm-0")),
    P("מטריצות $m$ על $n$: מכפלת המספרים. ושתיים על שתיים, למשל, ממימד ארבע.",
      say="מטריצות אֶם על אֶן: מכפלת המספרים. ושתיים על שתיים, למשל, ממימד ארבע.", do=show("dm-1")),
    P("ופולינומים ממעלה $n$ לכל היותר: $n$ ועוד אחת, בגלל המקדם החופשי.",
      say="ופולינומים ממעלה אֶן לכל היותר: אֶן ועוד אחת, בגלל המקדם החופשי.", do=show("dm-2")),
    P("וקיצור הדרך: אם המימד הוא $n$, אז $n$ וקטורים בלתי תלויים הם כבר בסיס. לא צריך לבדוק פרישה.",
      say="וקיצור הדרך: אם המימד הוא אֶן, אז אֶן וקטורים בלתי תלויים הם כבר בסיס. לא צריך לבדוק פרישה.",
      do=show("i-3")),
    P("וב-$\\mathbb{R}^n$ בודקים את זה בדטרמיננטה: שונה מאפס, יש בסיס.",
      say="ובאָר אֶן בודקים את זה בדטרמיננטה: שונה מאפס, יש בסיס.", do=show("i-4"), hold=0.4),
], stage=f'<div class="ps-col">{DIMS}</div>',
   panel=st.card("i-1", "rule", "🔑 בסיס = פורשת + בלתי תלויה")
         + st.card("i-2", "plain", "מימד = מספר הוקטורים בבסיס")
         + st.card("i-3", "rule", "🔑 $\\dim V=n$: $\\ n$ וקטורים בת״ל הם בסיס")
         + st.card("i-4", "ex", "ב-$\\mathbb{R}^n$: $\\ \\det\\neq0$"))

ex1 = Scene("ex1", "דוגמה: בסיס", [
    P("האם שלושת הוקטורים האלה הם בסיס של $\\mathbb{R}^3$?", say="האם שלושת הוקטורים האלה הם בסיס של אָר שלוש?",
      do=show("e1-0")),
    P("יש בדיוק שלושה וקטורים, והמימד שלוש. לכן מספיק לבדוק אי-תלות.", do=show("a-1")),
    P("כותבים אותם כשורות של מטריצה, ומחשבים דטרמיננטה.", do=show("e1-1")),
    P("פיתוח לפי השורה הראשונה: אחת כפול אחת, פחות שתיים כפול מינוס שלוש. יוצא שבע.", do=show("e1-2")),
    P("שבע שונה מאפס, ולכן הוקטורים בלתי תלויים, ולכן הם בסיס.", do=show("a-2")),
    P("שימו לב שלא בדקנו בכלל שהם פורשים. הספירה עשתה את זה בשבילנו.", do=show("a-3"), hold=0.4),
], stage=f'<div class="ps-col">{EX1}</div>',
   panel=st.card("a-1", "plain", "3 וקטורים, $\\dim\\mathbb{R}^3=3$")
         + st.card("a-2", "plain", "$\\det=7\\neq0$: בסיס ✓")
         + st.card("a-3", "rule", "🔑 מספר נכון + בת״ל = בסיס"))

ex2 = Scene("ex2", "דוגמה: לא בסיס", [
    P("עכשיו שלושה פולינומים ממעלה שתיים לכל היותר. המימד של המרחב הזה גם הוא שלוש.", do=show("e2-0")),
    P("כל פולינום הופך לוקטור המקדמים שלו: מקדם חופשי, מקדם של $x$, ומקדם של $x$ בריבוע.",
      say="כל פולינום הופך לוקטור המקדמים שלו: מקדם חופשי, מקדם של אִקְס, ומקדם של אִקְס בריבוע.",
      do=show("e2-1", "e2-2", "e2-3")),
    P("והנה התלות: הפולינום הראשון ועוד השני נותנים בדיוק את השלישי.", do=show("e2-4", "b-1")),
    P("אז הקבוצה תלויה. השלישי מיותר, והיא לא בסיס, למרות שיש בה שלושה איברים.", do=show("b-2")),
    P("הפרישה שלה היא רק ממימד שתיים. היא לא מגיעה, למשל, לפולינום הקבוע אחת.", do=show("b-t")),
    P("המסקנה: הספירה נותנת קיצור דרך, אבל רק יחד עם אי-תלות.", hold=0.4),
], stage=f'<div class="ps-col">{EX2}</div>',
   panel=st.card("b-1", "plain", "$p_1+p_2=p_3$")
         + st.card("b-2", "plain", "תלויה: לא בסיס ✗")
         + st.card("b-t", "trap", "⚠️ שלושה איברים לא מבטיחים בסיס"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: נתונה המטריצה $C$ עם פרמטר $a$. מבקשים בסיס של $\\mathbb{R}^3$ שמכיל בסיס של מרחב העמודות שלה, כשהיא לא הפיכה.",
      say="שאלה ממבחן: נתונה המטריצה סִי עם פרמטר אֵיי. מבקשים בסיס של אָר שלוש שמכיל בסיס של מרחב העמודות שלה, כשהיא לא הפיכה.",
      do=show("x-0")),
    P("המטריצה משולשת תחתונה, אז הדטרמיננטה היא מכפלת האלכסון: $a$. היא לא הפיכה רק כש-$a=0$.",
      say="המטריצה משולשת תחתונה, אז הדטרמיננטה היא מכפלת האלכסון: אֵיי. היא לא הפיכה רק כשאֵיי שווה אפס.",
      do=show("x-1")),
    P("אז העמודה השנייה היא אפס, והראשונה והשלישית אינן כפולה זו של זו. הן הבסיס של מרחב העמודות.",
      do=show("x-2", "q-1")),
    P("זה מימד שתיים, וצריך מימד שלוש. חסר וקטור אחד.", hold=0.2),
    P("מוסיפים וקטור, למשל אפס, אחת, אפס, ובודקים שהשלושה בלתי תלויים.", do=show("q-2")),
    P("הדטרמיננטה שלהם יוצאת מינוס אחת, שונה מאפס. שלושה בלתי תלויים במימד שלוש: בסיס.",
      do=show("x-3", "q-3")),
    P("והמלכודת: להוסיף וקטור שכבר בפרישה. למשל אחת, חמש, שלוש, שהוא סכום שתי העמודות. הוא לא אפס, אבל הדטרמיננטה מתאפסת.",
      do=show("q-t")),
    P("לכן תמיד בודקים את שלושת הוקטורים יחד, לא רק את החדש.", hold=0.5),
], stage=f'<div class="ps-col">{EXM}</div>',
   panel=STEM
         + st.card("q-1", "plain", "בסיס העמודות: 2 וקטורים")
         + st.card("q-2", "plain", "מוסיפים $(0,1,0)$")
         + st.card("q-3", "rule", "🔑 $\\det=-1\\neq0$: בסיס של $\\mathbb{R}^3$")
         + st.card("q-t", "trap", "⚠️ $(1,5,3)$ כבר בפרישה: לא מתאים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בסיס פורש וגם בלתי תלוי, והמימד הוא מספר הוקטורים בבסיס.", do=show("r-1")),
    P("המימדים: $n$, מכפלת המידות, ומעלה ועוד אחת.", say="המימדים: אֶן, מכפלת המידות, ומעלה ועוד אחת.",
      do=show("r-2")),
    P("כשמספר הוקטורים שווה למימד, מספיק לבדוק אי-תלות. וב-$\\mathbb{R}^n$, דטרמיננטה.",
      say="כשמספר הוקטורים שווה למימד, מספיק לבדוק אי-תלות. ובאָר אֶן, דטרמיננטה.", do=show("r-3")),
    P("ומספר נכון בלבד לא מספיק. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{bd.lines("rc", ["\\dim\\mathbb{R}^n=n", "\\dim M_{m\\times n}=mn", "\\dim\\mathbb{R}_n[x]=n+1"], size=48, gap=34, shown=True)}</div>',
   panel=st.card("r-1", "rule", "🔑 בסיס = פורשת + בת״ל")
         + st.card("r-2", "plain", "מימד = מספר הוקטורים בבסיס")
         + st.card("r-3", "rule", "🔑 $n$ וקטורים, מימד $n$: בודקים בת״ל")
         + st.card("r-4", "trap", "⚠️ הספירה לבדה לא מספיקה"))

VIDEO = Video("B03", "basis_dim", "בסיס ומימד", [title, idea, ex1, ex2, exam, recap], bank={"21A-B-Q1d": None})
