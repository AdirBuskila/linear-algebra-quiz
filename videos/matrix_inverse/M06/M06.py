# -*- coding: utf-8 -*-
"""M06 · חישוב ההפכית בדירוג — video script (build: tools/video/vid.py M06).

Source: courses/matrix_inverse/C06.js (lesson + goal). Exam anchor: 20B-A-Q4b (A^{-1} of A=(2a 4 4+2a; a 3 5; 1 1 a)
at a=0, i.e. (0 4 4;0 3 5;1 1 0)), an open part (bank key None) that no guided quiz uses; it follows the bank's own
path R1<->R3, R2/3, R3-4R2, R3*(-3/8), R2-(5/3)R3, R1-R2 -> A^{-1} = (-5/8 1/2 1; 5/8 -1/2 0; -3/8 1/2 0). Its traps
are the bank's pitfalls (a zero in the corner -> swap first; fractions in the I half). Its sibling 20B-A-Q4c is D03's
anchor (another matrix B); this video does not touch it.
Avoided on purpose: every C06 quiz item ((1 2;3 7) and its steps, the zero-row conclusion asked as a choice, the
inverse of (1 0 0;2 1 0;0 0 1), 22A-A-Q3a, 23A-A-Q3a, 22B-B-Q3a). Worked examples are new: (2 5;1 3)^{-1} = (3 -5;-1 2)
by swap, R2-2R1, -R2, R1-3R2; the singular (1 2 1;2 1 3;3 3 4) (R3 = R1+R2) -> a zero row on the left.
Every state on screen comes from w_param_systems.Elim (each row op checked); inverse_run asserts A A^{-1} = I.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_diagonalization as dg
import w_matrix_inverse as mi

S = sp.Matrix
R_ = sp.Rational
# ---------------------------------------------------------------- example 1: 2x2
A1 = S([[2, 5], [1, 3]])
E1, A1i, _ = mi.inverse_run(A1, [("swap", 0, 1), ("add", 1, -2, 0), ("scale", 1, -1), ("add", 0, -3, 1)])
assert A1i == S([[3, -5], [-1, 2]])
assert E1.states[2][0] == S([[1, 3, 0, 1], [0, -1, 1, -2]])

# ---------------------------------------------------------------- example 2: singular
C = S([[1, 2, 1], [2, 1, 3], [3, 3, 4]])
assert C.row(2) == C.row(0) + C.row(1) and C.rank() == 2
E2 = mi.ElimAI(C.row_join(sp.eye(3)).tolist(), 3).add(1, -2, 0).add(2, -3, 0).add(2, -1, 1)
assert E2.M[2, :3] == sp.zeros(1, 3) and E2.M[2, 3:] == S([[-1, -1, 1]])
assert E2.M[1, :3] == S([[0, -3, 1]])

# ---------------------------------------------------------------- exam 20B-A-Q4b
Q = BANK["20B-A-Q4b"]
assert Q.get("correctId") is None and Q["contextId"] == "20B-A-c4a"
a = sp.symbols("a")
Apar = S([[2 * a, 4, 4 + 2 * a], [a, 3, 5], [1, 1, a]])
AX = Apar.subs(a, 0)
assert AX == S([[0, 4, 4], [0, 3, 5], [1, 1, 0]]) and AX.det() == 8
opsX = [("swap", 0, 2), ("scale", 1, R_(1, 3)), ("add", 2, -4, 1), ("scale", 2, R_(-3, 8)), ("add", 1, R_(-5, 3), 2),
        ("add", 0, -1, 1)]
EX, AXi, _ = mi.inverse_run(AX, opsX)
assert AXi == S([[R_(-5, 8), R_(1, 2), 1], [R_(5, 8), R_(-1, 2), 0], [R_(-3, 8), R_(1, 2), 0]])
assert EX.states[3][0][2, :] == S([[0, 0, R_(-8, 3), 1, R_(-4, 3), 0]])
assert "-5/8" in Q["solution"] or "\\frac{5}{8}" in Q["solution"] or "5/8" in Q["solution"]
# the trap: R2 -> R2 - 4... without the swap the pivot is 0 and nothing below it can be cleared by it
assert AX[0, 0] == 0

# ---------------------------------------------------------------- stage pieces
M1 = mi.states("m1", E1, size=48)
M2 = mi.states("m2", E2, size=40)
MX = mi.states("mx", EX, size=36, colw=34)
AI = ('<div class="dg-big" style="font-size:54px">$\\left(A\\,\\middle|\\,I\\right)\\ \\longrightarrow\\ '
      '\\left(I\\,\\middle|\\,A^{-1}\\right)$</div>')

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונה '
        '$A=\\begin{pmatrix}2a&4&4+2a\\\\a&3&5\\\\1&1&a\\end{pmatrix}$, כאשר $a$ פרמטר ממשי. '
        'חשבו את $A^{-1}$ עבור $a=0$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחשב הפכית של כל מטריצה, לא רק שתיים על שתיים, בעזרת דירוג."),
    P("נבין למה השיטה עובדת, ונזהה מתי המטריצה בכלל לא הפיכה."),
    P("ובסוף נחשב הפכית ממבחן, עם אפס בפינה ועם שברים.", hold=0.4),
], stage='<div class="kicker">M06 · מטריצות ומטריצה הפיכה</div><h1>חישוב ההפכית בדירוג</h1>'
         '<p>מדרגים את $(A|I)$ עד $(I|A^{-1})$.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כותבים את אֵיי, ולידה, מימין לקו, את מטריצת היחידה."),
    P("מדרגים את כל השורה, משני צדי הקו, עד שבצד שמאל מתקבלת היחידה.", do=show("i-1")),
    P("ואז בצד ימין עומדת ההפכית. למה?", hold=0.2),
    P("כל פעולת שורה היא כפל משמאל באלמנטרית. אם הן הפכו את אֵיי ליחידה, המכפלה שלהן היא אֵיי הפוכה.",
      do=show("i-2")),
    P("ואת אותן פעולות עשינו גם על היחידה שבצד ימין. מכפלה כפול היחידה היא המכפלה עצמה, כלומר ההפכית.",
      do=show("i-3")),
    P("לכן אסור לבצע פעולה רק על צד אחד, ואסור פעולות עמודה.", do=show("i-t"), hold=0.4),
], stage=AI,
   panel=st.card("i-1", "rule", "🔑 מדרגים עד שמשמאל יש $I$")
         + st.card("i-2", "plain", "$E_k\\cdots E_1A=I\\ \\Rightarrow\\ E_k\\cdots E_1=A^{-1}$")
         + st.card("i-3", "plain", "$E_k\\cdots E_1I=A^{-1}$")
         + st.card("i-t", "trap", "⚠️ רק פעולות שורה, ועל שני הצדדים"))

ex1 = Scene("ex1", "דוגמה 2 על 2", [
    P("נהפוך את המטריצה שתיים חמש, אחת שלוש. כותבים אותה ואת היחידה.", do=show("m1-s0")),
    P("נוח שבפינה תהיה אחת. אז מחליפים בין שתי השורות.", do=hide("m1-s0") + show("m1-s1")),
    P("מאפסים מתחת לאחת: מהשורה השנייה מחסירים פעמיים את הראשונה. שימו לב גם לצד ימין.",
      do=hide("m1-s1") + show("m1-s2", "m1-s2-c-1-2", "m1-s2-c-1-3")),
    P("בצד ימין: אחת פחות אפס זה אחת, ואפס פחות שתיים זה מינוס שתיים.",
      do=show("a-t")),
    P("האיבר המוביל בשורה השנייה הוא מינוס אחת. כופלים את השורה במינוס אחת.",
      do=hide("m1-s2", "m1-s2-c-1-2", "m1-s2-c-1-3") + show("m1-s3")),
    P("ועכשיו מאפסים מעל האלכסון: מהשורה הראשונה מחסירים שלוש פעמים את השנייה.", do=hide("m1-s3") + show("m1-s4")),
    P("משמאל היחידה, ולכן מימין ההפכית: שלוש, מינוס חמש, מינוס אחת, שתיים.",
      do=show("m1-s4-col-2", "m1-s4-col-3", "a-1")),
    P("בדיקה: שתיים כפול שלוש ועוד חמש כפול מינוס אחת זה אחת. והשאר מתאים ליחידה.", do=show("a-2"), hold=0.4),
], stage=M1,
   panel=st.card("a-t", "trap", "⚠️ כל פעולה גם על צד ימין")
         + st.card("a-1", "rule", "🔑 $A^{-1}=\\begin{pmatrix}3&-5\\\\-1&2\\end{pmatrix}$")
         + st.card("a-2", "ex", "$AA^{-1}=I$ ✓"))

ex2 = Scene("ex2", "כשאין הפכית", [
    P("ומה קורה כשהמטריצה לא הפיכה? הנה מטריצה מסדר שלוש.", do=show("m2-s0")),
    P("מאפסים את העמודה הראשונה: מהשורה השנייה פעמיים הראשונה, ומהשלישית שלוש פעמים הראשונה.",
      do=hide("m2-s0") + show("m2-s2")),
    P("השורה השנייה והשלישית יצאו זהות בצד שמאל: אפס, מינוס שלוש, אחת.", do=show("m2-s2-row-1", "m2-s2-row-2")),
    P("מחסירים את השנייה מהשלישית, ובצד שמאל מתקבלת **שורת אפסים**.",
      do=hide("m2-s2", "m2-s2-row-1", "m2-s2-row-2") + show("m2-s3", "m2-s3-c-2-0", "m2-s3-c-2-1", "m2-s3-c-2-2")),
    P("מכאן אי אפשר להגיע ליחידה בצד שמאל. לכן המטריצה **אינה הפיכה**, ועוצרים.", do=show("b-1")),
    P("והסיבה: השורה השלישית המקורית היא סכום של שתי הראשונות.", do=show("b-2")),
    P("וצד ימין לא משנה כאן: הוא אף פעם לא מתאפס, ובכל זאת אין הפכית.", hold=0.4),
], stage=M2,
   panel=st.card("b-1", "rule", "🔑 שורת אפסים משמאל: $A$ אינה הפיכה")
         + st.card("b-2", "plain", "$R_3=R_1+R_2$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מטריצה עם פרמטר אֵיי, ומבקשים את ההפכית כשאֵיי שווה אפס. קודם מציבים אפס.", do=show("mx-s0")),
    P("בפינה יש אפס. אי אפשר לאפס בעזרתו, אז מחליפים בין השורה הראשונה לשלישית.",
      do=hide("mx-s0") + show("mx-s1", "x-t1")),
    P("באמצע יש שלוש. מחלקים את השורה השנייה בשלוש, וגם בצד ימין יוצא שליש.", do=hide("mx-s1") + show("mx-s2")),
    P("מאפסים את הארבע שבשורה השלישית: מחסירים ארבע פעמים את השורה השנייה.",
      do=hide("mx-s2") + show("mx-s3", "mx-s3-c-2-2")),
    P("ארבע פחות ארבע כפול חמש שלישים, יוצא מינוס שמונה שלישים.", hold=0.1),
    P("כופלים את השורה השלישית במינוס שלוש חלקי שמונה, כדי לקבל אחת באלכסון.",
      do=hide("mx-s3", "mx-s3-c-2-2") + show("mx-s4", "x-t2")),
    P("מאפסים מעל האלכסון: מהשורה השנייה מחסירים חמש שלישים כפול השלישית.", do=hide("mx-s4") + show("mx-s5")),
    P("ולבסוף מהשורה הראשונה מחסירים את השנייה. משמאל היחידה.", do=hide("mx-s5") + show("mx-s6")),
    P("ומימין ההפכית. בשורה הראשונה: מינוס חמש חלקי שמונה, חצי, ואחת.",
      do=show("mx-s6-col-3", "mx-s6-col-4", "mx-s6-col-5", "x-ok")),
    P("בדיקה: מכפלת אֵיי בהפכית נותנת את מטריצת היחידה, ולכן אֵיי הפיכה וזו ההפכית שלה.",
      do=show("x-chk"), hold=0.5),
], stage=MX,
   panel=STEM
         + st.card("x-t1", "trap", "⚠️ אפס בפינה: מחליפים שורות")
         + st.card("x-t2", "trap", "⚠️ שברים: כל פעולה גם על צד ימין")
         + st.card("x-ok", "rule", "🔑 משמאל $I$, ולכן מימין $A^{-1}$")
         + st.card("x-chk", "ex", "$AA^{-1}=I$ ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כותבים את אֵיי ולידה את היחידה, ומדרגים את כל השורה.", do=show("r-1")),
    P("קודם מאפסים מתחת לאלכסון, אחר כך מעליו, ורק אז קוראים את ההפכית מימין.", do=show("r-2")),
    P("אפס בפינה? מחליפים שורות. ושורת אפסים משמאל אומרת שאין הפכית.", do=show("r-3")),
    P("ותמיד בודקים שאֵיי כפול ההפכית נותנת את היחידה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=AI,
   panel=st.card("r-1", "rule", "🔑 $(A|I)\\to(I|A^{-1})$")
         + st.card("r-2", "rule", "🔑 למטה, אחר כך למעלה")
         + st.card("r-3", "trap", "⚠️ שורת אפסים משמאל: לא הפיכה")
         + st.card("r-4", "ex", "בודקים $AA^{-1}=I$"))

VIDEO = Video("M06", "matrix_inverse", "חישוב ההפכית בדירוג", [title, idea, ex1, ex2, exam, recap],
              bank={"20B-A-Q4b": None})
