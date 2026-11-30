# -*- coding: utf-8 -*-
"""D02 · פולינום אופייני ל-2×2 — video script (build: tools/video/vid.py D02).

Source: courses/diagonalization/C02.js (lesson + goal). Exam anchor: 23A-B-Q1d (prove that F^T, F of order 2, has
the same eigenvalues as F: the two characteristic polynomials coincide), an open proof part (bank key None) that no
guided quiz uses. Trap from the bank's pitfalls: same eigenvalues, NOT the same eigenvectors (shown on the worked
example (0 1;-2 3), computed below), and the bank writes det(F - lambda I) while the course writes det(lambda I - A):
for order 2 they are the same polynomial.
Avoided on purpose: every C02 quiz matrix ((3 1;2 2), (5 2;2 5), (1 4;2 3), (1 2;3 2), (2 1;4 5)) and the lesson
matrix (4 1;2 3). 22B-B-Q1a is avoided (its formula answers D01-Q2). Trace/det are shown only as a CHECK of roots.
Worked examples (new): (4 2;1 3): lambda^2-7lambda+10 -> 2, 5 (check 7, 10); (0 1;-2 3): lambda^2-3lambda+2 -> 1, 2
with the sign trap -(-1)(2) = +2.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as w

S, L = sp.Matrix, w.L
I2 = sp.eye(2)
# ---------------------------------------------------------------- the idea: Av = lambda v  <=>  (lambda I - A) v = 0
# ---------------------------------------------------------------- example 1
A1 = S([[4, 2], [1, 3]])
M1 = L * I2 - A1
assert M1 == S([[L - 4, -2], [-1, L - 3]])
p1 = w.charpoly(A1)
assert p1 == sp.expand((L - 4) * (L - 3) - 2) == L**2 - 7 * L + 10
assert sp.factor(p1) == (L - 5) * (L - 2) and sp.solve(p1, L) == [2, 5]
assert 2 + 5 == A1.trace() == 7 and 2 * 5 == A1.det() == 10
assert sp.expand((L - 4) * (L - 3)) == L**2 - 7 * L + 12

# ---------------------------------------------------------------- example 2: the sign trap
A2 = S([[0, 1], [-2, 3]])
M2 = L * I2 - A2
assert M2 == S([[L, -1], [2, L - 3]])
p2 = w.charpoly(A2)
assert p2 == sp.expand(L * (L - 3) - (-1) * 2) == L**2 - 3 * L + 2
assert sp.solve(p2, L) == [1, 2] and A2.trace() == 3 and A2.det() == 2
wrong = sp.expand(L * (L - 3) - 2)                        # forgetting the minus of -1
assert wrong == L**2 - 3 * L - 2 and not sp.solve(wrong, L)[0].is_integer

# ---------------------------------------------------------------- exam 23A-B-Q1d
Q = BANK["23A-B-Q1d"]
assert Q.get("contextId") is None and "F^T" in Q["question"] and Q.get("correctId") is None
a, b, c, d = sp.symbols("a b c d")
F = S([[a, b], [c, d]])
pF = sp.expand((F - L * I2).det())
pT = sp.expand((F.T - L * I2).det())
assert pF == pT == sp.expand(L**2 - (a + d) * L + a * d - b * c)
assert sp.expand((L * I2 - F).det()) == pF                    # order 2: det(F - lambda I) = det(lambda I - F)
# the trap: same eigenvalues, different eigenvectors (on A2)
assert w.is_eig(A2, S([1, 1]), 1) and A2.T * S([1, 1]) == S([-2, 4]) and w.multiple(A2.T, S([1, 1])) is None
assert w.charpoly(A2.T) == p2
assert "וקטורים עצמיים" in Q["pitfalls"][0]

# ---------------------------------------------------------------- stage pieces
DEF = w.stack("dd", [
    f'<div id="dd-0" class="dg-big h">$A\\vec v=\\lambda\\vec v$</div>',
    f'<div id="dd-1" class="dg-big h">$\\lambda\\vec v-A\\vec v=\\vec 0$</div>',
    f'<div id="dd-2" class="dg-big h">$(\\lambda I-A)\\vec v=\\vec 0$</div>',
])
PDEF = '<div id="dd-3" class="dg-big h">$p(\\lambda)=\\det(\\lambda I-A)=0$</div>'

X1 = w.row(w.mat("m1", M1, size=46, kind="d"), size=46)
X1P = [f'<div id="p1-{k}" class="dg-big h">${t}$</div>' for k, t in enumerate([
    "(\\lambda-4)(\\lambda-3)-(-2)(-1)", "=\\lambda^2-7\\lambda+12-2", "=\\lambda^2-7\\lambda+10=(\\lambda-2)(\\lambda-5)"])]
X2 = w.row(w.mat("m2a", A2, size=46), ("m2ar", "\\Rightarrow"), w.mat("m2", M2, size=46, kind="d"), size=46)
X2P = [f'<div id="p2-{k}" class="dg-big h">${t}$</div>' for k, t in enumerate([
    "\\lambda(\\lambda-3)-(-1)\\cdot2", "=\\lambda^2-3\\lambda+2=(\\lambda-1)(\\lambda-2)"])]

XF = w.row(w.mat("xf", [["a-\\lambda", "b"], ["c", "d-\\lambda"]], size=44, kind="d", tex=True),
           ("xf-eq", "=\\lambda^2-(a+d)\\lambda+ad-bc"), size=44)
XT = w.row(w.mat("xt", [["a-\\lambda", "c"], ["b", "d-\\lambda"]], size=44, kind="d", tex=True),
           ("xt-eq", "=\\lambda^2-(a+d)\\lambda+ad-cb"), size=44, pfx="xtw", hidden=True)
XTR = w.row(w.mat("xtr", A2.T, size=40), w.mat("xtv", [1, 1], size=40), "=", w.mat("xtrr", A2.T * S([1, 1]), size=40),
            size=40, pfx="xtrw", hidden=True)

STEM = ('<div class="qstem"><span class="qid">23A-B-Q1d</span>תהי $F$ מטריצה ריבועית מסדר 2 בעלת הערכים העצמיים '
        '$\\lambda_1$ ו-$\\lambda_2$. הוכיחו שלמטריצה המשוחלפת $F^T$ יש אותם הערכים העצמיים.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("ברמה הקודמת בדקנו וקטור שקיבלנו מוכן. אבל איך מוצאים את הערכים העצמיים בלי לנחש?"),
    P("בסרטון הזה נבנה את הפולינום האופייני של מטריצה מסדר שתיים, ונמצא את השורשים שלו."),
    P("ובסוף נוכיח טענה ממבחן על המטריצה המשוחלפת.", hold=0.4),
], stage='<div class="kicker">D02 · ליכסון</div><h1>פולינום אופייני ל-2×2</h1>'
         '<p>למצוא ערכים עצמיים של מטריצה מסדר 2 מהפולינום האופייני.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("נתחיל מההגדרה: $A\\vec v=\\lambda\\vec v$, עם וקטור שונה מאפס.",
      say="נתחיל מההגדרה: אֵיי כפול וִי שווה למדא כפול וִי, עם וקטור שונה מאפס.", do=show("dd-0")),
    P("מעבירים אגף: $\\lambda\\vec v$ פחות $A\\vec v$ שווה לוקטור האפס.",
      say="מעבירים אגף: למדא וִי פחות אֵיי וִי שווה לוקטור האפס.", do=hide("dd-0") + show("dd-1")),
    P("ומוציאים את הוקטור החוצה. בשביל זה כותבים $\\lambda$ כפול מטריצת היחידה.",
      say="ומוציאים את הוקטור החוצה. בשביל זה כותבים למדא כפול מטריצת היחידה.", do=hide("dd-1") + show("dd-2")),
    P("זו מערכת הומוגנית, ואנחנו מחפשים לה פתרון **שונה מאפס**.", do=show("i-1")),
    P("פתרון כזה קיים בדיוק כשהמטריצה $\\lambda I-A$ אינה הפיכה, כלומר כשהדטרמיננטה שלה אפס.",
      say="פתרון כזה קיים בדיוק כשהמטריצה למדא אַיי פחות אֵיי אינה הפיכה, כלומר כשהדטרמיננטה שלה אפס.",
      do=show("dd-3", "i-2")),
    P("הדטרמיננטה הזו היא פולינום ב-$\\lambda$, והוא נקרא **הפולינום האופייני**.",
      say="הדטרמיננטה הזו היא פולינום בלמדא, והוא נקרא הפולינום האופייני."),
    P("הערכים העצמיים הם בדיוק השורשים שלו.", do=show("i-3"), hold=0.4),
], stage=f'<div class="dg-col">{DEF}{PDEF}</div>',
   panel=st.card("i-1", "plain", "מחפשים $\\vec v\\neq\\vec 0$ שפותר מערכת הומוגנית")
         + st.card("i-2", "plain", "יש פתרון לא טריוויאלי $\\iff$ $\\lambda I-A$ לא הפיכה")
         + st.card("i-3", "rule", "🔑 $p(\\lambda)=\\det(\\lambda I-A)$, הערכים העצמיים הם השורשים"))

ex1 = Scene("ex1", "דוגמה ראשונה", [
    P("נתונה המטריצה ארבע, שתיים, אחת, שלוש. כותבים את $\\lambda I-A$.",
      say="נתונה המטריצה ארבע, שתיים, אחת, שלוש. כותבים את למדא אַיי פחות אֵיי."),
    P("על האלכסון: $\\lambda$ פחות האיבר. ומחוץ לאלכסון: האיברים עם סימן הפוך.",
      say="על האלכסון: למדא פחות האיבר. ומחוץ לאלכסון: האיברים עם סימן הפוך.",
      do=show("m1-c-0-0", "m1-c-1-1")),
    P("הדטרמיננטה: מכפלת האלכסון, פחות מכפלת האלכסון השני.",
      do=hide("m1-c-0-0", "m1-c-1-1") + show("p1-0", "a-1")),
    P("$\\lambda$ פחות ארבע כפול $\\lambda$ פחות שלוש, זה $\\lambda$ בריבוע פחות שבע $\\lambda$ ועוד שתים עשרה.",
      say="למדא פחות ארבע, כפול למדא פחות שלוש, זה למדא בריבוע פחות שבע למדא ועוד שתים עשרה.", do=show("p1-1")),
    P("ומינוס שתיים כפול מינוס אחת זה שתיים, ואותו מחסירים. נשאר עשר.", do=show("p1-2")),
    P("שני מספרים שסכומם שבע ומכפלתם עשר: שתיים וחמש. אלה הערכים העצמיים.", do=show("a-2")),
    P("ויש בדיקה מהירה: סכום הערכים העצמיים שווה לעקבה, סכום האלכסון. ארבע ועוד שלוש, שבע.", do=show("a-3")),
    P("והמכפלה שלהם שווה לדטרמיננטה של המטריצה: שתים עשרה פחות שתיים, עשר. הכול מסתדר.", hold=0.4),
], stage=f'<div class="dg-col">{X1}{"".join(X1P)}</div>',
   panel=st.card("a-1", "ex", "$\\lambda I-A=\\begin{pmatrix}\\lambda-4&-2\\\\-1&\\lambda-3\\end{pmatrix}$")
         + st.card("a-2", "rule", "🔑 $\\lambda=2,\\ \\lambda=5$")
         + st.card("a-3", "plain", "בדיקה: $2+5=7=4+3$, $\\ 2\\cdot5=10=12-2$"))

ex2 = Scene("ex2", "מלכודת הסימן", [
    P("דוגמה שנייה: אפס, אחת, מינוס שתיים, שלוש. כאן כדאי להיזהר בסימנים.", do=show("m2ar")),
    P("ב-$\\lambda I-A$ האחת הופכת למינוס אחת, והמינוס שתיים הופך לשתיים.",
      say="בלמדא אַיי פחות אֵיי האחת הופכת למינוס אחת, והמינוס שתיים הופך לשתיים.",
      do=show("m2-c-0-1", "m2-c-1-0")),
    P("הדטרמיננטה: $\\lambda$ כפול $\\lambda$ פחות שלוש, פחות מינוס אחת כפול שתיים.",
      say="הדטרמיננטה: למדא כפול למדא פחות שלוש, פחות, מינוס אחת כפול שתיים.",
      do=hide("m2-c-0-1", "m2-c-1-0") + show("p2-0")),
    P("פחות כפול מינוס נותן פלוס: מוסיפים שתיים. התוצאה: $\\lambda$ בריבוע פחות שלוש $\\lambda$ ועוד שתיים.",
      say="פחות כפול מינוס נותן פלוס: מוסיפים שתיים. התוצאה: למדא בריבוע פחות שלוש למדא ועוד שתיים.",
      do=show("p2-1", "b-1")),
    P("השורשים: אחת ושתיים. ובדיקה: הסכום שלוש הוא העקבה, והמכפלה שתיים היא הדטרמיננטה.", do=show("b-2")),
    P("מי ששוכח את המינוס מקבל מינוס שתיים בסוף, ושורשים שבכלל לא שלמים. הבדיקה עם העקבה תופסת את זה.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="dg-col">{X2}{"".join(X2P)}</div>',
   panel=st.card("b-1", "ex", "$p(\\lambda)=\\lambda^2-3\\lambda+2$")
         + st.card("b-2", "rule", "🔑 $\\lambda=1,\\ 2$; $\\ 1+2=3$, $\\ 1\\cdot2=2$")
         + st.card("b-t", "trap", "⚠️ מחסירים את מכפלת האלכסון השני <b>עם</b> הסימנים שלה"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מטריצה $F$ מסדר שתיים. צריך להוכיח שלמשוחלפת שלה יש אותם ערכים עצמיים.",
      say="שאלה ממבחן: מטריצה אֶף מסדר שתיים. צריך להוכיח שלמשוחלפת שלה יש אותם ערכים עצמיים."),
    P("הרעיון: נראה שלשתיהן אותו פולינום אופייני. אז גם השורשים שלהן זהים."),
    P("כותבים את $F$ באותיות: $a$, $b$, $c$, $d$. ומחשבים את הדטרמיננטה של $F$ פחות $\\lambda I$.",
      say="כותבים את אֶף באותיות: אֵיי, בִּי, סִי, דִּי. ומחשבים את הדטרמיננטה של אֶף פחות למדא אַיי.",
      do=show("x-1")),
    P("מקבלים $\\lambda$ בריבוע, פחות $a$ ועוד $d$ כפול $\\lambda$, ועוד $ad$ פחות $bc$.",
      say="מקבלים למדא בריבוע, פחות, אֵיי ועוד דִּי בסוגריים כפול למדא, ועוד אֵיי דִּי פחות בִּי סִי.", do=show("xf-eq")),
    P("בפתרון הרשמי כתוב $F$ פחות $\\lambda I$, ולא $\\lambda I$ פחות $F$. במטריצה מסדר שתיים זה אותו פולינום בדיוק.",
      say="בפתרון הרשמי כתוב אֶף פחות למדא אַיי, ולא למדא אַיי פחות אֶף. במטריצה מסדר שתיים זה אותו פולינום בדיוק.",
      do=show("x-n")),
    P("במשוחלפת, $b$ ו-$c$ מחליפים מקום. האלכסון נשאר אותו אלכסון.",
      say="במשוחלפת, בִּי וסִי מחליפים מקום. האלכסון נשאר אותו אלכסון.", do=show("xtw", "xt-c-0-1", "xt-c-1-0")),
    P("לכן הדטרמיננטה שווה ל-$\\lambda$ בריבוע פחות $a$ ועוד $d$ כפול $\\lambda$, ועוד $ad$ פחות $cb$. אותו פולינום.",
      say="לכן הדטרמיננטה שווה ללמדא בריבוע פחות, אֵיי ועוד דִּי בסוגריים כפול למדא, ועוד אֵיי דִּי פחות סִי בִּי. אותו פולינום.",
      do=hide("xt-c-0-1", "xt-c-1-0") + show("xt-eq", "x-2")),
    P("פולינום זהה, ולכן אותם שורשים, כלומר אותם ערכים עצמיים. וזו ההוכחה.", do=show("x-3")),
    P("והמלכודת: אותם **ערכים** עצמיים, לא אותם **וקטורים**. לדוגמה, אחת, אחת שייך לערך אחת של המטריצה הקודמת.",
      say="והמלכודת: אותם ערכים עצמיים, לא אותם וקטורים. לדוגמה, אחת, אחת שייך לערך אחת של המטריצה הקודמת.",
      do=show("xtrw", "x-t")),
    P("אבל המשוחלפת שולחת אותו למינוס שתיים, ארבע, שאינו כפולה שלו.", hold=0.5),
], stage=f'<div class="dg-col">{XF}{XT}{XTR}</div>',
   panel=STEM
         + st.card("x-1", "ex", "$F=\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix},\\ F^T=\\begin{pmatrix}a&c\\\\b&d\\end{pmatrix}$")
         + st.card("x-n", "plain", "$\\det(F-\\lambda I)=\\det(\\lambda I-F)$ בסדר 2")
         + st.card("x-2", "rule", "🔑 אותו פולינום אופייני")
         + st.card("x-3", "rule", "🔑 אותם שורשים = אותם ערכים עצמיים")
         + st.card("x-t", "trap", "⚠️ הוקטורים העצמיים יכולים להיות שונים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: $\\lambda$ ערך עצמי בדיוק כש-$\\lambda I-A$ לא הפיכה.",
      say="לסיכום: למדא ערך עצמי בדיוק כשלמדא אַיי פחות אֵיי לא הפיכה.", do=show("r-1")),
    P("לכן פותרים את המשוואה: הדטרמיננטה של $\\lambda I-A$ שווה אפס.",
      say="לכן פותרים את המשוואה: הדטרמיננטה של למדא אַיי פחות אֵיי שווה אפס.", do=show("r-2")),
    P("זהירות בסימנים מחוץ לאלכסון.", do=show("r-3")),
    P("ובודקים: הסכום הוא העקבה, והמכפלה היא הדטרמיננטה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="dg-col"><div class="dg-big">$p(\\lambda)=\\det(\\lambda I-A)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\lambda$ ערך עצמי $\\iff$ $\\lambda I-A$ לא הפיכה")
         + st.card("r-2", "rule", "🔑 שורשי $p(\\lambda)$")
         + st.card("r-3", "trap", "⚠️ סימנים מחוץ לאלכסון")
         + st.card("r-4", "rule", "🔑 סכום = עקבה, מכפלה = דטרמיננטה"))

VIDEO = Video("D02", "diagonalization", "פולינום אופייני ל-2×2", [title, idea, ex1, ex2, exam, recap],
              bank={"23A-B-Q1d": None})
