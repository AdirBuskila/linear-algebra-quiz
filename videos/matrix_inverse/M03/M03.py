# -*- coding: utf-8 -*-
"""M03 · מטריצה הפיכה ומשוואות מטריציוניות — video script (build: tools/video/vid.py M03).

Source: courses/matrix_inverse/C03.js (lesson + goal). Exam anchor: 22A-A-Q1c (C, D antisymmetric of order n: prove
or disprove "CD is invertible"), an open part (bank key None) that no guided quiz uses. Disproved without
determinants (not taught yet): C = D = K = (0 1 0;-1 0 0;0 0 0), CD = diag(-1,-1,0) has a zero row, so (CD)M has a
zero row for every M and is never I. Trap shown: the 2x2 try (0 1;-1 0)^2 = -I IS invertible, and one example where
it works proves nothing. The bank's own counterexample (another 3x3 pair, det(CD)=0) was checked: CD is right.
Avoided on purpose: every C03 quiz item (the inverse of (2 1;5 3), (AB)^{-1} as a choice, AXB=C, 23B-B-Q1b AXB=A+B,
23A-B-Q1c DE=0) and the lesson equation CXD=C+D. The rule (AB)^{-1}=B^{-1}A^{-1} is taught as the lesson states it,
by checking the product. Worked examples are new: (3 1;4 2)^{-1} = (1 -1/2;-2 3/2), (2 6;1 3) not invertible;
AX+X=B -> X=(A+I)^{-1}B with A=(2 1;1 0), B=2I -> X=(1 -1;-1 3).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as dg

S = sp.Matrix
R = sp.Rational
I2, I3 = sp.eye(2), sp.eye(3)
# ---------------------------------------------------------------- 2x2 inverse
A1 = S([[3, 1], [4, 2]])
adj = S([[2, -1], [-4, 3]])
assert A1.det() == 3 * 2 - 1 * 4 == 2
A1i = adj / 2
assert A1i == S([[1, R(-1, 2)], [-2, R(3, 2)]]) and A1 * A1i == I2 and A1i * A1 == I2 and A1i == A1.inv()
a, b, c, d = sp.symbols("a b c d")
G = S([[a, b], [c, d]])
assert (G * S([[d, -b], [-c, a]])).applyfunc(sp.expand) == (a * d - b * c) * I2
Sing = S([[2, 6], [1, 3]])
assert 2 * 3 - 6 * 1 == 0 and Sing.rank() == 1

# ---------------------------------------------------------------- properties
X0 = S(2, 2, sp.symbols("p0:4"))
Y0 = S(2, 2, sp.symbols("q0:4"))
# (AB)(B^{-1}A^{-1}) = I on generic invertible 2x2 matrices
assert ((X0 * Y0) * (Y0.inv() * X0.inv())).applyfunc(sp.simplify) == I2

# ---------------------------------------------------------------- matrix equation AX + X = B
A2 = S([[2, 1], [1, 0]])
B2 = 2 * I2
M2 = A2 + I2
assert M2 == S([[3, 1], [1, 1]]) and M2.det() == 2
M2i = M2.inv()
assert M2i == S([[R(1, 2), R(-1, 2)], [R(-1, 2), R(3, 2)]])
X2 = M2i * B2
assert X2 == S([[1, -1], [-1, 3]]) and A2 * X2 + X2 == B2
assert B2 * M2i == X2            # here B = 2I commutes; the side still matters in general:
Bx = S([[1, 0], [0, 0]])
assert M2i * Bx != Bx * M2i

# ---------------------------------------------------------------- exam 22A-A-Q1c
Q = BANK["22A-A-Q1c"]
assert Q.get("correctId") is None and "אנטי סימטריות" in Q["question"] and "הפיכה" in Q["question"]
K2 = S([[0, 1], [-1, 0]])
assert K2.T == -K2 and K2 * K2 == -I2                         # the 2x2 try: invertible, proves nothing
K = S([[0, 1, 0], [-1, 0, 0], [0, 0, 0]])
assert K.T == -K
CD = K * K
assert CD == S([[-1, 0, 0], [0, -1, 0], [0, 0, 0]])
Mg = S(3, 3, sp.symbols("m0:9"))
assert (CD * Mg)[2, :] == sp.zeros(1, 3) and I3[2, :] == S([[0, 0, 1]])   # row 3 of (CD)M is 0, row 3 of I is not
Cb, Db = S([[0, 1, 2], [-1, 0, 3], [-2, -3, 0]]), S([[0, 1, 1], [-1, 0, 1], [-1, -1, 0]])   # the bank's own pair
assert Cb.T == -Cb and Db.T == -Db and Cb * Db == S([[-3, -2, 1], [-3, -4, -1], [3, -2, -5]]) and (Cb * Db).det() == 0

# ---------------------------------------------------------------- stage pieces
INV = dg.col(dg.row("A=", dg.mat("a1", A1, size=44), size=44, gap=12),
             dg.row("A^{-1}=\\frac12", dg.mat("a1j", adj, size=44), "=", dg.mat("a1i", A1i, size=44),
                    size=44, gap=12, pfx="inv", hidden=True),
             dg.row(dg.mat("ck1", A1, size=40), dg.mat("ck2", A1i, size=40), "=", dg.mat("ck3", I2, size=40),
                    size=40, gap=12, pfx="chk", hidden=True))
EQ = dg.col(dg.row("A=", dg.mat("e-a", A2, size=42), "\\quad B=", dg.mat("e-b", B2, size=42), size=42, gap=12),
            dg.row("A+I=", dg.mat("e-m", M2, size=42), "\\quad (A+I)^{-1}=\\frac12", dg.mat("e-mi", 2 * M2i, size=42),
                   size=42, gap=12, pfx="eqm", hidden=True),
            dg.row("X=", dg.mat("e-x", X2, size=42), size=42, gap=12, pfx="eqx", hidden=True))
EXM = dg.col(dg.row("C=D=", dg.mat("k2", K2, size=42), "\\Rightarrow\\ CD=", dg.mat("k2s", -I2, size=42),
                    size=42, gap=12, pfx="try2", hidden=True),
             dg.row("C=D=", dg.mat("k3", K, size=42), size=42, gap=12, pfx="try3", hidden=True),
             dg.row("CD=", dg.mat("cd", CD, size=42), size=42, gap=12, pfx="try3b", hidden=True))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>תהיינה $C$ ו-$D$ מטריצות אנטי-סימטריות מסדר $n$. '
        'הוכיחו או תנו דוגמה נגדית: המטריצה $CD$ הפיכה.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר מטריצה הפיכה, ונהפוך מטריצה מסדר שתיים על שתיים בנוסחה."),
    P("נלמד לחלץ מטריצה לא ידועה ממשוואה, כשכופלים בהפכית מהצד הנכון."),
    P("ובסוף נפריך טענה ממבחן על מטריצות אנטי-סימטריות.", hold=0.4),
], stage='<div class="kicker">M03 · מטריצות ומטריצה הפיכה</div><h1>מטריצה הפיכה ומשוואות מטריציוניות</h1>'
         '<p>תכונות ההפכית, הפכית של $2\\times2$, וחילוץ $X$ ממשוואה.</p>', layout="title")

idea = Scene("idea", "הפכית של 2 על 2", [
    P("מטריצה ריבועית אֵיי היא **הפיכה** אם יש מטריצה שכפול אֵיי, משני הצדדים, נותנת את מטריצת היחידה.",
      do=show("i-1")),
    P("במטריצות ריבועיות מספיק לבדוק צד אחד, וההפכית, אם קיימת, יחידה.", do=show("i-2")),
    P("למטריצה מסדר שתיים על שתיים יש נוסחה. קודם מחשבים את המספר אֵיי דִּי פחות בִּי סִי.",
      do=show("i-3")),
    P("כאן: שלוש כפול שתיים, פחות אחת כפול ארבע. כלומר שש פחות ארבע, שתיים.",
      do=show("a1-c-0-0", "a1-c-1-1", "a1-c-0-1", "a1-c-1-0")),
    P("עכשיו מחליפים את שני איברי האלכסון, ומשנים סימן לשני האחרים. ומחלקים בשתיים.",
      do=hide("a1-c-0-0", "a1-c-1-1", "a1-c-0-1", "a1-c-1-0") + show("inv")),
    P("למה זה עובד? המכפלה של המטריצה במטריצה המוחלפת נותנת בדיוק אֵיי דִּי פחות בִּי סִי, כפול היחידה.",
      do=show("i-4")),
    P("בדיקה: אֵיי כפול ההפכית שמצאנו נותנת את מטריצת היחידה.", do=show("chk")),
    P("ואם אֵיי דִּי פחות בִּי סִי שווה אפס, למשל במטריצה שתיים שש, אחת שלוש, אין הפכית בכלל.",
      do=show("i-5"), hold=0.4),
], stage=INV,
   panel=st.card("i-1", "rule", "🔑 $AA^{-1}=A^{-1}A=I$")
         + st.card("i-2", "plain", "ריבועית: מספיק $AB=I$")
         + st.card("i-3", "rule", "🔑 $\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}^{-1}=\\frac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}$")
         + st.card("i-4", "plain", "$\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}=(ad-bc)I$")
         + st.card("i-5", "trap", "⚠️ $ad-bc=0$: אין הפכית"))

props = Scene("props", "תכונות ההפכית", [
    P("שלוש תכונות שימושיות. הראשונה: ההפכית של מכפלה.", do=show("p-1")),
    P("כופלים את אֵיי בִּי בבִּי הפוכה כפול אֵיי הפוכה. בִּי ובִּי הפוכה נפגשות באמצע, ונותנות את היחידה.",
      do=show("p-2")),
    P("ואז נשארות אֵיי ואֵיי הפוכה, שנותנות שוב את היחידה. לכן הסדר בהפכית של מכפלה **מתהפך**.",
      do=show("p-3")),
    P("השנייה: ההפכית של המשוחלפת היא המשוחלפת של ההפכית.", do=show("p-4")),
    P("והשלישית: ההפכית של סקלר סִי כפול אֵיי, היא אחת חלקי סִי, כפול אֵיי הפוכה. כמובן כשסִי שונה מאפס.",
      do=show("p-5"), hold=0.4),
], stage=('<div class="dg-col" style="font-size:46px">'
          '<div id="p-1" class="dg-big h">$(AB)^{-1}=\\ ?$</div>'
          '<div id="p-2" class="dg-big h">$(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}$</div>'
          '<div id="p-3" class="dg-big h">$=AIA^{-1}=AA^{-1}=I$</div></div>'),
   panel=st.card("p-4", "rule", "🔑 $(A^T)^{-1}=(A^{-1})^T$")
         + st.card("p-5", "rule", "🔑 $(cA)^{-1}=\\frac1c A^{-1}$, $\\ c\\neq0$"))

ex2 = Scene("ex2", "משוואה מטריציונית", [
    P("אין חילוק במטריצות. כדי לחלץ את אִקְס כופלים בהפכית, ותמיד מאותו צד בשני האגפים.", do=show("q-1")),
    P("נפתור את המשוואה: $AX+X=B$.", say="נפתור את המשוואה: אֵיי אִקְס ועוד אִקְס שווה בִּי."),
    P("קודם מוציאים את אִקְס כגורם משותף. אִקְס עומד מימין בשני האיברים, ולכן הוא יוצא מימין.", do=show("q-2")),
    P("ושימו לב: אִקְס לבדו הוא היחידה כפול אִקְס. לכן בסוגריים אֵיי ועוד אַיי, ולא אֵיי ועוד אחת.", do=show("q-t")),
    P("עכשיו כופלים משמאל בהפכית של אֵיי ועוד אַיי, בשני האגפים. ואִקְס יוצא ההפכית כפול בִּי, בסדר הזה.",
      do=show("q-3")),
    P("במספרים: אֵיי ועוד אַיי היא שלוש אחת, אחת אחת. אֵיי דִּי פחות בִּי סִי שלה הוא שתיים, ולכן היא הפיכה.",
      do=show("eqm")),
    P("ואִקְס יוצא אחת, מינוס אחת, מינוס אחת, שלוש. הצבה במשוואה המקורית מאשרת.", do=show("eqx")),
    P("וכלל הצד: אם אִקְס מוכפל מימין, כמו אִקְס אֵיי שווה בִּי, כופלים מימין. אז אִקְס שווה בִּי כפול אֵיי הפוכה.",
      do=show("q-4"), hold=0.4),
], stage=EQ,
   panel=st.card("q-1", "rule", "🔑 כופלים את שני האגפים מאותו צד")
         + st.card("q-2", "plain", "$AX+X=(A+I)X=B$")
         + st.card("q-t", "trap", "⚠️ $(A+I)$ ולא $(A+1)$")
         + st.card("q-3", "ex", "$X=(A+I)^{-1}B$")
         + st.card("q-4", "plain", "$XA=B\\ \\Rightarrow\\ X=BA^{-1}$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: סִי ודִּי אנטי-סימטריות מסדר אֶן. האם המכפלה שלהן תמיד הפיכה?"),
    P("ננסה קודם שתיים על שתיים: סִי ודִּי שתיהן אפס אחת, מינוס אחת אפס. זו מטריצה אנטי-סימטרית.",
      do=show("try2")),
    P("המכפלה יוצאת מינוס מטריצת היחידה, והיא הפיכה. אז הטענה נכונה?", do=show("x-t")),
    P("לא בהכרח. דוגמה אחת שעובדת לא מוכיחה כלום. טענה כללית מפריכים בדוגמה נגדית אחת.", hold=0.2),
    P("אגב, יש דוגמה נגדית מיידית: מטריצת האפס היא אנטי-סימטרית, ומכפלה שלה אינה הפיכה.", do=show("x-0")),
    P("אבל נראה גם דוגמה פחות טריוויאלית, מסדר שלוש: אותו בלוק, ועוד שורה ועמודה של אפסים.",
      do=hide("try2") + show("try3")),
    P("היא עדיין אנטי-סימטרית: מעל האלכסון אחת, מתחתיו מינוס אחת, ואפסים על האלכסון.",
      do=show("k3-c-0-1", "k3-c-1-0")),
    P("המכפלה סִי דִּי יוצאת מינוס אחת, מינוס אחת ואפס על האלכסון. והשורה השלישית כולה אפסים.",
      do=hide("k3-c-0-1", "k3-c-1-0") + show("try3b", "cd-row-2")),
    P("למה זה אומר שהיא לא הפיכה? נניח שיש לה הפכית אֶם. אז סִי דִּי כפול אֶם שווה מטריצת היחידה.",
      do=show("x-1")),
    P("אבל השורה השלישית של המכפלה היא השורה השלישית של סִי דִּי, כפול אֶם. כלומר שורת אפסים.", do=show("x-2")),
    P("ואילו השורה השלישית של היחידה היא אפס, אפס, אחת. סתירה. לכן סִי דִּי אינה הפיכה, והטענה לא נכונה.",
      do=show("x-ok"), hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("x-t", "trap", "⚠️ דוגמה שעובדת אינה הוכחה")
         + st.card("x-0", "plain", "גם $C=D=0$ אנטי-סימטריות")
         + st.card("x-1", "plain", "נניח $(CD)M=I$")
         + st.card("x-2", "plain", "שורה 3 של $(CD)M$ היא $0$")
         + st.card("x-ok", "rule", "🔑 שורת אפסים: לא הפיכה. הטענה לא נכונה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: אֵיי הפיכה אם יש מטריצה שכפול אֵיי נותנת את היחידה. בריבועיות מספיק צד אחד.", do=show("r-1")),
    P("בשתיים על שתיים: מחליפים את האלכסון, הופכים סימן לשאר, ומחלקים באֵיי דִּי פחות בִּי סִי.", do=show("r-2")),
    P("ההפכית של מכפלה הופכת את הסדר.", do=show("r-3")),
    P("ובמשוואה, כופלים בהפכית מאותו צד בשני האגפים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.row("A^{-1}=", dg.mat("rr", A1i, size=46), size=46, gap=14),
   panel=st.card("r-1", "rule", "🔑 $AB=I$ מספיק")
         + st.card("r-2", "rule", "🔑 $\\frac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}$")
         + st.card("r-3", "rule", "🔑 $(AB)^{-1}=B^{-1}A^{-1}$")
         + st.card("r-4", "trap", "⚠️ אותו צד בשני האגפים"))

VIDEO = Video("M03", "matrix_inverse", "מטריצה הפיכה ומשוואות מטריציוניות", [title, idea, props, ex2, exam, recap],
              bank={"22A-A-Q1c": None})
