# -*- coding: utf-8 -*-
"""T03 · פעולות שורה ודטרמיננטה — video script (build: tools/video/vid.py T03).

Source: courses/determinants/C03.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
det(a b c; d e f; g h i) = 3; find det(d e f; 2a 2b 2c; 2g-d 2h-e 2i-f). Swap R1,R2 (-1), R2 -> 2R2 (x2),
R3 -> 2R3 - R1 (x2: the trap, it is NOT "adding a multiple"), so the answer is -1*2*2*3 = -12 (asserted symbolically).
No bank anchor: every determinants item of the bank is a guided quiz/boss item or a twin of one (see T01).
Avoided on purpose: every C01..C08 quiz item (swap R1,R3 with det 4; det(2A) for 4x4 with det 3; R2+7R1 then 2R3
with det 5; (1 2 3;2 4 6;5 1 7); (1 2 1;2 5 3;1 4 4)) and the lesson matrix (0 2 4;1 1 1;2 3 5).
Worked examples are new: K = (1 2;3 4) under each of the three operations; E = (0 2 1; 2 2 4; 1 3 2) = 4 by
elimination (swap, factor 2, two additions); det(-2A) = -8 det A for 3x3.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg
import w_matrix_inverse as mi

S = sp.Matrix
# ---------------------------------------------------------------- the three operations on a 2x2
K = S([[1, 2], [3, 4]])
assert K.det() == -2
Ks = mi.apply(K, ("swap", 0, 1))
Kc = mi.apply(K, ("scale", 0, 3))
Ka = mi.apply(K, ("add", 1, -3, 0))
assert Ks == S([[3, 4], [1, 2]]) and Ks.det() == 2 == -K.det()
assert Kc == S([[3, 6], [3, 4]]) and Kc.det() == -6 == 3 * K.det()
assert Ka == S([[1, 2], [0, -2]]) and Ka.det() == -2 == K.det()

# ---------------------------------------------------------------- elimination of a 3x3
E0 = S([[0, 2, 1], [2, 2, 4], [1, 3, 2]])
assert E0.det() == 4
OPS = [("swap", 0, 1), ("scale", 0, sp.Rational(1, 2)), ("add", 2, -1, 0), ("add", 2, -1, 1)]
TEX = ["R_1\\leftrightarrow R_2", "R_1\\to\\frac12R_1", "R_3\\to R_3-R_1", "R_3\\to R_3-R_2"]
FACT = [-1, 2, 1, 1]                     # det(before) = FACT * det(after)
ST = [E0]
for op, f in zip(OPS, FACT):
    nxt = mi.apply(ST[-1], op)
    assert ST[-1].det() == f * nxt.det()
    ST.append(nxt)
assert ST[1] == S([[2, 2, 4], [0, 2, 1], [1, 3, 2]]) and ST[2] == S([[1, 1, 2], [0, 2, 1], [1, 3, 2]])
assert ST[3] == S([[1, 1, 2], [0, 2, 1], [0, 2, 0]]) and ST[4] == S([[1, 1, 2], [0, 2, 1], [0, 0, -1]])
assert ST[4].det() == 1 * 2 * (-1) == -2 and E0.det() == (-1) * 2 * (-2) == 4

# ---------------------------------------------------------------- scalar multiple
A3 = sp.Matrix(3, 3, sp.symbols("m0:9"))
assert sp.expand((-2 * A3).det() - (-8) * A3.det()) == 0

# ---------------------------------------------------------------- exam (original), symbolic
a, b, c, d, e, f, g, h, i = sp.symbols("a b c d e f g h i")
M = S([[a, b, c], [d, e, f], [g, h, i]])
N = S([[d, e, f], [2 * a, 2 * b, 2 * c], [2 * g - d, 2 * h - e, 2 * i - f]])
assert sp.expand(N.det() - (-4) * M.det()) == 0 and -4 * 3 == -12
N1 = mi.apply(M, ("swap", 0, 1))
N2 = mi.apply(N1, ("scale", 1, 2))
N3 = mi.apply(N2, ("scale", 2, 2))
N4 = mi.apply(N3, ("add", 2, -1, 0))
assert N4 == N
assert sp.expand(N1.det() + M.det()) == 0 and sp.expand(N2.det() - 2 * N1.det()) == 0
assert sp.expand(N3.det() - 2 * N2.det()) == 0 and sp.expand(N4.det() - N3.det()) == 0


# ---------------------------------------------------------------- stage pieces
def layers(pfx, mats, tags, size=44, gap=30, tex=False):
    out = []
    for k, (Mk, t) in enumerate(zip(mats, tags)):
        tag = f'<span class="dg-op">${t}$</span>' if t else '<span class="dg-op"></span>'
        out.append(f'<div id="{pfx}-s{k}" class="h">'
                   f'{dg.row(dg.mat(f"{pfx}-s{k}-m", Mk, size=size, gap=gap, kind="d", tex=tex), tag, size=size)}</div>')
    return dg.stack(pfx, out)


KK = dg.col(dg.row(dg.mat("k", K, size=46, kind="d"), "=-2", size=46, gap=16),
            dg.row(dg.mat("ks", Ks, size=40, kind="d"), "=2", pfx="kw1", hidden=True, size=40, gap=12),
            dg.row(dg.mat("kc", Kc, size=40, kind="d"), "=-6", pfx="kw2", hidden=True, size=40, gap=12),
            dg.row(dg.mat("ka", Ka, size=40, kind="d"), "=-2", pfx="kw3", hidden=True, size=40, gap=12))
ELM = dg.col(layers("el", ST, [""] + TEX),
             dg.row(("f1", "\\det E=-1", "h"), ("f2", "\\cdot2", "h"), ("f3", "\\cdot(1\\cdot2\\cdot(-1))", "h"),
                    ("f4", "=4", "h"), size=42, gap=8),
             dg.row(("f5", "\\det(-2A)=(-2)^3\\det A=-8\\det A", "h"), size=40))


R_A, R_D, R_G = ["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]
R_2A, R_2G, R_X = ["2a", "2b", "2c"], ["2g", "2h", "2i"], ["2g-d", "2h-e", "2i-f"]
SYM = {str(v): v for v in (a, b, c, d, e, f, g, h, i)}
TX = [[R_A, R_D, R_G], [R_D, R_A, R_G], [R_D, R_2A, R_G], [R_D, R_2A, R_2G], [R_D, R_2A, R_X]]
for Mx, tx in zip([M, N1, N2, N3, N4], TX):               # the TeX rows are the asserted matrices
    assert Mx == S([[sp.sympify(t.replace("2", "2*"), locals=SYM) for t in r] for r in tx])

EXM = dg.col(layers("x", TX,
                    ["", "R_1\\leftrightarrow R_2", "R_2\\to2R_2", "R_3\\to2R_3", "R_3\\to R_3-R_1"],
                    size=40, gap=24, tex=True),
             dg.row(("y1", "3", "h"), ("y2", "\\to-3", "h"), ("y3", "\\to-6", "h"), ("y4", "\\to-12", "h"),
                    ("y5", "\\to-12", "h"), size=42, gap=10))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>נתון $\\det\\begin{pmatrix}a&b&c\\\\d&e&f\\\\g&h&i\\end{pmatrix}=3$. '
        'חשבו את $\\det\\begin{pmatrix}d&e&f\\\\2a&2b&2c\\\\2g-d&2h-e&2i-f\\end{pmatrix}$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה מה כל אחת משלוש פעולות השורה עושה לדטרמיננטה."),
    P("בעזרת זה נחשב דטרמיננטה בדירוג למטריצה משולשת, שזו לרוב הדרך המהירה ביותר."),
    P("ובסוף נפתור שאלה בסגנון מבחן, שבה אפילו לא יודעים מה המספרים במטריצה.", hold=0.4),
], stage='<div class="kicker">T03 · דטרמיננטות</div><h1>פעולות שורה ודטרמיננטה</h1>'
         '<p>החלפה, הכפלה, והוספת כפולה.</p>', layout="title")

idea = Scene("idea", "שלוש הפעולות", [
    P("נתחיל ממטריצה קטנה: אחת ושתיים, שלוש וארבע. הדטרמיננטה שלה היא ארבע פחות שש, כלומר מינוס שתיים."),
    P("פעולה ראשונה: מחליפים בין שתי השורות. עכשיו שלוש כפול שתיים פחות ארבע, כלומר שתיים.", do=show("kw1")),
    P("הדטרמיננטה החליפה סימן. וזה הכלל: כל החלפה של שתי שורות הופכת את הסימן.", do=show("i-1")),
    P("פעולה שנייה: כופלים את השורה הראשונה בשלוש. יוצא שתים עשרה פחות שמונה עשרה, מינוס שש.",
      do=show("kw2")),
    P("כלומר הדטרמיננטה הוכפלה בשלוש. הכפלת שורה במספר מכפילה את הדטרמיננטה באותו מספר.", do=show("i-2")),
    P("פעולה שלישית: מחסירים מהשורה השנייה שלוש פעמים את הראשונה. נשארים אחת ושתיים, אפס ומינוס שתיים.",
      do=show("kw3")),
    P("והדטרמיננטה היא שוב מינוס שתיים. הוספת כפולה של שורה לשורה אחרת לא משנה כלום.", do=show("i-3")),
    P("וזו הפעולה הכי שימושית, כי היא יוצרת אפסים בחינם.", hold=0.4),
], stage=KK,
   panel=st.card("i-1", "rule", "🔑 החלפת שורות: הסימן מתהפך")
         + st.card("i-2", "rule", "🔑 $R_i\\to cR_i$: מוכפלת ב-$c$")
         + st.card("i-3", "rule", "🔑 $R_i\\to R_i+cR_j$: לא משתנה"))

ex1 = Scene("ex1", "דירוג למשולשת", [
    P("עכשיו נחשב דטרמיננטה שלוש על שלוש בדירוג. נדרג למשולשת, ונרשום בצד כל שינוי.", do=show("el-s0")),
    P("בפינה יש אפס, אז מחליפים את השורה הראשונה והשנייה. על זה רושמים מינוס אחת.",
      do=hide("el-s0") + show("el-s1", "f1")),
    P("בשורה הראשונה כל האיברים זוגיים, אז מוציאים ממנה גורם שתיים. גם אותו רושמים בצד.",
      do=hide("el-s1") + show("el-s2", "f2", "e-1")),
    P("מחסירים את השורה הראשונה מהשלישית. זו הוספת כפולה, והדטרמיננטה לא משתנה.",
      do=hide("el-s2") + show("el-s3")),
    P("ועכשיו מחסירים את השורה השנייה מהשלישית. קיבלנו מטריצה משולשת.", do=hide("el-s3") + show("el-s4")),
    P("האלכסון שלה הוא אחת, שתיים ומינוס אחת. המכפלה היא מינוס שתיים.",
      do=show("el-s4-m-c-0-0", "el-s4-m-c-1-1", "el-s4-m-c-2-2", "f3")),
    P("מחברים הכול: מינוס אחת, כפול שתיים, כפול מינוס שתיים. הדטרמיננטה המקורית היא ארבע.",
      do=hide("el-s4-m-c-0-0", "el-s4-m-c-1-1", "el-s4-m-c-2-2") + show("f4", "e-2")),
    P("ומכאן גם כלל על כפל בסקלר: אם כופלים מטריצה במספר, כל אחת מהשורות מוכפלת בו.", do=show("e-3")),
    P("לכן במטריצה שלוש על שלוש, מינוס שתיים כפול אֵיי מכפילה את הדטרמיננטה במינוס שתיים בשלישית, כלומר במינוס שמונה.",
      do=show("f5"), hold=0.4),
], stage=ELM,
   panel=st.card("e-1", "rule", "🔑 מוציאים גורם: $\\det=2\\cdot(\\dots)$")
         + st.card("e-2", "ex", "$\\det E=-1\\cdot2\\cdot(-2)=4$")
         + st.card("e-3", "rule", "🔑 $\\det(cA)=c^n\\det A$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הדטרמיננטה של המטריצה עם האותיות היא שלוש. מה הדטרמיננטה של המטריצה השנייה?",
      do=show("x-s0", "y1")),
    P("לא מחשבים כלום. מזהים את פעולות השורה שהפכו את הראשונה לשנייה, ועוקבים אחרי הדטרמיננטה."),
    P("השורה של דִּי, אִי, אֶף עלתה למעלה: זו החלפת שורות. הדטרמיננטה הופכת למינוס שלוש.",
      do=hide("x-s0") + show("x-s1", "y2")),
    P("השורה השנייה היא פעמיים השורה של אֵיי, בִּי, סִי. זו הכפלה בשתיים: מינוס שש.",
      do=hide("x-s1") + show("x-s2", "y3")),
    P("והשורה השלישית: פעמיים השורה של גִ'י, פחות השורה הראשונה. כאן המלכודת.", do=show("k-t")),
    P("זו לא רק הוספת כפולה. השורה עצמה הוכפלה בשתיים, ולכן הדטרמיננטה מוכפלת בשתיים: מינוס שתים עשרה.",
      do=hide("x-s2") + show("x-s3", "y4")),
    P("ורק אחר כך מחסירים את השורה הראשונה, וזה כבר לא משנה דבר.", do=hide("x-s3") + show("x-s4", "y5")),
    P("התשובה: מינוס שתים עשרה. מי שחושב שהשורה השלישית לא משנה את הדטרמיננטה, יקבל מינוס שש.",
      do=show("k-ok"), hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("k-t", "trap", "⚠️ $R_3\\to2R_3-R_1$ מכפיל ב-$2$")
         + st.card("k-ok", "ex", "$3\\cdot(-1)\\cdot2\\cdot2=-12$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: החלפת שתי שורות הופכת את סימן הדטרמיננטה.", do=show("r-1")),
    P("הכפלת שורה במספר מכפילה את הדטרמיננטה באותו מספר, והוספת כפולה של שורה לא משנה אותה.",
      do=show("r-2")),
    P("מדרגים למשולשת, וזוכרים כל החלפה וכל גורם שהוצאנו.", do=show("r-3")),
    P("ומספר כפול מטריצה מסדר אֶן מכפיל את הדטרמיננטה במספר בחזקת אֶן. נתראה ברמה הבאה.",
      do=show("r-4"), hold=0.6),
], stage=dg.col(dg.row(dg.mat("rk", Ka, size=50, kind="d"), "=", dg.mat("rk2", K, size=50, kind="d"), size=50, gap=20)),
   panel=st.card("r-1", "rule", "🔑 החלפה: $-1$")
         + st.card("r-2", "rule", "🔑 הכפלה ב-$c$: פי $c$. הוספת כפולה: $1$")
         + st.card("r-3", "rule", "🔑 דירוג למשולשת + מעקב")
         + st.card("r-4", "trap", "⚠️ $\\det(cA)=c^n\\det A$"))

VIDEO = Video("T03", "determinants", "פעולות שורה ודטרמיננטה", [title, idea, ex1, exam, recap], bank={})
