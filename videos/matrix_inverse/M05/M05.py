# -*- coding: utf-8 -*-
"""M05 · מטריצות אלמנטריות — video script (build: tools/video/vid.py M05).

Source: courses/matrix_inverse/C05.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
write B=(2 4 -2 6;1 3 0 1;0 1 1 -2) as B=EFGR (E, F, G elementary, R echelon). Ops: R1 -> (1/2)R1, R2 -> R2-R1,
R3 -> R3-R2; so B = E1^{-1} E2^{-1} E3^{-1} R with diag(2,1,1), (R2+R1), (R3+R2). Trap: the op matrices themselves
give E3E2E1B = R, not B = EFGR (the bank's own pitfall in this question type).
No bank anchor: the bank's "B=EFGR" parts are 21B-B-Q1a (a C05 quiz item) and 19A-A-Q3a, the same matrix under
another sitting's id (a content twin), so both are avoided.
Avoided on purpose: every C05 quiz item (the E of R3 -> R3-2R1 in 3x3, the inverse of (1 0;3 1), the E swapping
R1,R2 and what EA does, diag(1,5,1)^{-1}) and the lesson's R3 -> R3+2R1. Worked examples are new: R2 -> R2+4R1 on
A=(1 2;0 1;3 -1); the swap R1<->R3 and the scale R2 -> 3R2 with their inverses; (2 4;3 1) -> (1 2;0 -5) by
R1 -> (1/2)R1, R2 -> R2-3R1.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg
import w_matrix_inverse as mi

S = sp.Matrix
R_ = sp.Rational
I3 = sp.eye(3)
# ---------------------------------------------------------------- one op = one matrix
op_add = ("add", 1, 4, 0)
E = mi.elem(3, op_add)
assert E == S([[1, 0, 0], [4, 1, 0], [0, 0, 1]])
A = S([[1, 2], [0, 1], [3, -1]])
assert E * A == mi.apply(A, op_add) == S([[1, 2], [4, 9], [3, -1]])
Ei = mi.elem(3, mi.inv_op(op_add))
assert Ei == S([[1, 0, 0], [-4, 1, 0], [0, 0, 1]]) and E * Ei == I3 and Ei * E == I3
Esw = mi.elem(3, ("swap", 0, 2))
assert Esw == S([[0, 0, 1], [0, 1, 0], [1, 0, 0]]) and Esw * Esw == I3
Esc = mi.elem(3, ("scale", 1, 3))
assert Esc == sp.diag(1, 3, 1) and Esc.inv() == sp.diag(1, R_(1, 3), 1)
M = S(3, 3, sp.symbols("m0:9"))
assert M * Esw == M[:, [2, 1, 0]]                       # on the right: columns are swapped

# ---------------------------------------------------------------- 2x2 elimination as a product
A2 = S([[2, 4], [3, 1]])
ops2 = [("scale", 0, R_(1, 2)), ("add", 1, -3, 0)]
E1, E2 = [mi.elem(2, o) for o in ops2]
R2 = E2 * E1 * A2
assert R2 == S([[1, 2], [0, -5]])
assert mi.apply(mi.apply(A2, ops2[0]), ops2[1]) == R2
F1, F2 = [mi.elem(2, mi.inv_op(o)) for o in ops2]
assert F1 == sp.diag(2, 1) and F2 == S([[1, 0], [3, 1]]) and F1 * F2 * R2 == A2

# ---------------------------------------------------------------- exam (original): B = EFGR
B = S([[2, 4, -2, 6], [1, 3, 0, 1], [0, 1, 1, -2]])
opsB = [("scale", 0, R_(1, 2)), ("add", 1, -1, 0), ("add", 2, -1, 1)]
EB = dg.elim(B, opsB)
RB = EB.M[:, :-1]
assert RB == S([[1, 2, -1, 3], [0, 1, 1, -2], [0, 0, 0, 0]])
G1, G2, G3 = [mi.elem(3, o) for o in opsB]
assert G3 * G2 * G1 * B == RB
Ef, Ff, Gf = [mi.elem(3, mi.inv_op(o)) for o in opsB]
assert Ef == sp.diag(2, 1, 1) and Ff == S([[1, 0, 0], [1, 1, 0], [0, 0, 1]]) and Gf == S([[1, 0, 0], [0, 1, 0], [0, 1, 1]])
assert Ef * Ff * Gf * RB == B
assert G1 * G2 * G3 * RB != B                            # the trap: the op matrices themselves
assert sum(1 for i in range(3) if any(RB[i, j] != 0 for j in range(4))) == 2     # R is echelon with a zero row

# ---------------------------------------------------------------- stage pieces
ID = dg.row(dg.mat("ii", I3, size=42), mi.arrow("R_2\\to R_2+4R_1", "ia", hidden=True),
            dg.mat("ie", E, size=42, hidden=True), size=42, gap=20)
EA = dg.row(dg.mat("ea-e", E, size=40), dg.mat("ea-a", A, size=40), "=", dg.mat("ea-r", E * A, size=40),
            size=40, gap=14, pfx="ea", hidden=True)
TY = dg.col(dg.row("R_1\\leftrightarrow R_3:", dg.mat("ty1", Esw, size=36), size=36, gap=16, pfx="t1", hidden=True),
            dg.row("R_2\\to3R_2:", dg.mat("ty2", Esc, size=36), size=36, gap=16, pfx="t2", hidden=True),
            dg.row("R_2\\to R_2+4R_1:", dg.mat("ty3", E, size=36), dg.mat("ty3i", Ei, size=36), "=I", size=36, gap=16,
                   pfx="t3", hidden=True))
ST2 = dg.col(dg.row(dg.mat("s2a", A2, size=42), mi.arrow("R_1\\to\\frac12R_1", "s2x1", hidden=True),
                    dg.mat("s2b", E1 * A2, size=42, hidden=True),
                    mi.arrow("R_2\\to R_2-3R_1", "s2x2", hidden=True), dg.mat("s2r", R2, size=42, hidden=True),
                    size=42, gap=12),
             dg.row("E_2E_1A=R", size=42, pfx="s2e", hidden=True),
             dg.row("A=E_1^{-1}E_2^{-1}R=", dg.mat("s2f1", F1, size=38), dg.mat("s2f2", F2, size=38),
                    dg.mat("s2fr", R2, size=38), size=38, gap=10, pfx="s2i", hidden=True))
EXS = dg.col(dg.steps("xb", EB, size=36, gap=26),
             dg.row("B=", dg.mat("xe", Ef, size=27, gap=12), dg.mat("xf", Ff, size=27, gap=12),
                    dg.mat("xg", Gf, size=27, gap=12), dg.mat("xr", RB, size=27, gap=12), size=30, gap=6,
                    pfx="xprod", hidden=True))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הציגו את '
        '$B=\\begin{pmatrix}2&4&-2&6\\\\1&3&0&1\\\\0&1&1&-2\\end{pmatrix}$ בצורה $B=EFGR$, כאשר $E,F,G$ '
        'מטריצות אלמנטריות ו-$R$ מטריצה מדורגת.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה שכל פעולת שורה היא בעצם כפל במטריצה."),
    P("נבנה את המטריצה האלמנטרית של כל פעולה, נהפוך אותה, ונכתוב דירוג שלם כמכפלה."),
    P("ובסוף נציג מטריצה בצורה של מכפלת אלמנטריות ומטריצה מדורגת, כמו במבחן.", hold=0.4),
], stage='<div class="kicker">M05 · מטריצות ומטריצה הפיכה</div><h1>מטריצות אלמנטריות</h1>'
         '<p>פעולת שורה = כפל משמאל במטריצה אלמנטרית.</p>', layout="title")

idea = Scene("idea", "מהי אלמנטרית", [
    P("**מטריצה אלמנטרית** היא מה שמקבלים כשמבצעים פעולת שורה אחת על מטריצת היחידה.", do=show("i-1")),
    P("למשל הפעולה: לשורה השנייה מוסיפים ארבע פעמים את השורה הראשונה.", do=show("ia")),
    P("על היחידה: לשורה אפס אחת אפס מוסיפים ארבע פעמים אחת אפס אפס. מתקבל ארבע אחת אפס.",
      do=show("ie", "ie-row-1")),
    P("ועכשיו הקסם: כפל משמאל במטריצה הזו מבצע את אותה פעולה על כל מטריצה.", do=hide("ie-row-1") + show("ea")),
    P("השורה השנייה של המכפלה היא אפס אחת, ועוד ארבע פעמים אחת שתיים. כלומר ארבע ותשע.",
      do=show("ea-r-row-1", "i-2")),
    P("והשורות האחרות לא זזו. בדיוק כמו פעולת השורה.", do=hide("ea-r-row-1")),
    P("שימו לב: כפל **משמאל** פועל על השורות. כפל מימין באותה מטריצה פועל על העמודות.",
      do=show("i-t"), hold=0.4),
], stage=dg.col(ID, EA),
   panel=st.card("i-1", "rule", "🔑 $E$ = פעולת שורה אחת על $I$")
         + st.card("i-2", "ex", "$EA$ = הפעולה על $A$")
         + st.card("i-t", "trap", "⚠️ $EA$: שורות. $\\ AE$: עמודות"))

types = Scene("types", "שלושה סוגים וההפכיות", [
    P("לכל אחד משלושת סוגי הפעולות יש אלמנטרית, וכל אלמנטרית הפיכה: ההפכית מבטלת את הפעולה."),
    P("החלפת השורה הראשונה והשלישית: מחליפים אותן ביחידה. וכדי לבטל, מחליפים שוב. לכן היא ההפכית של עצמה.",
      do=show("t1", "y-1")),
    P("הכפלת השורה השנייה בשלוש: שלוש על האלכסון. כדי לבטל, כופלים בשליש.", do=show("t2", "y-2")),
    P("ולהוספת ארבע פעמים השורה הראשונה, ההפכית מחסירה ארבע פעמים את השורה הראשונה.", do=show("t3", "y-3")),
    P("ואכן, המכפלה שלהן היא היחידה: ארבע פחות ארבע זה אפס.", do=show("ty3i-c-1-0", "ty3-c-1-0"), hold=0.4),
], stage=TY,
   panel=st.card("y-1", "plain", "$R_i\\leftrightarrow R_j$: ההפכית היא אותה החלפה")
         + st.card("y-2", "plain", "$R_i\\to cR_i$: ההפכית $R_i\\to\\frac1cR_i$")
         + st.card("y-3", "rule", "🔑 $R_i\\to R_i+cR_j$: ההפכית $R_i\\to R_i-cR_j$"))

chain = Scene("chain", "דירוג כמכפלה", [
    P("עכשיו נדרג מטריצה בשתי פעולות: קודם כופלים את השורה הראשונה בחצי.", do=show("s2x1", "s2b")),
    P("ואז מהשורה השנייה מחסירים שלוש פעמים את הראשונה. יוצאת מטריצה מדורגת, נקרא לה אָר.", do=show("s2x2", "s2r")),
    P("הפעולה הראשונה היא אִי אחת, והשנייה אִי שתיים. כל אחת כופלת משמאל את מה שהיה.", do=show("c-1")),
    P("לכן אִי שתיים כפול אִי אחת כפול אֵיי שווה אָר. הפעולה הראשונה הכי קרובה לאֵיי.", do=show("s2e")),
    P("וכדי לכתוב את אֵיי עצמה? כופלים משמאל בהפכיות, אחת אחרי השנייה.", do=show("c-2")),
    P("יוצא: אֵיי שווה אִי אחת הפוכה, כפול אִי שתיים הפוכה, כפול אָר. ההפכיות, ובסדר הפוך.",
      do=show("s2i", "c-t")),
    P("כאן: הפכית של כפל בחצי היא כפל בשתיים, והפכית של חיסור שלוש פעמים היא הוספה של שלוש פעמים.",
      do=show("s2f1-c-0-0", "s2f2-c-1-0"), hold=0.4),
], stage=ST2,
   panel=st.card("c-1", "plain", "$E_1:\\ R_1\\to\\frac12R_1,\\quad E_2:\\ R_2\\to R_2-3R_1$")
         + st.card("c-2", "rule", "🔑 $E_k\\cdots E_1A=R\\ \\Rightarrow\\ A=E_1^{-1}\\cdots E_k^{-1}R$")
         + st.card("c-t", "trap", "⚠️ את $A$ כותבים עם ה<b>הפכיות</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: להציג את בִּי בצורה אִי אֶף גִ'י אָר. שלוש אלמנטריות ומטריצה מדורגת.", do=show("xb-s0")),
    P("מדרגים. בשורה הראשונה הכול זוגי, אז כופלים אותה בחצי: אחת, שתיים, מינוס אחת, שלוש.",
      do=hide("xb-s0") + show("xb-s1")),
    P("מהשורה השנייה מחסירים את הראשונה: אפס, אחת, אחת, מינוס שתיים.", do=hide("xb-s1") + show("xb-s2")),
    P("עכשיו השורה השלישית שווה בדיוק לשנייה. מחסירים, ומקבלים שורת אפסים. זו הצורה המדורגת.",
      do=hide("xb-s2") + show("xb-s3", "x-1")),
    P("שלוש פעולות, ולכן שלוש אלמנטריות. אבל כדי לכתוב את בִּי עצמה, צריך את ההפכיות שלהן.", do=show("x-2")),
    P("אִי היא ההפכית של הפעולה הראשונה: כפל השורה הראשונה בשתיים.",
      do=show("xprod", "xe-c-0-0")),
    P("אֶף מבטלת את החיסור: מוסיפה לשורה השנייה את הראשונה. לכן אחת מתחת לאלכסון.",
      do=hide("xe-c-0-0") + show("xf-c-1-0")),
    P("וגִ'י מוסיפה לשורה השלישית את השנייה. והסדר: ההפכית של הפעולה הראשונה הכי משמאל.",
      do=hide("xf-c-1-0") + show("xg-c-2-1")),
    P("המלכודת: לכתוב את מטריצות הפעולות עצמן, עם חצי ומינוס אחת. אז מקבלים את אָר מבִּי, ולא את בִּי.",
      do=hide("xg-c-2-1") + show("x-t")),
    P("בדיקה: כופלים מימין לשמאל, ומבטלים את הפעולות מהאחרונה לראשונה. חוזרים בדיוק לבִּי.",
      hold=0.5),
], stage=EXS,
   panel=STEM
         + st.card("x-1", "plain", "$R_1\\to\\frac12R_1,\\ \\ R_2\\to R_2-R_1,\\ \\ R_3\\to R_3-R_2$")
         + st.card("x-2", "rule", "🔑 $B=E_1^{-1}E_2^{-1}E_3^{-1}R$")
         + st.card("x-t", "trap", "⚠️ עם מטריצות הפעולות עצמן: $E_3E_2E_1B=R$"))


recap = Scene("recap", "סיכום", [
    P("לסיכום: אלמנטרית היא פעולת שורה אחת על היחידה, וכפל משמאל בה מבצע את הפעולה.", do=show("r-1")),
    P("ההפכית מבטלת: אותה החלפה, כפל באחת חלקי סִי, או חיסור במקום הוספה.", do=show("r-2")),
    P("דירוג הוא מכפלה: הפעולה האחרונה הכי משמאל.", do=show("r-3")),
    P("ואת המטריצה המקורית כותבים עם ההפכיות. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.row(dg.mat("rr", E, size=46), "\\cdot", dg.mat("rri", Ei, size=46), "=I", size=46, gap=16),
   panel=st.card("r-1", "rule", "🔑 $EA$ = פעולת השורה על $A$")
         + st.card("r-2", "rule", "🔑 כל אלמנטרית הפיכה")
         + st.card("r-3", "rule", "🔑 $E_k\\cdots E_1A=R$")
         + st.card("r-4", "trap", "⚠️ $A=E_1^{-1}\\cdots E_k^{-1}R$"))

VIDEO = Video("M05", "matrix_inverse", "מטריצות אלמנטריות", [title, idea, types, chain, exam, recap], bank={})
