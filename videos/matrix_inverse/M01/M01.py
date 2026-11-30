# -*- coding: utf-8 -*-
"""M01 · פעולות על מטריצות — video script (build: tools/video/vid.py M01).

Source: courses/matrix_inverse/C01.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
prove or disprove (A+B)(A-B) = A^2 - B^2 for all square A, B (false: the middle terms are -AB+BA; counterexample
P=(1 1;0 1), Q=(1 0;1 1): (P+Q)(P-Q) = (-1 2;-2 1) but P^2-Q^2 = (0 2;-2 0)).
No bank anchor: the bank's matrix-algebra parts are quiz items (19A-A-Q5c, 24A-A-Q1c, 22A-B-Q3c, 23B-B-Q1b) or
their twins (21B-B-Q1c = the C03 lesson equation CXD=C+D).
Avoided on purpose: every C01 quiz item (orders 2x3 · 3x4, the entry of (1 2;3 -1)(2 0;1 5), (0 1;0 0)^2, the
expansion of (A+B)^2, B^2=I with B != ±I) and the lesson pair (1 2;3 4), (0 1;1 0). The exam expands (A+B)(A-B),
never (A+B)^2. Worked examples are new: A=(1 -1 2;0 3 1), B=(2 0 1;-1 1 4): A+B, 2A; A·C with C=(1 2;0 1;3 -1)
(2x3 · 3x2 = 2x2, CA is 3x3); PQ != QP; (1 1;1 1)(1 -1;-1 1) = 0.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg

S = sp.Matrix
# ---------------------------------------------------------------- sum and scalar
A = S([[1, -1, 2], [0, 3, 1]])
B = S([[2, 0, 1], [-1, 1, 4]])
assert A.shape == B.shape == (2, 3)
assert A + B == S([[3, -1, 3], [-1, 4, 5]]) and 2 * A == S([[2, -2, 4], [0, 6, 2]])

# ---------------------------------------------------------------- product 2x3 · 3x2
C = S([[1, 2], [0, 1], [3, -1]])
AC = A * C
assert AC == S([[7, -1], [3, 2]])
assert AC[0, 0] == 1 * 1 + (-1) * 0 + 2 * 3 == 7
assert AC[0, 1] == 1 * 2 + (-1) * 1 + 2 * (-1) == -1
assert AC[1, 0] == 0 * 1 + 3 * 0 + 1 * 3 == 3 and AC[1, 1] == 0 * 2 + 3 * 1 + 1 * (-1) == 2
assert (C * A).shape == (3, 3)

# ---------------------------------------------------------------- not commutative, zero divisors
Pm, Qm = S([[1, 1], [0, 1]]), S([[1, 0], [1, 1]])
assert Pm * Qm == S([[2, 1], [1, 1]]) and Qm * Pm == S([[1, 1], [1, 2]])
Z1, Z2 = S([[1, 1], [1, 1]]), S([[1, -1], [-1, 1]])
assert Z1 * Z2 == sp.zeros(2) and Z1 != sp.zeros(2) and Z2 != sp.zeros(2)

# ---------------------------------------------------------------- exam (original): (A+B)(A-B) vs A^2-B^2
a, b = sp.symbols("a b", commutative=False)
assert sp.expand((a + b) * (a - b)) == a**2 - a * b + b * a - b**2
L = (Pm + Qm) * (Pm - Qm)
R = Pm**2 - Qm**2
assert Pm + Qm == S([[2, 1], [1, 2]]) and Pm - Qm == S([[0, 1], [-1, 0]])
assert L == S([[-1, 2], [-2, 1]]) and R == S([[0, 2], [-2, 0]]) and L != R
assert Pm**2 == S([[1, 2], [0, 1]]) and Qm**2 == S([[1, 0], [2, 1]])
assert L - R == Qm * Pm - Pm * Qm                     # the difference is exactly BA - AB

# ---------------------------------------------------------------- stage pieces
SUM = dg.row(dg.mat("sa", A, size=40, gap=30), "+", dg.mat("sb", B, size=40, gap=30), "=",
             dg.mat("ss", A + B, size=40, gap=30, reveal=True), size=40, gap=18)
SC = dg.row("2\\cdot", dg.mat("k2", A, size=40, gap=30), "=", dg.mat("k2r", 2 * A, size=40, gap=30), size=40, gap=18,
            pfx="sc", hidden=True)
PRD = dg.row(dg.mat("pa", A, size=44, gap=30), dg.mat("pc", C, size=44, gap=30), "=",
             dg.mat("pr", AC, size=44, gap=30, reveal=True), size=44, gap=18)
ORD = ('<div class="dg-row" dir="ltr" style="font-size:40px;gap:16px">'
       '<span id="o-1" class="dg-sym h">$(2\\times3)\\cdot(3\\times2)\\ \\to\\ 2\\times2$</span></div>')
NC = dg.col(dg.row(dg.mat("pq1", Pm, size=42), dg.mat("pq2", Qm, size=42), "=", dg.mat("pq", Pm * Qm, size=42),
                   size=42, gap=16, pfx="nc1", hidden=True),
            dg.row(dg.mat("qp1", Qm, size=42), dg.mat("qp2", Pm, size=42), "=", dg.mat("qp", Qm * Pm, size=42),
                   size=42, gap=16, pfx="nc2", hidden=True),
            dg.row(dg.mat("z1", Z1, size=42), dg.mat("z2", Z2, size=42), "=", dg.mat("zz", sp.zeros(2), size=42),
                   size=42, gap=16, pfx="nc3", hidden=True))
EXL = dg.col(dg.row("(P+Q)(P-Q)=", dg.mat("xl1", Pm + Qm, size=40), dg.mat("xl2", Pm - Qm, size=40), "=",
                    dg.mat("xl", L, size=40), size=40, gap=14, pfx="xa", hidden=True),
             dg.row("P^2-Q^2=", dg.mat("xr1", Pm**2, size=40), "-", dg.mat("xr2", Qm**2, size=40), "=",
                    dg.mat("xr", R, size=40), size=40, gap=14, pfx="xb", hidden=True),
             '<div id="xpq" class="dg-row h" dir="ltr" style="font-size:40px;gap:40px">'
             '<span class="dg-sym">$P=\\begin{pmatrix}1&1\\\\0&1\\end{pmatrix}$</span>'
             '<span class="dg-sym">$Q=\\begin{pmatrix}1&0\\\\1&1\\end{pmatrix}$</span></div>')

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הוכיחו או הפריכו: לכל שתי מטריצות ריבועיות $A,B$ '
        'מאותו סדר מתקיים $(A+B)(A-B)=A^2-B^2$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לחבר מטריצות, לכפול מטריצה במספר, ולכפול שתי מטריצות זו בזו."),
    P("נראה מתי מכפלה מוגדרת, ואיך מחשבים כל איבר שלה: שורה כפול עמודה."),
    P("ובסוף נפריך טענה בסגנון מבחן, שנראית נכונה לגמרי.", hold=0.4),
], stage='<div class="kicker">M01 · מטריצות ומטריצה הפיכה</div><h1>פעולות על מטריצות</h1>'
         '<p>חיבור, כפל בסקלר וכפל מטריצות, והכפל אינו חילופי.</p>', layout="title")

idea = Scene("idea", "חיבור וכפל בסקלר", [
    P("מטריצה היא טבלה של מספרים. לשתי המטריצות כאן יש שתי שורות ושלוש עמודות.",
      do=show("sa-row-0", "sa-row-1")),
    P("לכן הסדר שלהן הוא $2\\times3$: קודם מספר השורות, ואחר כך מספר העמודות.",
      say="לכן הסדר שלהן הוא שתיים על שלוש: קודם מספר השורות, ואחר כך מספר העמודות.",
      do=hide("sa-row-0", "sa-row-1") + show("i-1")),
    P("חיבור מוגדר רק למטריצות מאותו סדר, והוא נעשה איבר-איבר.", do=show("i-2")),
    P("בפינה השמאלית העליונה: אחת ועוד שתיים, זה שלוש.",
      do=show("sa-c-0-0", "sb-c-0-0", "ss-c-0-0", "ss-v-0-0")),
    P("ובפינה הימנית התחתונה: אחת ועוד ארבע, זה חמש. וכך לכל שישת האיברים.",
      do=hide("sa-c-0-0", "sb-c-0-0", "ss-c-0-0") + show("sa-c-1-2", "sb-c-1-2", "ss-c-1-2", "ss-v-1-2")),
    P("הנה הסכום המלא.", do=hide("sa-c-1-2", "sb-c-1-2", "ss-c-1-2")
      + show(*[f"ss-v-{i}-{j}" for i in range(2) for j in range(3)])),
    P("כפל בסקלר גם הוא איבר-איבר: כופלים כל איבר במספר. פעמיים אֵיי נותן את המטריצה הזאת.",
      do=show("sc", "i-3")),
    P("עד כאן הכול כמו במספרים. ההפתעה מגיעה בכפל של שתי מטריצות.", hold=0.4),
], stage=f'<div class="dg-col">{SUM}{SC}</div>',
   panel=st.card("i-1", "plain", "סדר: שורות $\\times$ עמודות")
         + st.card("i-2", "rule", "🔑 חיבור: רק לאותו סדר, איבר-איבר")
         + st.card("i-3", "ex", "$(2A)_{ij}=2\\,a_{ij}$"))

ex1 = Scene("ex1", "כפל מטריצות", [
    P("נכפול את אֵיי, מסדר שתיים על שלוש, במטריצה סִי מסדר שלוש על שתיים."),
    P("הכפל מוגדר כשמספר העמודות של השמאלית שווה למספר השורות של הימנית. כאן שלוש ושלוש.",
      do=show("o-1", "e-1")),
    P("והתוצאה מקבלת את המספרים החיצוניים: שתי שורות ושתי עמודות.", do=show("e-2")),
    P("איך מחשבים איבר? האיבר בשורה הראשונה ובעמודה הראשונה: שורה ראשונה של אֵיי, כפול עמודה ראשונה של סִי.",
      do=show("pa-row-0", "pc-col-0", "pr-c-0-0")),
    P("כופלים זוגות ומחברים: אחת כפול אחת, ועוד מינוס אחת כפול אפס, ועוד שתיים כפול שלוש. יוצא שבע.",
      do=show("pr-v-0-0", "e-3")),
    P("אותה שורה עם העמודה השנייה: שתיים, פחות אחת, פחות שתיים. יוצא מינוס אחת.",
      do=hide("pc-col-0", "pr-c-0-0", "e-3") + show("pc-col-1", "pr-c-0-1", "pr-v-0-1")),
    P("עכשיו השורה השנייה של אֵיי עם העמודה הראשונה: אפס, ועוד אפס, ועוד אחת כפול שלוש. יוצא שלוש.",
      do=hide("pa-row-0", "pc-col-1", "pr-c-0-1") + show("pa-row-1", "pc-col-0", "pr-c-1-0", "pr-v-1-0")),
    P("ועם העמודה השנייה: אפס, ועוד שלוש, פחות אחת. יוצא שתיים.",
      do=hide("pc-col-0", "pr-c-1-0") + show("pc-col-1", "pr-c-1-1", "pr-v-1-1")),
    P("ומה עם סִי כפול אֵיי? שלוש על שתיים כפול שתיים על שלוש: מוגדר, אבל יוצאת מטריצה שלוש על שלוש.",
      do=hide("pa-row-1", "pc-col-1", "pr-c-1-1") + show("e-4")),
    P("כלומר כאן שתי המכפלות אפילו לא מאותו גודל. הסדר של הגורמים חשוב.", hold=0.4),
], stage=f'<div class="dg-col">{PRD}{ORD}</div>',
   panel=st.card("e-1", "rule", "🔑 $(m\\times n)\\cdot(n\\times p)$ מוגדר")
         + st.card("e-2", "plain", "התוצאה מסדר $m\\times p$")
         + st.card("e-3", "ex", "$1\\cdot1+(-1)\\cdot0+2\\cdot3=7$")
         + st.card("e-4", "trap", "⚠️ $CA$ מסדר $3\\times3$, ולכן $AC\\neq CA$"))

ex2 = Scene("ex2", "הכפל אינו חילופי", [
    P("גם כששתי המכפלות מאותו סדר, הן בדרך כלל שונות. הנה שתי מטריצות פשוטות, פִּי וקְיוּ."),
    P("פִּי כפול קְיוּ: בשורה הראשונה שתיים ואחת, ובשנייה אחת ואחת.", do=show("nc1")),
    P("ובסדר ההפוך, קְיוּ כפול פִּי: בשורה הראשונה אחת ואחת, ובשנייה אחת ושתיים. מטריצה אחרת.",
      do=show("nc2", "n-1")),
    P("לכן הכפל של מטריצות **אינו חילופי**. אסור להחליף סדר בלי סיבה.", do=show("n-2")),
    P("ועוד הבדל ממספרים: מכפלה של שתי מטריצות שונות מאפס יכולה לצאת אפס.", do=show("nc3")),
    P("כאן כל שורה של השמאלית כפול כל עמודה של הימנית נותנת אחת פחות אחת, כלומר אפס.", do=show("n-3")),
    P("אז מ-$AB=0$ אי אפשר להסיק ש-$A=0$ או ש-$B=0$.",
      say="אז ממכפלה ששווה אפס אי אפשר להסיק שאחד הגורמים הוא אפס.", do=show("n-4"), hold=0.4),
], stage=NC,
   panel=st.card("n-1", "plain", "$PQ\\neq QP$")
         + st.card("n-2", "rule", "🔑 בדרך כלל $AB\\neq BA$")
         + st.card("n-3", "ex", "$1\\cdot1+1\\cdot(-1)=0$")
         + st.card("n-4", "trap", "⚠️ $AB=0$ לא גורר $A=0$ או $B=0$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הוכיחו או הפריכו. לכל שתי מטריצות ריבועיות, סכום כפול הפרש שווה להפרש הריבועים."),
    P("במספרים זו נוסחת כפל מקוצר. אבל כאן צריך לפתוח סוגריים בזהירות, בלי להחליף סדר.", do=show("x-1")),
    P("$A$ כפול $A$ זה $A^2$. $A$ כפול מינוס $B$ זה מינוס $AB$.",
      say="אֵיי כפול אֵיי זה אֵיי בריבוע. אֵיי כפול מינוס בִּי זה מינוס אֵיי בִּי."),
    P("$B$ כפול $A$ זה $BA$, ו-$B$ כפול מינוס $B$ זה מינוס $B^2$.",
      say="בִּי כפול אֵיי זה בִּי אֵיי, ובִּי כפול מינוס בִּי זה מינוס בִּי בריבוע.", do=show("x-2")),
    P("האיברים האמצעיים הם מינוס $AB$ ועוד $BA$. הם מתבטלים רק כש-$AB=BA$.",
      say="האיברים האמצעיים הם מינוס אֵיי בִּי ועוד בִּי אֵיי. הם מתבטלים רק כשאֵיי בִּי שווה לבִּי אֵיי.",
      do=show("x-t")),
    P("לכן הטענה לא נכונה, וצריך דוגמה נגדית: זוג שלא מתחלף. פִּי וקְיוּ מהדוגמה הקודמת מתאימות.",
      do=show("xpq")),
    P("הסכום שלהן הוא שתיים אחת, אחת שתיים. ההפרש הוא אפס אחת, מינוס אחת אפס.", do=show("xa")),
    P("והמכפלה: בשורה הראשונה מינוס אחת ושתיים, ובשנייה מינוס שתיים ואחת.", do=show("xl-c-0-0", "xl-c-1-1")),
    P("מצד שני, פִּי בריבוע פחות קְיוּ בריבוע: אפס ושתיים, מינוס שתיים ואפס.",
      do=hide("xl-c-0-0", "xl-c-1-1") + show("xb")),
    P("על האלכסון יש מינוס אחת ואחת מול אפס ואפס. המטריצות שונות, והטענה הופרכה.",
      do=show("xl-c-0-0", "xl-c-1-1", "xr-c-0-0", "xr-c-1-1", "x-ok")),
    P("ובדיקה: ההפרש בין שני הצדדים הוא בדיוק קְיוּ פִּי פחות פִּי קְיוּ. זה האיבר שלא התבטל.",
      do=hide("xl-c-0-0", "xl-c-1-1", "xr-c-0-0", "xr-c-1-1") + show("x-3"), hold=0.5),
], stage=EXL,
   panel=STEM
         + st.card("x-1", "plain", "$(A+B)(A-B)=A^2-AB+BA-B^2$")
         + st.card("x-2", "rule", "🔑 שומרים על הסדר: $A$ משמאל נשאר משמאל")
         + st.card("x-t", "trap", "⚠️ $-AB+BA$ מתבטל רק כש-$AB=BA$")
         + st.card("x-ok", "ex", "לא נכון: דוגמה נגדית $P,Q$")
         + st.card("x-3", "plain", "ההפרש: $QP-PQ\\neq0$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חיבור וכפל בסקלר נעשים איבר-איבר, וחיבור רק לאותו סדר.", do=show("r-1")),
    P("מכפלה מוגדרת כשהמספרים הפנימיים שווים, והסדר שלה הוא החיצוניים.", do=show("r-2")),
    P("כל איבר במכפלה הוא שורה של השמאלית כפול עמודה של הימנית.", do=show("r-3")),
    P("והכפל אינו חילופי, אז פותחים סוגריים בלי להחליף סדר. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.col(dg.row(dg.mat("rp", Pm * Qm, size=44), "\\neq", dg.mat("rq", Qm * Pm, size=44), size=44, gap=20)),
   panel=st.card("r-1", "rule", "🔑 חיבור וסקלר: איבר-איבר")
         + st.card("r-2", "rule", "🔑 $(m\\times n)(n\\times p)=m\\times p$")
         + st.card("r-3", "rule", "🔑 איבר $(i,j)$: שורה $i$ כפול עמודה $j$")
         + st.card("r-4", "trap", "⚠️ $AB\\neq BA$ בדרך כלל"))

VIDEO = Video("M01", "matrix_inverse", "פעולות על מטריצות", [title, idea, ex1, ex2, exam, recap], bank={})
