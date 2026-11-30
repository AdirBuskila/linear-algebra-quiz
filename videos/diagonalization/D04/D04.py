# -*- coding: utf-8 -*-
"""D04 · ערכים עצמיים של מטריצה 3×3 — video script (build: tools/video/vid.py D04).

Source: courses/diagonalization/C04.js (lesson + goal). Exam anchor: 21A-A-Q3c (all eigenvalues and eigenvectors of
B=(6 0 2; 1 4 0; 0 0 3), expand along row 3: 3, 4, 6), an open part (bank key None) that no guided quiz uses. Its
trap is the bank's pitfall: the factor (lambda-3) from row 3, then the eigenvector of 3 (checked by Bv = 3v).
Avoided on purpose: every C04 quiz matrix ((2 5 7;0 3 1;0 0 3), (1 0 0;4 5 2;0 2 5), (6 0 2;0 3 0;2 0 6),
(2 0 1;0 5 0;1 0 2)) and the lesson matrix (3 1 0;2 2 0;5 7 6). No triangular-matrix shortcut is stated (C04-Q1).
Worked example (new): (4 0 1; 2 3 2; 1 0 4): expand along column 2 -> (3-lambda)... = (lambda-3)^2(lambda-5),
3, 3, 5, trace 11, det 45; the sign chessboard for an off-diagonal entry is shown on the same matrix.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as w

S, L = sp.Matrix, w.L

def minor(M, i, j):
    N = M.copy(); N.row_del(i); N.col_del(j)
    return N

# ---------------------------------------------------------------- worked example
A = S([[4, 0, 1], [2, 3, 2], [1, 0, 4]])
MA = L * sp.eye(3) - A
assert MA.col(1) == S([0, L - 3, 0])
m11 = minor(MA, 1, 1)
assert m11 == S([[L - 4, -1], [-1, L - 4]]) and (-1) ** (1 + 1) == 1
assert sp.expand(m11.det()) == sp.expand((L - 4) ** 2 - 1) == L**2 - 8 * L + 15
assert sp.factor(MA.det()) == (L - 5) * (L - 3) ** 2
assert 3 + 3 + 5 == A.trace() == 11 and 3 * 3 * 5 == A.det() == 45
assert A.det() == 3 * minor(A, 1, 1).det() == 3 * 15
# the sign chessboard: entry (1,2) (0-based (0,1)) has sign -
signs = [[(-1) ** (i + j) for j in range(3)] for i in range(3)]
assert signs == [[1, -1, 1], [-1, 1, -1], [1, -1, 1]]
assert sum(MA[i, 1] * (-1) ** (i + 1) * minor(MA, i, 1).det() for i in range(3)).expand() == MA.det().expand()

# ---------------------------------------------------------------- exam 21A-A-Q3c
Q = BANK["21A-A-Q3c"]
assert Q["contextId"] == "21A-A-c3b" and Q.get("correctId") is None
B = S([[6, 0, 2], [1, 4, 0], [0, 0, 3]])
MB = L * sp.eye(3) - B
assert MB.row(2) == S([[0, 0, L - 3]])
mb = minor(MB, 2, 2)
assert mb == S([[L - 6, 0], [-1, L - 4]]) and sp.expand(mb.det() - (L - 6) * (L - 4)) == 0
assert sp.factor(MB.det()) == (L - 6) * (L - 4) * (L - 3)
assert 3 + 4 + 6 == B.trace() == 13 and 3 * 4 * 6 == B.det() == 72
V = {3: S([-2, 2, 3]), 4: S([0, 1, 0]), 6: S([2, 1, 0])}
for l, v in V.items():
    assert w.is_eig(B, v, l) and 3 - w.rank(l * sp.eye(3) - B) == 1
assert B * V[3] == S([-6, 6, 9]) and 3 * S([-sp.Rational(2, 3), sp.Rational(2, 3), 1]) == V[3]
E3 = w.elim(3 * sp.eye(3) - B, [("add", 1, sp.Rational(-1, 3), 0)])
assert E3.states[0][0][:, :3] == S([[-3, 0, -2], [-1, -1, 0], [0, 0, 0]])
assert E3.M[:, :3] == S([[-3, 0, -2], [0, -1, sp.Rational(2, 3)], [0, 0, 0]])
assert "\\frac23" in Q["solution"] and "2\\\\1\\\\0" in Q["solution"]

# ---------------------------------------------------------------- stage pieces
XA = w.mat("ma", MA, size=40, kind="d", gap=28)
XA1 = ('<div id="ma1" class="dg-big h" style="font-size:40px">$(\\lambda-3)\\begin{vmatrix}\\lambda-4&-1\\\\-1&\\lambda-4\\end{vmatrix}'
       '$</div>')
XA2 = '<div id="ma2" class="dg-big h" style="font-size:40px">$=(\\lambda-3)\\left[(\\lambda-4)^2-1\\right]=(\\lambda-3)^2(\\lambda-5)$</div>'
CH = w.mat("ch", [["+", "-", "+"], ["-", "+", "-"], ["+", "-", "+"]], size=40, tex=True, hidden=True)
XB = w.mat("mb", MB, size=38, kind="d", gap=26)
XB1 = ('<div id="mb1" class="dg-big h" style="font-size:38px">$(\\lambda-3)\\begin{vmatrix}\\lambda-6&0\\\\-1&\\lambda-4\\end{vmatrix}'
       '=(\\lambda-3)(\\lambda-6)(\\lambda-4)$</div>')
XB3 = w.stack("xb3", [w.steps("e3", E3, size=38, gap=26)])

STEM = ('<div class="qstem"><span class="qid">21A-A-Q3c</span>נתונה $B=\\begin{pmatrix}6&0&2\\\\1&4&0\\\\0&0&3\\end{pmatrix}$. '
        'מצאו את כל הערכים העצמיים והווקטורים העצמיים של $B$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו חישבנו פולינום אופייני של מטריצה מסדר שתיים. בסרטון הזה עוברים לסדר שלוש."),
    P("נלמד לבחור שורה או עמודה עם הרבה אפסים, כך שהפולינום יגיע כמעט מפורק."),
    P("ונבדוק את התשובה עם העקבה והדטרמיננטה. בסוף, שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">D04 · ליכסון</div><h1>ערכים עצמיים של מטריצה 3×3</h1>'
         '<p>פיתוח לפי שורה או עמודה עם אפסים, ובדיקה עם עקבה ודטרמיננטה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("בסדר שלוש הפולינום האופייני ממעלה שלישית. לפתוח הכול ואז לחפש שורשים של פולינום ממעלה שלוש זה קשה."),
    P("הטריק: מפתחים את הדטרמיננטה לפי שורה או עמודה שכמעט כולה אפסים.", do=show("i-1")),
    P("אם יש בה איבר אחד בלבד ששונה מאפס, מקבלים אותו כגורם, כפול דטרמיננטה קטנה מסדר שתיים.", do=show("i-2")),
    P("לכל מקום יש סימן, לפי לוח שחמט: פלוס בפינה, ומתחלפים בכל צעד.", do=show("ch")),
    P("על האלכסון הסימן תמיד פלוס. מחוץ לו, צריך לבדוק.", do=show("ch-c-1-1", "i-t"), hold=0.4),
], stage=f'<div class="dg-col">{CH}</div>',
   panel=st.card("i-1", "rule", "🔑 מפתחים לפי שורה או עמודה עם אפסים")
         + st.card("i-2", "plain", "איבר יחיד: הוא כפול דטרמיננטה $2\\times2$")
         + st.card("i-t", "trap", "⚠️ סימן המקום $(-1)^{i+j}$"))

ex1 = Scene("ex1", "דוגמה", [
    P("המטריצה: ארבע, אפס, אחת; שתיים, שלוש, שתיים; אחת, אפס, ארבע. כותבים את $\\lambda I-A$.",
      say="המטריצה: ארבע, אפס, אחת; שתיים, שלוש, שתיים; אחת, אפס, ארבע. כותבים את למדא אַיי פחות אֵיי."),
    P("איפה כדאי לפתח? בעמודה השנייה יש שני אפסים.", do=show("ma-col-1")),
    P("האיבר היחיד שנשאר הוא $\\lambda$ פחות שלוש, והוא על האלכסון. לכן הסימן פלוס.",
      say="האיבר היחיד שנשאר הוא למדא פחות שלוש, והוא על האלכסון. לכן הסימן פלוס.",
      do=hide("ma-col-1") + show("ma-c-1-1")),
    P("מוחקים את השורה והעמודה שלו, ונשארת דטרמיננטה מסדר שתיים.", do=show("ma1", "a-1")),
    P("$\\lambda$ פחות ארבע בריבוע, פחות אחת. וזה מתפרק לשלוש ולחמש.",
      say="למדא פחות ארבע בסוגריים בריבוע, פחות אחת. וזה מתפרק לשלוש ולחמש.", do=hide("ma-c-1-1") + show("ma2")),
    P("יחד עם הגורם שבחוץ: שלוש מופיע פעמיים. הערכים העצמיים הם שלוש, שלוש וחמש.", do=show("a-2")),
    P("עכשיו בדיקה. הסכום, אחת עשרה, צריך להיות העקבה: ארבע ועוד שלוש ועוד ארבע. נכון.", do=show("a-3")),
    P("והמכפלה, ארבעים וחמש, צריכה להיות הדטרמיננטה של המטריצה. גם היא מפותחת לפי העמודה השנייה: שלוש כפול חמש עשרה.",
      do=show("a-4")),
    P("ושימו לב לשורש הכפול: שלוש נספר פעמיים, גם בסכום וגם במכפלה.", hold=0.4),
], stage=f'<div class="dg-col">{XA}{XA1}{XA2}</div>',
   panel=st.card("a-1", "ex", "פיתוח לפי עמודה 2, סימן $+$")
         + st.card("a-2", "rule", "🔑 $\\lambda=3,3,5$")
         + st.card("a-3", "plain", "$3+3+5=11=\\mathrm{Tr}A$")
         + st.card("a-4", "plain", "$3\\cdot3\\cdot5=45=\\det A$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: כל הערכים העצמיים והווקטורים העצמיים של מטריצה מסדר שלוש."),
    P("בשורה השלישית של $\\lambda I-B$ יש שני אפסים, והאיבר $\\lambda$ פחות שלוש על האלכסון.",
      say="בשורה השלישית של למדא אַיי פחות בִּי יש שני אפסים, והאיבר למדא פחות שלוש על האלכסון.",
      do=show("mb-row-2")),
    P("מפתחים לפיה. הדטרמיננטה הקטנה כבר משולשית: אפס מעל האלכסון, ולכן היא מכפלת האלכסון.",
      do=hide("mb-row-2") + show("mb1")),
    P("הערכים העצמיים: שלוש, ארבע ושש. בדיקה: סכום שלוש עשרה, כמו העקבה. מכפלה שבעים ושתיים, כמו הדטרמיננטה.",
      do=show("x-1")),
    P("עכשיו הוקטורים. נתחיל מהקשה: הערך שלוש. השורה השלישית מתאפסת מיד.",
      do=hide("mb", "mb1") + show("e3-s0")),
    P("מחסירים מהשורה השנייה שליש מהראשונה, ונשארות שתי משוואות.", do=hide("e3-s0") + show("e3-s1")),
    P("$z$ חופשי. מהראשונה: $x$ שווה מינוס שני שלישים $z$. ומהשנייה: $y$ שווה שני שלישים $z$.",
      say="זֶד חופשי. מהראשונה: אִקְס שווה מינוס שני שלישים זֶד. ומהשנייה: וַואי שווה שני שלישים זֶד."),
    P("כדי להיפטר מהשברים בוחרים $z=3$: הוקטור מינוס שתיים, שתיים, שלוש.",
      say="כדי להיפטר מהשברים בוחרים זֶד שווה שלוש: הוקטור מינוס שתיים, שתיים, שלוש.", do=show("x-2")),
    P("בדיקה: $B$ שולחת אותו למינוס שש, שש, תשע. פי שלוש בדיוק.",
      say="בדיקה: בִּי שולחת אותו למינוס שש, שש, תשע. פי שלוש בדיוק.", do=show("x-t")),
    P("באותה דרך, לארבע יוצא אפס, אחת, אפס, ולשש יוצא שתיים, אחת, אפס.", do=show("x-3")),
    P("והמלכודת: לשכוח שהגורם $\\lambda$ פחות שלוש הגיע מהשורה השלישית, ולאבד ערך עצמי.",
      say="והמלכודת: לשכוח שהגורם למדא פחות שלוש הגיע מהשורה השלישית, ולאבד ערך עצמי.", hold=0.5),
], stage=f'<div class="dg-col">{XB}{XB1}{XB3}</div>',
   panel=STEM
         + st.card("x-1", "ex", "$p(\\lambda)=(\\lambda-3)(\\lambda-4)(\\lambda-6)$")
         + st.card("x-2", "rule", "🔑 $\\lambda=3$: $\\ (-2,2,3)^T$")
         + st.card("x-t", "plain", "$B(-2,2,3)^T=(-6,6,9)^T$")
         + st.card("x-3", "rule", "🔑 $\\lambda=4$: $(0,1,0)^T$, $\\ \\lambda=6$: $(2,1,0)^T$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בסדר שלוש מחפשים שורה או עמודה עם אפסים, ומפתחים לפיה.", do=show("r-1")),
    P("סימן המקום לפי לוח השחמט. על האלכסון הוא תמיד פלוס.", do=show("r-2")),
    P("שורש כפול נספר פעמיים.", do=show("r-3")),
    P("ובודקים: הסכום הוא העקבה, והמכפלה היא הדטרמיננטה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="dg-col">{w.mat("rc", [["+", "-", "+"], ["-", "+", "-"], ["+", "-", "+"]], size=40, tex=True)}</div>',
   panel=st.card("r-1", "rule", "🔑 פיתוח לפי שורה או עמודה עם אפסים")
         + st.card("r-2", "trap", "⚠️ סימן המקום $(-1)^{i+j}$")
         + st.card("r-3", "plain", "שורש כפול נספר פעמיים")
         + st.card("r-4", "rule", "🔑 סכום = עקבה, מכפלה = דטרמיננטה"))

VIDEO = Video("D04", "diagonalization", "ערכים עצמיים של מטריצה 3×3", [title, idea, ex1, exam, recap],
              bank={"21A-A-Q3c": None})
