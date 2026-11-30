# -*- coding: utf-8 -*-
"""T05 · הפיכות עם פרמטר — video script (build: tools/video/vid.py T05).

Source: courses/determinants/C05.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
for which real k is A = (k 1 2; 1 k 2; 1 1 k+1) invertible? R1 -> R1 - R2 gives (k-1, 1-k, 0); expanding along the
first row: (k-1)(k^2+k-2) - (1-k)(k-1) = (k-1)^2(k+2) + (k-1)^2 = (k-1)^2(k+3): invertible iff k != 1, -3
(the trap: dividing R1 by k-1 loses the case k = 1).
No bank anchor: the bank's invertibility-with-parameter parts are C05/C08 quiz items (19A-A-Q5a, 20B-A-Q4a,
21B-B-Q3a, 20A-A-Q3a, 21A-A-Q3a, 22A-B-Q3a, 22A-B-Q2d, 22B-A-Q2d) and the rest of the determinants bank is twins.
Avoided on purpose: every C01..C08 quiz item ((a 2;2 a), (1 2 0;0 1 k;1 0 2), z^2+2z+2, 2-iz^3) and the lesson
matrix (1 1 1;1 a 1;1 1 a). Worked examples are new: (a 1 0;1 a 1;0 1 a) = a(a^2-2); (1 2 k;2 k+3 1;1 2 1) =
-(k-1)^2 by row operations; (z 1;-1 z) = z^2+1 over C.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg
import w_matrix_inverse as mi
import w_determinants as wd

S = sp.Matrix
a, k, z = sp.symbols("a k z")
# ---------------------------------------------------------------- ex1: expansion with a parameter
A1 = S([[a, 1, 0], [1, a, 1], [0, 1, a]])
E1 = wd.expand_row(A1, 0)
assert sp.expand(E1[0][2] - (a**2 - 1)) == 0 and E1[1][2] == a and E1[2][0] == 0
assert sp.expand(A1.det() - (a**3 - 2 * a)) == 0 and sp.factor(A1.det()) == a * (a**2 - 2)
assert set(sp.solve(A1.det(), a)) == {0, sp.sqrt(2), -sp.sqrt(2)}

# ---------------------------------------------------------------- ex2: row operations first
C = S([[1, 2, k], [2, k + 3, 1], [1, 2, 1]])
C1 = mi.apply(mi.apply(C, ("add", 1, -2, 0)), ("add", 2, -1, 0))
assert C1 == S([[1, 2, k], [0, k - 1, 1 - 2 * k], [0, 0, 1 - k]])
assert sp.expand(C1.det() - C.det()) == 0 and sp.factor(C.det()) == -(k - 1)**2
assert sp.solve(C.det(), k) == [1]

# ---------------------------------------------------------------- ex3: complex parameter
Z = S([[z, 1], [-1, z]])
assert sp.expand(Z.det() - (z**2 + 1)) == 0 and set(sp.solve(Z.det(), z)) == {sp.I, -sp.I}
assert sp.solve(Z.det().subs(z, sp.Symbol("t", real=True))) == []           # no real root

# ---------------------------------------------------------------- exam (original)
A = S([[k, 1, 2], [1, k, 2], [1, 1, k + 1]])
A2 = mi.apply(A, ("add", 0, -1, 1))
assert A2.row(0) == S([[k - 1, 1 - k, 0]]) and sp.expand(A2.det() - A.det()) == 0
r = wd.expand_row(A2, 0)
assert sp.factor(r[0][2]) == (k - 1) * (k + 2) and sp.expand(r[1][2] - (k - 1)) == 0
assert sp.factor(A.det()) == (k - 1)**2 * (k + 3) and set(sp.solve(A.det(), k)) == {1, -3}
assert A.subs(k, 1).rank() == 1 and A.subs(k, -3).rank() == 2           # both really singular

# ---------------------------------------------------------------- stage pieces
EX1 = dg.col(dg.row(dg.mat("a", A1, size=44, kind="d"), size=44),
             dg.row(("a1", "=a(a^2-1)-1\\cdot(a-0)+0", "h"), size=40),
             dg.row(("a2", "=a^3-2a=a(a^2-2)", "h"), size=40),
             dg.row(("a3", "a\\neq0,\\ \\pm\\sqrt2", "h"), size=40))
EX2 = dg.col(dg.stack("cst", [f'<div id="c0" class="h">{dg.mat("cm0", C, size=42, kind="d")}</div>',
                              f'<div id="c1" class="h">{dg.row(dg.mat("cm1", C1, size=42, kind="d"), "<span class=\"dg-op\">$R_2\\to R_2-2R_1,\\ R_3\\to R_3-R_1$</span>", size=42)}</div>']),
             dg.row(("c2", "=1\\cdot(k-1)(1-k)=-(k-1)^2", "h"), size=40),
             dg.row(("z0", "\\det\\begin{pmatrix}z&1\\\\-1&z\\end{pmatrix}=z^2+1", "h"), size=40),
             dg.row(("z1", "z^2+1=0\\iff z=\\pm i", "h"), size=40))
EXM = dg.col(dg.stack("xst", [f'<div id="x0" class="h">{dg.mat("xm0", A, size=42, kind="d")}</div>',
                              f'<div id="x1" class="h">{dg.row(dg.mat("xm1", A2, size=42, kind="d"), "<span class=\"dg-op\">$R_1\\to R_1-R_2$</span>", size=42)}</div>']),
             dg.row(("y1", "=(k-1)\\det\\begin{pmatrix}k&2\\\\1&k+1\\end{pmatrix}-(1-k)\\det\\begin{pmatrix}1&2\\\\1&k+1\\end{pmatrix}", "h"),
                    size=34),
             dg.row(("y2", "=(k-1)(k-1)(k+2)+(k-1)^2", "h"), size=36),
             dg.row(("y3", "=(k-1)^2(k+3)", "h"), size=38))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>עבור אילו ערכים ממשיים של $k$ המטריצה '
        '$A=\\begin{pmatrix}k&1&2\\\\1&k&2\\\\1&1&k+1\\end{pmatrix}$ הפיכה?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמצא עבור אילו ערכים של פרמטר מטריצה הפיכה."),
    P("נחשב את הדטרמיננטה כפולינום, נפרק אותו לגורמים ונוציא את השורשים, גם כשהם מרוכבים."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם מלכודת שכדאי להכיר.", hold=0.4),
], stage='<div class="kicker">T05 · דטרמיננטות</div><h1>הפיכות עם פרמטר</h1>'
         '<p>הפיכה לכל ערך חוץ משורשי הדטרמיננטה.</p>', layout="title")

ex1 = Scene("ex1", "הדטרמיננטה כפולינום", [
    P("מטריצה הפיכה בדיוק כשהדטרמיננטה שלה שונה מאפס. כשיש פרמטר, הדטרמיננטה היא פולינום בו.",
      do=show("i-1")),
    P("נפתח לפי השורה הראשונה. אֵיי כפול המינור שלו: אֵיי בריבוע פחות אחת.", do=show("a-c-0-0", "a1")),
    P("פחות אחת כפול המינור השני: אחת כפול אֵיי פחות אחת כפול אפס, כלומר אֵיי. והאיבר השלישי אפס.",
      do=hide("a-c-0-0") + show("a-c-0-1")),
    P("יחד: אֵיי בשלישית פחות שתיים אֵיי. מוציאים אֵיי מחוץ לסוגריים.", do=hide("a-c-0-1") + show("a2")),
    P("השורשים: אֵיי שווה אפס, ואֵיי בריבוע שווה שתיים, כלומר פלוס או מינוס שורש שתיים.", do=show("i-2")),
    P("לכן המטריצה הפיכה לכל אֵיי חוץ משלושת הערכים האלה. שימו לב: התשובה היא כל הערכים, חוץ מהשורשים.",
      do=show("a3", "i-3"), hold=0.4),
], stage=EX1,
   panel=st.card("i-1", "rule", "🔑 הפיכה $\\iff\\det A\\neq0$")
         + st.card("i-2", "ex", "$a(a^2-2)=0\\iff a=0,\\pm\\sqrt2$")
         + st.card("i-3", "trap", "⚠️ התשובה: כל הערכים חוץ מהשורשים"))

ex2 = Scene("ex2", "קודם פעולות שורה", [
    P("לפעמים כדאי לבצע פעולות שורה לפני שמחשבים. הנה מטריצה עם פרמטר קֵיי.", do=show("c0")),
    P("מחסירים מהשורה השנייה פעמיים את הראשונה, ומהשלישית את הראשונה. אלה הוספות כפולה, והדטרמיננטה לא משתנה.",
      do=hide("c0") + show("c1", "j-1")),
    P("קיבלנו משולשת. מכפלת האלכסון: אחת, כפול קֵיי פחות אחת, כפול אחת פחות קֵיי.",
      do=show("cm1-c-0-0", "cm1-c-1-1", "cm1-c-2-2", "c2")),
    P("וזה מינוס, קֵיי פחות אחת בריבוע. המטריצה הפיכה לכל קֵיי חוץ מאחת.",
      do=hide("cm1-c-0-0", "cm1-c-1-1", "cm1-c-2-2") + show("j-2")),
    P("ומה עם פרמטר מרוכב? אותה שיטה בדיוק. הנה זֶד ואחת, מינוס אחת וזֶד.", do=show("z0")),
    P("הדטרמיננטה היא זֶד בריבוע ועוד אחת. מעל הממשיים היא אף פעם לא אפס.", do=show("j-3")),
    P("אבל מעל המרוכבים יש לה שני שורשים: אַיי ומינוס אַיי. לכן המטריצה הפיכה לכל זֶד חוץ מהם.",
      do=show("z1", "j-4"), hold=0.4),
], stage=EX2,
   panel=st.card("j-1", "rule", "🔑 $R_i\\to R_i+cR_j$ לא משנה את $\\det$")
         + st.card("j-2", "ex", "הפיכה $\\iff k\\neq1$")
         + st.card("j-3", "plain", "ב-$\\mathbb{R}$: $z^2+1>0$")
         + st.card("j-4", "trap", "⚠️ ב-$\\mathbb{C}$: $z\\neq\\pm i$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: עבור אילו ערכים ממשיים של קֵיי המטריצה הזאת הפיכה?", do=show("x0")),
    P("השורה הראשונה והשנייה כמעט זהות. נחסיר את השנייה מהראשונה, והדטרמיננטה לא תשתנה.",
      do=hide("x0") + show("x1")),
    P("בשורה הראשונה יש עכשיו קֵיי פחות אחת, אחת פחות קֵיי, ואפס. נפתח לפיה.", do=show("xm1-row-0")),
    P("כאן מגיע הפיתוי: לחלק את השורה בקֵיי פחות אחת. אסור, כי כשקֵיי שווה אחת מחלקים באפס.",
      do=show("k-t")),
    P("במקום זה מפתחים. האיבר הראשון כפול המינור שלו, ופחות האיבר השני כפול המינור שלו.", do=show("y1")),
    P("המינור הראשון: קֵיי בריבוע ועוד קֵיי פחות שתיים, שזה קֵיי פחות אחת כפול קֵיי ועוד שתיים. והשני: קֵיי פחות אחת.",
      do=hide("xm1-row-0") + show("y2")),
    P("שני המחוברים מכילים את קֵיי פחות אחת בריבוע. מוציאים אותו, ונשאר קֵיי ועוד שתיים ועוד אחת.",
      do=show("y3")),
    P("כלומר: קֵיי פחות אחת בריבוע, כפול קֵיי ועוד שלוש. השורשים הם אחת ומינוס שלוש.", do=show("k-ok")),
    P("התשובה: המטריצה הפיכה לכל קֵיי חוץ מאחת ומינוס שלוש. ומי שחילק בקֵיי פחות אחת, היה מפספס את קֵיי שווה אחת.",
      hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("k-t", "trap", "⚠️ לא מחלקים ב-$k-1$: אולי הוא $0$")
         + st.card("k-ok", "ex", "הפיכה $\\iff k\\neq1,\\ k\\neq-3$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מחשבים את הדטרמיננטה כפולינום בפרמטר, ואם אפשר, קודם יוצרים אפסים בפעולות שורה.", do=show("r-1")),
    P("מפרקים לגורמים ומוצאים את כל השורשים, ומעל המרוכבים גם את השורשים המרוכבים.", do=show("r-2")),
    P("המטריצה הפיכה לכל ערך חוץ מהשורשים.", do=show("r-3")),
    P("ולא מחלקים בביטוי עם פרמטר, כי הוא עלול להיות אפס. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.col(dg.row("\\det A=(k-1)^2(k+3)", size=52)),
   panel=st.card("r-1", "rule", "🔑 $\\det A$ כפולינום")
         + st.card("r-2", "rule", "🔑 מפרקים ומוצאים שורשים")
         + st.card("r-3", "rule", "🔑 הפיכה לכל ערך חוץ מהשורשים")
         + st.card("r-4", "trap", "⚠️ לא מחלקים בביטוי עם פרמטר"))

VIDEO = Video("T05", "determinants", "הפיכות עם פרמטר", [title, ex1, ex2, exam, recap], bank={})
