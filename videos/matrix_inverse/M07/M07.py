# -*- coding: utf-8 -*-
"""M07 · ההפכית כמכפלת מטריצות אלמנטריות — video script (build: tools/video/vid.py M07).

Source: courses/matrix_inverse/C07.js (lesson + goal). Exam anchors: 23A-B-Q3a (find A^{-1} of
A=(1 -2 -2;0 -1 0;-1 2 3) by row reduction) and 23A-B-Q3b (write A^{-1} as a product of elementary matrices), open
parts (bank key None) that no guided quiz uses. The bank's path: R3+R1, -R2, R1+2R3, R1+2R2 ->
A^{-1}=(3 -2 2;0 -1 0;1 0 1) = E4E3E2E1. Traps: the bank's pitfalls (writing the product in the order of the
operations; confusing an op's matrix with its inverse). Its sibling 23A-B-Q3c is not touched.
Avoided on purpose: every C07 quiz item (the choices E2E1 / E1^{-1}E2^{-1} as asked, the entry of E2E1 for (1 2;3 7),
22A-A-Q3b, 23A-A-Q3b, 21A-B-Q3a) and the lesson matrix (1 2;3 7). The rules A^{-1}=E_k...E_1, A=E_1^{-1}...E_k^{-1}
are taught as the lesson states them (the level goal), on a new matrix: A=(1 0;4 2), R2-4R1 then R2/2:
A^{-1}=E2E1=(1 0;-2 1/2), while E1E2=(1 0;-4 1/2) is wrong; A=E1^{-1}E2^{-1}=(1 0;4 1)(1 0;0 2).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_diagonalization as dg
import w_matrix_inverse as mi

S = sp.Matrix
R_ = sp.Rational
# ---------------------------------------------------------------- example: (1 0;4 2)
A1 = S([[1, 0], [4, 2]])
ops1 = [("add", 1, -4, 0), ("scale", 1, R_(1, 2))]
E1run, A1i, (E1, E2) = mi.inverse_run(A1, ops1)
assert E1 == S([[1, 0], [-4, 1]]) and E2 == S([[1, 0], [0, R_(1, 2)]])
assert A1i == E2 * E1 == S([[1, 0], [-2, R_(1, 2)]])
assert E1 * E2 == S([[1, 0], [-4, R_(1, 2)]]) and E1 * E2 != A1i                  # the wrong order
F1, F2 = E1.inv(), E2.inv()
assert F1 == S([[1, 0], [4, 1]]) and F2 == sp.diag(1, 2) and F1 * F2 == A1

# ---------------------------------------------------------------- exam 23A-B-Q3a/b
Qa, Qb = BANK["23A-B-Q3a"], BANK["23A-B-Q3b"]
assert Qa["contextId"] == Qb["contextId"] == "23A-B-c3" and Qa.get("correctId") is None and Qb.get("correctId") is None
AX = S([[1, -2, -2], [0, -1, 0], [-1, 2, 3]])
opsX = [("add", 2, 1, 0), ("scale", 1, -1), ("add", 0, 2, 2), ("add", 0, 2, 1)]
EX, AXi, EsX = mi.inverse_run(AX, opsX)
assert AXi == S([[3, -2, 2], [0, -1, 0], [1, 0, 1]])
G1, G2, G3, G4 = EsX
assert G1 == S([[1, 0, 0], [0, 1, 0], [1, 0, 1]]) and G2 == sp.diag(1, -1, 1)
assert G3 == S([[1, 0, 2], [0, 1, 0], [0, 0, 1]]) and G4 == S([[1, 2, 0], [0, 1, 0], [0, 0, 1]])
assert G4 * G3 * G2 * G1 == AXi and G1 * G2 * G3 * G4 != AXi
assert G2.inv() == G2                                                               # -R2 undoes itself
assert "\\begin{pmatrix}1&2&0\\\\0&1&0\\\\0&0&1\\end{pmatrix}\\begin{pmatrix}1&0&2" in Qb["solution"]

# ---------------------------------------------------------------- stage pieces
TOP = dg.row("A=", dg.mat("a", A1, size=36), mi.arrow(r"R_2\to R_2-4R_1"),
             dg.mat("a1", E1 * A1, size=36), mi.arrow(r"R_2\to\frac12R_2"), dg.mat("a2", sp.eye(2), size=36),
             size=36, gap=10)
ES = dg.row("E_1=", dg.mat("e1", E1, size=36), r"\quad E_2=", dg.mat("e2", E2, size=36), size=36, gap=10,
            pfx="es", hidden=True)
OK21 = dg.row("E_2E_1=", dg.mat("p21a", E2, size=36), dg.mat("p21b", E1, size=36), "=",
              dg.mat("p21", A1i, size=36), size=36, gap=10, pfx="ok21", hidden=True)
EX1 = dg.col(TOP, dg.stack("eo", [ES, OK21]),
             dg.row("E_1E_2=", dg.mat("p12", E1 * E2, size=36), r"\neq A^{-1}", size=36, gap=10, pfx="bad12",
                    hidden=True),
             dg.row("A=E_1^{-1}E_2^{-1}=", dg.mat("f1", F1, size=36), dg.mat("f2", F2, size=36), size=36, gap=10,
                    pfx="aa", hidden=True))
MX = mi.states("mx", EX, size=38, colw=36)
PX = dg.col(dg.row("A^{-1}=E_4E_3E_2E_1", size=40),
            dg.row(dg.mat("g4", G4, size=32, gap=20), dg.mat("g3", G3, size=32, gap=20), dg.mat("g2", G2, size=32, gap=20),
                   dg.mat("g1", G1, size=32, gap=20), size=32, gap=10, pfx="gp"),
            dg.row("=", dg.mat("gx", AXi, size=36, gap=24), size=36, gap=10, pfx="gres", hidden=True))

STEM = (f'<div class="qstem"><span class="qid">{Qa["id"]}, {Qb["id"]}</span>נתונה '
        '$A=\\begin{pmatrix}1&-2&-2\\\\0&-1&0\\\\-1&2&3\\end{pmatrix}$. (א) הוכיחו ש-$A$ הפיכה על ידי מציאת $A^{-1}$. '
        '(ב) הציגו את $A^{-1}$ כמכפלה של מטריצות אלמנטריות.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב את ההפכית כמכפלה של מטריצות אלמנטריות."),
    P("נראה למה הסדר הוא מהפעולה האחרונה לראשונה, ואיך כותבים גם את המטריצה עצמה."),
    P("ובסוף נפתור שאלת מבחן שלמה: הפכית בדירוג, ואחר כך כמכפלה.", hold=0.4),
], stage='<div class="kicker">M07 · מטריצות ומטריצה הפיכה</div><h1>ההפכית כמכפלת מטריצות אלמנטריות</h1>'
         '<p>$A^{-1}=E_k\\cdots E_2E_1$, הפעולה האחרונה משמאל.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("נניח שדירגנו את אֵיי ליחידה בפעולות אִי אחת, אחריה אִי שתיים, וכן הלאה עד אִי קֵיי."),
    P("כל פעולה כופלת משמאל את מה שהיה. אז הפעולה הראשונה צמודה לאֵיי, והאחרונה הכי משמאל.", do=show("i-1")),
    P("המכפלה של כולן כפול אֵיי שווה ליחידה. ולכן המכפלה הזו היא ההפכית של אֵיי.", do=show("i-2")),
    P("ואם רוצים את אֵיי עצמה, הופכים את שני האגפים: ההפכיות של האלמנטריות, והסדר מתהפך שוב.",
      do=show("i-3")),
    P("כלומר, אֵיי שווה אִי אחת הפוכה, כפול אִי שתיים הפוכה, וכן הלאה עד אִי קֵיי הפוכה.", hold=0.4),
], stage=('<div class="dg-col">'
          '<div id="i-1" class="dg-big h" style="font-size:50px">$E_k\\cdots E_2E_1A=I$</div>'
          '<div id="i-2" class="dg-big h" style="font-size:50px">$A^{-1}=E_k\\cdots E_2E_1$</div>'
          '<div id="i-3" class="dg-big h" style="font-size:50px">$A=E_1^{-1}E_2^{-1}\\cdots E_k^{-1}$</div></div>'),
   panel=st.card("i-r", "rule", "🔑 הפעולה <b>האחרונה</b> עומדת <b>הכי משמאל</b> ב-$A^{-1}$"))
idea.phrases[1].do = show("i-1", "i-r")

ex1 = Scene("ex1", "דוגמה", [
    P("נדרג את המטריצה אחת אפס, ארבע שתיים. קודם מהשורה השנייה מחסירים ארבע פעמים את הראשונה."),
    P("ואז מחלקים את השורה השנייה בשתיים, ומקבלים את היחידה. שתי פעולות.", hold=0.1),
    P("לכל פעולה כותבים את האלמנטרית שלה, על היחידה: מינוס ארבע מתחת לאלכסון, וחצי באלכסון.", do=show("es")),
    P("ההפכית היא אִי שתיים כפול אִי אחת. האחרונה משמאל.", do=hide("es") + show("ok21", "d-1")),
    P("יוצא אחת אפס, מינוס שתיים וחצי. בדיקה מהירה: כפול אֵיי זה נותן את היחידה.", do=show("d-2")),
    P("ומה אם כופלים בסדר הביצוע, אִי אחת כפול אִי שתיים? יוצא מינוס ארבע במקום מינוס שתיים. זה לא ההפכית.",
      do=show("bad12", "d-t")),
    P("ואת אֵיי עצמה כותבים עם ההפכיות: הוספת ארבע פעמים השורה הראשונה, וכפל בשתיים.", do=show("aa")),
    P("כופלים את שתיהן, ומקבלים בדיוק את אחת אפס, ארבע שתיים.", do=show("d-3"), hold=0.4),
], stage=EX1,
   panel=st.card("d-1", "rule", "🔑 $A^{-1}=E_2E_1$")
         + st.card("d-2", "ex", "$A^{-1}A=I$ ✓")
         + st.card("d-t", "trap", "⚠️ $E_1E_2\\neq A^{-1}$")
         + st.card("d-3", "plain", "$E_1^{-1}E_2^{-1}=A$ ✓"))

exam_a = Scene("examA", "שאלה ממבחן: הפכית", [
    P("שאלה ממבחן בשני סעיפים. קודם מוצאים את ההפכית בדירוג, ורושמים כל פעולה.", do=show("mx-s0")),
    P("פעולה ראשונה: לשורה השלישית מוסיפים את הראשונה. מינוס אחת ועוד אחת זה אפס.",
      do=hide("mx-s0") + show("mx-s1")),
    P("פעולה שנייה: כופלים את השורה השנייה במינוס אחת, כדי לקבל אחת באלכסון.", do=hide("mx-s1") + show("mx-s2")),
    P("פעולה שלישית: לשורה הראשונה מוסיפים פעמיים את השלישית, ומאפסים את המינוס שתיים בפינה.",
      do=hide("mx-s2") + show("mx-s3")),
    P("ופעולה רביעית: לשורה הראשונה מוסיפים פעמיים את השנייה. משמאל היחידה.", do=hide("mx-s3") + show("mx-s4")),
    P("מימין ההפכית: שלוש, מינוס שתיים, שתיים. אפס, מינוס אחת, אפס. אחת, אפס, אחת.",
      do=show("mx-s4-col-3", "mx-s4-col-4", "mx-s4-col-5", "y-1"), hold=0.4),
], stage=MX,
   panel=STEM + st.card("y-1", "rule", "🔑 $A^{-1}=\\begin{pmatrix}3&-2&2\\\\0&-1&0\\\\1&0&1\\end{pmatrix}$"))

exam_b = Scene("examB", "שאלה ממבחן: מכפלה", [
    P("סעיף ב: היו ארבע פעולות, ולכן ארבע אלמנטריות. ההפכית היא אִי ארבע אִי שלוש אִי שתיים אִי אחת."),
    P("הכי מימין, אִי אחת: הוספת השורה הראשונה לשלישית. לכן אחת בשורה השלישית, בעמודה הראשונה.",
      do=show("g1-c-2-0")),
    P("לידה, אִי שתיים: כפל השורה השנייה במינוס אחת. מינוס אחת באלכסון.",
      do=hide("g1-c-2-0") + show("g2-c-1-1")),
    P("אִי שלוש: פעמיים השורה השלישית אל הראשונה. לכן שתיים בשורה הראשונה, בעמודה השלישית.",
      do=hide("g2-c-1-1") + show("g3-c-0-2")),
    P("ואִי ארבע, הפעולה האחרונה, הכי משמאל: שתיים בשורה הראשונה, בעמודה השנייה.",
      do=hide("g3-c-0-2") + show("g4-c-0-1")),
    P("המלכודת: לכתוב אותן בסדר הביצוע, מאִי אחת משמאל. אז המכפלה כבר לא ההפכית.",
      do=hide("g4-c-0-1") + show("z-t2")),
    P("ועוד מלכודת: לכתוב את ההפכית של הפעולה במקום הפעולה עצמה. כאן כותבים את הפעולות עצמן.", do=show("z-t3")),
    P("בדיקה: כופלים את ארבע המטריצות, ומקבלים בדיוק את ההפכית שמצאנו בסעיף א.", do=show("gres", "z-ok"),
      hold=0.5),
], stage=PX,
   panel=STEM
         + st.card("z-t2", "trap", "⚠️ $E_1E_2E_3E_4\\neq A^{-1}$")
         + st.card("z-t3", "trap", "⚠️ ב-$A^{-1}$: הפעולות עצמן, לא ההפכיות")
         + st.card("z-ok", "ex", "$E_4E_3E_2E_1=A^{-1}$ ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מדרגים את אֵיי ליחידה פעם אחת, ולכל פעולה רושמים את האלמנטרית שלה.", do=show("r-1")),
    P("ההפכית היא המכפלה מהפעולה האחרונה לראשונה.", do=show("r-2")),
    P("ואֵיי עצמה היא מכפלת ההפכיות, מהראשונה לאחרונה.", do=show("r-3")),
    P("ובסוף בודקים שהמכפלה באמת נותנת את ההפכית. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=('<div class="dg-col">'
          '<div class="dg-big" style="font-size:50px">$A^{-1}=E_k\\cdots E_1$</div>'
          '<div class="dg-big" style="font-size:50px">$A=E_1^{-1}\\cdots E_k^{-1}$</div></div>'),
   panel=st.card("r-1", "rule", "🔑 פעולה אחת = אלמנטרית אחת")
         + st.card("r-2", "rule", "🔑 $A^{-1}=E_k\\cdots E_1$")
         + st.card("r-3", "rule", "🔑 $A=E_1^{-1}\\cdots E_k^{-1}$")
         + st.card("r-4", "ex", "בודקים את המכפלה"))

VIDEO = Video("M07", "matrix_inverse", "ההפכית כמכפלת מטריצות אלמנטריות", [title, idea, ex1, exam_a, exam_b, recap],
              bank={"23A-B-Q3a": None, "23A-B-Q3b": None})
