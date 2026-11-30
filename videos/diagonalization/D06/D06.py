# -*- coding: utf-8 -*-
"""D06 · בניית P ו-D ובדיקה — video script (build: tools/video/vid.py D06).

Source: courses/diagonalization/C06.js (lesson + goal). Exam anchor: 21B-B-Q3d (B=(-2 1 -1; 1 2 3; 1 -1 0):
eigenvalues 0, 1, -1 distinct -> diagonalizable; D=diag(0,1,-1), P=(-1 -1 -3; -1 -2 -1; 1 1 2) as in the bank),
an open part (bank key None) that no guided quiz uses. Traps from the bank's pitfalls: the column order of P vs D,
and a zero vector as a column. BP=PD is computed here although the question does not ask for it.
Avoided on purpose: every C06 quiz matrix ((3 1;2 2) with P=(1 1;-2 1)) and the lesson matrix (4 1;2 3). No general
"eigenvalues of A^k are lambda^k" rule is stated (C06-Q4); powers are shown only as A^3 = P D^3 P^-1 on the example.
Worked example (new): (5 4;1 2) with P=(4 1;1 -1), D=diag(6,1): AP=PD=(24 1;6 -1); swapping D alone breaks it;
A^3 = P D^3 P^-1 = (173 172; 43 44), checked against A*A*A.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as w

S, L = sp.Matrix, w.L
# ---------------------------------------------------------------- worked example
A = S([[5, 4], [1, 2]])
P1 = S([[4, 1], [1, -1]])
D1 = sp.diag(6, 1)
assert w.is_eig(A, P1[:, 0], 6) and w.is_eig(A, P1[:, 1], 1)
assert A * P1 == P1 * D1 == S([[24, 1], [6, -1]])
Dbad = sp.diag(1, 6)
assert P1 * Dbad == S([[4, 6], [1, -6]]) and P1 * Dbad != A * P1
assert A * P1[:, 0] == S([24, 6]) == 6 * P1[:, 0]
Pinv = P1.inv()
assert Pinv == sp.Rational(1, 5) * S([[1, 1], [1, -4]]) and P1.det() == -5
assert D1 ** 3 == sp.diag(216, 1)
assert P1 * D1 ** 3 == S([[864, 1], [216, -1]])
assert P1 * D1 ** 3 * Pinv == A ** 3 == S([[173, 172], [43, 44]])
assert A * A == S([[29, 28], [7, 8]])

# ---------------------------------------------------------------- exam 21B-B-Q3d
Q = BANK["21B-B-Q3d"]
assert Q.get("contextId") is None and Q.get("correctId") is None
B = S([[-2, 1, -1], [1, 2, 3], [1, -1, 0]])
MB = L * sp.eye(3) - B
assert MB == S([[L + 2, -1, 1], [-1, L - 2, -3], [-1, 1, L]])
terms = [sp.expand(MB[0, j] * (-1) ** j * MB.minor_submatrix(0, j).det()) for j in range(3)]
assert terms == [L**3 - L + 6, -L - 3, L - 3] and sum(terms) == L**3 - L
assert sp.factor(MB.det()) == L * (L - 1) * (L + 1) and B.trace() == 0 and B.det() == 0
V = {0: S([-1, -1, 1]), 1: S([-1, -2, 1]), -1: S([-3, -1, 2])}
for l, v in V.items():
    assert w.is_eig(B, v, l)
assert (0 * sp.eye(3) - B).rref()[0] == S([[1, 0, 1], [0, 1, 1], [0, 0, 0]])
assert (-1 * sp.eye(3) - B).rref()[0] == S([[1, 0, sp.Rational(3, 2)], [0, 1, sp.Rational(1, 2)], [0, 0, 0]])
PB = S.hstack(V[0], V[1], V[-1])
DB = sp.diag(0, 1, -1)
assert PB == S([[-1, -1, -3], [-1, -2, -1], [1, 1, 2]]) and PB.det() == -1
assert B * PB == PB * DB == S([[0, -1, 3], [0, -2, 1], [0, 1, -2]])
assert "-1&-1&-3" in Q["solution"].replace(" ", "")

# ---------------------------------------------------------------- stage pieces
EQ1 = w.row(w.mat("ea", A, size=40), w.mat("ep", P1, size=40), ("e-eq", "="), w.mat("eap", A * P1, size=40, reveal=True),
            size=40)
EQ2 = w.row(w.mat("fp", P1, size=40), w.mat("fd", D1, size=40), ("f-eq", "="), w.mat("fpd", P1 * D1, size=40, reveal=True),
            size=40, pfx="frow", hidden=True)
EQ3 = w.row(w.mat("gp", P1, size=40), w.mat("gd", Dbad, size=40), "=", w.mat("gpd", P1 * Dbad, size=40),
            size=40, pfx="grow", hidden=True)
EQ = w.stack("eqs", [f'<div id="eq-ok">{EQ2}</div>', f'<div id="eq-bad">{EQ3}</div>'])
PW = [f'<div id="pw-{k}" class="dg-big h" style="font-size:40px">${t}$</div>' for k, t in enumerate([
    "A=PDP^{-1}\\ \\Rightarrow\\ A^3=PD^3P^{-1}",
    "D^3=\\begin{pmatrix}216&0\\\\0&1\\end{pmatrix},\\quad P^{-1}=\\frac15\\begin{pmatrix}1&1\\\\1&-4\\end{pmatrix}",
    "A^3=\\begin{pmatrix}173&172\\\\43&44\\end{pmatrix}"])]
XB = w.mat("xb", MB, size=36, kind="d", gap=24)
XB1 = ('<div id="xb1" class="dg-big h" style="font-size:34px">$(\\lambda^3-\\lambda+6)+(-\\lambda-3)+(\\lambda-3)'
       '=\\lambda(\\lambda-1)(\\lambda+1)$</div>')
XP = w.row(w.mat("xp", PB, size=36), w.mat("xd", DB, size=36), size=36, pfx="xpw", hidden=True)
XC = w.row("BP=PD=", w.mat("xc", B * PB, size=36), size=36, pfx="xcw", hidden=True)

STEM = ('<div class="qstem"><span class="qid">21B-B-Q3d</span>נתונה $B=\\begin{pmatrix}-2&1&-1\\\\1&2&3\\\\1&-1&0\\end{pmatrix}$. '
        'האם $B$ ניתנת ללכסון? אם כן, מצאו $D$ אלכסונית ו-$P$ הפיכה עם $D=P^{-1}BP$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו מצאנו ערכים עצמיים, וקטורים עצמיים, ובדקנו אם אפשר ללכסן."),
    P("בסרטון הזה נבנה את הליכסון עצמו: את המטריצה $P$ ואת המטריצה האלכסונית $D$, ונבדוק שהן נכונות.",
      say="בסרטון הזה נבנה את הליכסון עצמו: את המטריצה פִּי ואת המטריצה האלכסונית דִּי, ונבדוק שהן נכונות."),
    P("וגם נראה למה זה טוב: חישוב חזקות של מטריצה.", hold=0.4),
], stage='<div class="kicker">D06 · ליכסון</div><h1>בניית P ו-D ובדיקה</h1>'
         '<p>לבנות $P$ ו-$D$ מהוקטורים והערכים העצמיים, לבדוק $AP=PD$, ולחשב חזקות.</p>', layout="title")

idea = Scene("idea", "דוגמה", [
    P("נחזור למטריצה חמש, ארבע, אחת, שתיים. לשש מצאנו את הוקטור ארבע, אחת, ולאחת את הוקטור אחת, מינוס אחת."),
    P("את הוקטורים שמים **כעמודות** של $P$. ועל האלכסון של $D$ שמים את הערכים, **באותו סדר**.",
      say="את הוקטורים שמים כעמודות של פִּי. ועל האלכסון של דִּי שמים את הערכים, באותו סדר.",
      do=show("ep-col-0", "ep-col-1", "i-1")),
    P("למה זה עובד? העמודה הראשונה של $AP$ היא $A$ כפול הוקטור הראשון, כלומר שש פעמים הוקטור.",
      say="למה זה עובד? העמודה הראשונה של אֵיי פִּי היא אֵיי כפול הוקטור הראשון, כלומר שש פעמים הוקטור.",
      do=hide("ep-col-1") + show("eap-v-0-0", "eap-v-1-0")),
    P("והשנייה: פעם אחת הוקטור השני.", do=hide("ep-col-0") + show("ep-col-1", "eap-v-0-1", "eap-v-1-1")),
    P("ומה עושה הכפל ב-$D$ מימין? הוא מכפיל כל עמודה של $P$ בערך שלה. בדיוק אותו דבר.",
      say="ומה עושה הכפל בדִּי מימין? הוא מכפיל כל עמודה של פִּי בערך שלה. בדיוק אותו דבר.",
      do=hide("ep-col-1") + show("frow", "fpd-v-0-0", "fpd-v-1-0", "fpd-v-0-1", "fpd-v-1-1", "i-2")),
    P("לכן $AP$ שווה ל-$PD$. וכדי לבדוק, מחשבים את שני האגפים. לא צריך להפוך את $P$.",
      say="לכן אֵיי פִּי שווה לפִּי דִּי. וכדי לבדוק, מחשבים את שני האגפים. לא צריך להפוך את פִּי.", do=show("i-3")),
    P("והמלכודת: אם הופכים את הסדר רק ב-$D$, העמודה הראשונה מוכפלת באחת במקום בשש.",
      say="והמלכודת: אם הופכים את הסדר רק בדִּי, העמודה הראשונה מוכפלת באחת במקום בשש.",
      do=hide("eq-ok") + show("grow", "i-t")),
    P("ארבע, אחת לא שווה לעשרים וארבע, שש. השוויון נשבר.", hold=0.4),
], stage=f'<div class="dg-col">{EQ1}{EQ}</div>',
   panel=st.card("i-1", "rule", "🔑 עמודה $j$ של $P$: הוקטור של האיבר $j$ ב-$D$")
         + st.card("i-2", "plain", "$PD$: כל עמודה כפול הערך שלה")
         + st.card("i-3", "rule", "🔑 בודקים $AP=PD$ בשני האגפים")
         + st.card("i-t", "trap", "⚠️ מחליפים סדר ב-$D$? מחליפים גם ב-$P$"))

power = Scene("power", "חזקות", [
    P("ולמה בכלל ללכסן? כי $P$ הפיכה, אפשר לכתוב: $A$ שווה $PDP^{-1}$.",
      say="ולמה בכלל ללכסן? כי פִּי הפיכה, אפשר לכתוב: אֵיי שווה פִּי דִּי פִּי בחזקת מינוס אחת.", do=show("pw-0")),
    P("וכשמכפילים את זה בעצמו, באמצע מתבטלים $P^{-1}$ ו-$P$. נשאר $D$ בחזקה.",
      say="וכשמכפילים את זה בעצמו, באמצע מתבטלים פִּי בחזקת מינוס אחת ופִּי. נשאר דִּי בחזקה.", do=show("p-1")),
    P("וחזקה של מטריצה אלכסונית קלה: מעלים כל איבר באלכסון. שש בשלישית זה מאתיים שש עשרה.",
      do=show("pw-1")),
    P("את $P^{-1}$ מחשבים פעם אחת: הדטרמיננטה של $P$ היא מינוס חמש.",
      say="את פִּי בחזקת מינוס אחת מחשבים פעם אחת: הדטרמיננטה של פִּי היא מינוס חמש."),
    P("ומקבלים: מאה שבעים ושלוש, מאה שבעים ושתיים, ארבעים ושלוש, ארבעים וארבע.", do=show("pw-2")),
    P("בדקנו את זה גם בכפל ישיר של המטריצה שלוש פעמים, ויוצא אותו דבר.", do=show("p-2"), hold=0.4),
], stage=f'<div class="dg-col">{"".join(PW)}</div>',
   panel=st.card("p-1", "rule", "🔑 $A^k=PD^kP^{-1}$")
         + st.card("p-2", "plain", "בדיקה: $A\\cdot A\\cdot A$ נותן אותה מטריצה"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: האם המטריצה ניתנת ללכסון, ואם כן, למצוא $D$ ו-$P$.",
      say="שאלה ממבחן: האם המטריצה ניתנת ללכסון, ואם כן, למצוא דִּי ופִּי."),
    P("כאן אין שורה עם אפסים, אז מפתחים לפי השורה הראשונה, שלושה איברים.", do=show("xb-row-0")),
    P("שלושת המחוברים יחד נותנים $\\lambda$ בשלישית פחות $\\lambda$. כלומר $\\lambda$, כפול $\\lambda$ פחות אחת, כפול $\\lambda$ ועוד אחת.",
      say="שלושת המחוברים יחד נותנים למדא בשלישית פחות למדא. כלומר למדא, כפול למדא פחות אחת, כפול למדא ועוד אחת.",
      do=hide("xb-row-0") + show("xb1")),
    P("הערכים העצמיים: אפס, אחת ומינוס אחת. בדיקה: הסכום אפס, וגם העקבה אפס.", do=show("x-1")),
    P("שלושה ערכים שונים במטריצה מסדר שלוש: לכל אחד ריבוי אחת, ולכן היא ניתנת ללכסון.", do=show("x-2")),
    P("לכל ערך מוצאים וקטור. לאפס: מינוס אחת, מינוס אחת, אחת. לאחת: מינוס אחת, מינוס שתיים, אחת."),
    P("ולמינוס אחת יוצאים שברים, חצאים. כופלים בשתיים ומקבלים מינוס שלוש, מינוס אחת, שתיים.", do=show("x-3")),
    P("בונים את $P$ מהוקטורים, ואת $D$ מהערכים, באותו סדר: אפס, אחת, מינוס אחת.",
      say="בונים את פִּי מהוקטורים, ואת דִּי מהערכים, באותו סדר: אפס, אחת, מינוס אחת.",
      do=hide("xb", "xb1") + show("xpw")),
    P("ובדיקה: $BP$ ו-$PD$ יוצאות אותה מטריצה. העמודה הראשונה אפס, כי הערך שלה אפס.",
      say="ובדיקה: בִּי פִּי ופִּי דִּי יוצאות אותה מטריצה. העמודה הראשונה אפס, כי הערך שלה אפס.",
      do=show("xcw", "xc-col-0", "x-4")),
    P("ושימו לב: ערך עצמי אפס מותר. אבל עמודה של אפסים ב-$P$ אסורה, כי וקטור עצמי אינו וקטור האפס.",
      say="ושימו לב: ערך עצמי אפס מותר. אבל עמודה של אפסים בפִּי אסורה, כי וקטור עצמי אינו וקטור האפס.",
      do=hide("xc-col-0") + show("x-t"), hold=0.5),
], stage=f'<div class="dg-col">{XB}{XB1}{XP}{XC}</div>',
   panel=STEM
         + st.card("x-1", "ex", "$\\lambda=0,\\ 1,\\ -1$")
         + st.card("x-2", "rule", "🔑 שלושה ערכים שונים: ניתנת ללכסון")
         + st.card("x-3", "plain", "$(-1,-1,1)^T,\\ (-1,-2,1)^T,\\ (-3,-1,2)^T$")
         + st.card("x-4", "rule", "🔑 $BP=PD$ ✓")
         + st.card("x-t", "trap", "⚠️ $\\lambda=0$ מותר; עמודת אפסים ב-$P$ אסורה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הוקטורים העצמיים הם העמודות של $P$, והערכים על האלכסון של $D$.",
      say="לסיכום: הוקטורים העצמיים הם העמודות של פִּי, והערכים על האלכסון של דִּי.", do=show("r-1")),
    P("באותו סדר בדיוק.", do=show("r-2")),
    P("בודקים בחישוב שני האגפים: $AP$ ו-$PD$.", say="בודקים בחישוב שני האגפים: אֵיי פִּי ופִּי דִּי.", do=show("r-3")),
    P("ולחזקות: $A$ בחזקת $k$ שווה $PD^kP^{-1}$. נתראה ברמה הבאה.",
      say="ולחזקות: אֵיי בחזקת קֵיי שווה פִּי, דִּי בחזקת קֵיי, פִּי בחזקת מינוס אחת. נתראה ברמה הבאה.",
      do=show("r-4"), hold=0.6),
], stage='<div class="dg-col"><div class="dg-big">$AP=PD$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $P$: וקטורים כעמודות; $D$: ערכים")
         + st.card("r-2", "trap", "⚠️ אותו סדר")
         + st.card("r-3", "rule", "🔑 $AP=PD$ בשני האגפים")
         + st.card("r-4", "rule", "🔑 $A^k=PD^kP^{-1}$"))

VIDEO = Video("D06", "diagonalization", "בניית P ו-D ובדיקה", [title, idea, power, exam, recap],
              bank={"21B-B-Q3d": None})
