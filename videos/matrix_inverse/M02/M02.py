# -*- coding: utf-8 -*-
"""M02 · שחלוף, עקבה ומטריצות סימטריות — video script (build: tools/video/vid.py M02).

Source: courses/matrix_inverse/C02.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
(a) for a square A, prove A+A^T is symmetric and A-A^T antisymmetric; (b) write A=(2 7;1 -1) as symmetric +
antisymmetric: (2 4;4 -1) + (0 3;-3 0).
No bank anchor: the bank's transpose/trace/symmetry parts are quiz items (24A-A-Q1c, 22A-B-Q3c) and 22B-A-Q1b is a
near-twin of the boss items 21A-A-Q1a/b (same equations with 5I instead of 3I), so they are avoided.
Avoided on purpose: every C02 quiz item (tr(AB) for (1 2;3 4),(2 0;1 1); the antisymmetric choice (0 2;-2 0) and its
distractors; the counterexample tr(AB) != tr(A)tr(B) of 24A-A-Q1c is never shown; 22A-B-Q3c's CD). The rule
(AB)^T = B^T A^T is taught as the lesson states it (the level goal), checked on new matrices.
Worked examples are new: T=(1 4 -2;0 3 5) -> T^T; (1 2;0 1),(3 0;1 1): (AB)^T = B^T A^T != A^T B^T;
M=(2 1;0 3), N=(1 0;4 -1): MN != NM but tr(MN) = tr(NM) = 3; symmetric (1 2 3;2 0 -1;3 -1 4), antisymmetric
(0 3 -1;-3 0 2;1 -2 0).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg

S = sp.Matrix
# ---------------------------------------------------------------- transpose
T = S([[1, 4, -2], [0, 3, 5]])
assert T.T == S([[1, 0], [4, 3], [-2, 5]]) and T.T.shape == (3, 2) and T.T.T == T

# ---------------------------------------------------------------- transpose of a product
Am, Bm = S([[1, 2], [0, 1]]), S([[3, 0], [1, 1]])
assert Am * Bm == S([[5, 2], [1, 1]])
assert (Am * Bm).T == S([[5, 1], [2, 1]]) == Bm.T * Am.T
assert Am.T * Bm.T == S([[3, 1], [6, 3]]) and Am.T * Bm.T != (Am * Bm).T

# ---------------------------------------------------------------- trace
Mm, Nm = S([[2, 1], [0, 3]]), S([[1, 0], [4, -1]])
assert Mm * Nm == S([[6, -1], [12, -3]]) and Nm * Mm == S([[2, 1], [8, 1]]) and Mm * Nm != Nm * Mm
assert (Mm * Nm).trace() == (Nm * Mm).trace() == 3

# ---------------------------------------------------------------- symmetric / antisymmetric
Sy = S([[1, 2, 3], [2, 0, -1], [3, -1, 4]])
K = S([[0, 3, -1], [-3, 0, 2], [1, -2, 0]])
assert Sy.T == Sy and K.T == -K and all(K[i, i] == 0 for i in range(3))

# ---------------------------------------------------------------- exam (original)
X = sp.Matrix(2, 2, sp.symbols("x0:4"))
assert (X + X.T).T == X + X.T and (X - X.T).T == -(X - X.T)
A = S([[2, 7], [1, -1]])
Ssym, Kant = (A + A.T) / 2, (A - A.T) / 2
assert Ssym == S([[2, 4], [4, -1]]) and Kant == S([[0, 3], [-3, 0]])
assert Ssym.T == Ssym and Kant.T == -Kant and Ssym + Kant == A
assert A + A.T == S([[4, 8], [8, -2]]) and A - A.T == S([[0, 6], [-6, 0]])

# ---------------------------------------------------------------- stage pieces
TR = dg.row(dg.mat("t", T, size=44, gap=30), ("t-arr", "\\xrightarrow{\\ T\\ }", "h"),
            dg.mat("tt", T.T, size=44, gap=30, hidden=True), size=44, gap=26)
PT = dg.col(dg.row("(AB)^T=", dg.mat("p1", (Am * Bm).T, size=40), size=40, gap=14, pfx="pa", hidden=True),
            dg.row("B^TA^T=", dg.mat("p2b", Bm.T, size=40), dg.mat("p2a", Am.T, size=40), "=",
                   dg.mat("p2", Bm.T * Am.T, size=40), size=40, gap=14, pfx="pb", hidden=True),
            dg.row("A^TB^T=", dg.mat("p3a", Am.T, size=40), dg.mat("p3b", Bm.T, size=40), "=",
                   dg.mat("p3", Am.T * Bm.T, size=40), size=40, gap=14, pfx="pc", hidden=True))
PTH = ('<div class="dg-row" dir="ltr" style="font-size:40px;gap:40px">'
       '<span class="dg-sym">$A=\\begin{pmatrix}1&2\\\\0&1\\end{pmatrix}$</span>'
       '<span class="dg-sym">$B=\\begin{pmatrix}3&0\\\\1&1\\end{pmatrix}$</span></div>')
TRC = dg.col(dg.row("MN=", dg.mat("mn", Mm * Nm, size=44), size=44, gap=14),
             dg.row("NM=", dg.mat("nm", Nm * Mm, size=44), size=44, gap=14))
TRH = ('<div class="dg-row" dir="ltr" style="font-size:40px;gap:40px">'
       '<span class="dg-sym">$M=\\begin{pmatrix}2&1\\\\0&3\\end{pmatrix}$</span>'
       '<span class="dg-sym">$N=\\begin{pmatrix}1&0\\\\4&-1\\end{pmatrix}$</span></div>')
SYM = dg.row(dg.mat("sy", Sy, size=44, gap=30), dg.mat("ka", K, size=44, gap=30, hidden=True), size=44, gap=80)
EX = dg.col('<div id="x-1" class="dg-big h" style="font-size:38px">$(A+A^T)^T=A^T+A=A+A^T$</div>'
            '<div id="x-2" class="dg-big h" style="font-size:38px">$(A-A^T)^T=A^T-A=-(A-A^T)$</div>',
            dg.row("A=", dg.mat("xa", A, size=40), "\\quad A^T=", dg.mat("xt", A.T, size=40), size=40, gap=12),
            dg.row(dg.mat("xs", Ssym, size=40), "+", dg.mat("xk", Kant, size=40), "=", dg.mat("xa2", A, size=40),
                   size=40, gap=14, pfx="xsum", hidden=True))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>(א) $A$ ריבועית. הוכיחו ש-$A+A^T$ סימטרית '
        'ו-$A-A^T$ אנטי-סימטרית. (ב) הציגו את $A=\\begin{pmatrix}2&7\\\\1&-1\\end{pmatrix}$ כסכום של סימטרית '
        'ואנטי-סימטרית.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את המשוחלפת של מטריצה, ואת העקבה."),
    P("נראה מה קורה לשחלוף של מכפלה, ונזהה מטריצות סימטריות ואנטי-סימטריות."),
    P("ובסוף נוכיח שכל מטריצה ריבועית מתפרקת לסכום של סימטרית ואנטי-סימטרית.", hold=0.4),
], stage='<div class="kicker">M02 · מטריצות ומטריצה הפיכה</div><h1>שחלוף, עקבה ומטריצות סימטריות</h1>'
         '<p>משוחלפת של מכפלה, עקבה, סימטרית ואנטי-סימטרית.</p>', layout="title")

idea = Scene("idea", "המשוחלפת", [
    P("המשוחלפת מתקבלת כשהופכים כל שורה לעמודה. הנה מטריצה עם שתי שורות ושלוש עמודות."),
    P("השורה הראשונה, אחת, ארבע, מינוס שתיים, הופכת לעמודה הראשונה.",
      do=show("t-row-0", "t-arr", "tt", "tt-col-0")),
    P("והשורה השנייה, אפס, שלוש, חמש, הופכת לעמודה השנייה. התוצאה מסדר שלוש על שתיים.",
      do=hide("t-row-0", "tt-col-0") + show("t-row-1", "tt-col-1", "i-1")),
    P("באיברים: האיבר בשורה אִי ועמודה גֵ'יי של המשוחלפת הוא האיבר בשורה גֵ'יי ועמודה אִי של המקורית.",
      do=hide("t-row-1", "tt-col-1") + show("t-c-0-2", "tt-c-2-0")),
    P("ומשחלפים פעמיים, חוזרים למקור. גם סכום וכפל בסקלר עוברים דרך השחלוף בלי בעיה.",
      do=hide("t-c-0-2", "tt-c-2-0") + show("i-2"), hold=0.4),
], stage=TR,
   panel=st.card("i-1", "rule", "🔑 $(A^T)_{ij}=a_{ji}$")
         + st.card("i-2", "plain", "$(A^T)^T=A$<br>$(A+B)^T=A^T+B^T$<br>$(cA)^T=cA^T$"))

prod_ = Scene("prodT", "שחלוף של מכפלה", [
    P("ועכשיו מכפלה. ניקח את שתי המטריצות האלה, ונחשב את המשוחלפת של המכפלה שלהן."),
    P("המכפלה אֵיי בִּי יוצאת חמש שתיים, אחת אחת. ולכן המשוחלפת שלה: חמש אחת, שתיים אחת.", do=show("pa")),
    P("ננסה לשחלף כל גורם, ולכפול באותו סדר: אֵיי טרנספוז כפול בִּי טרנספוז. יוצא שלוש אחת, שש שלוש. לא מתאים.",
      do=show("pc", "p-t")),
    P("ועכשיו בסדר הפוך: בִּי טרנספוז כפול אֵיי טרנספוז. יוצא בדיוק חמש אחת, שתיים אחת.", do=show("pb", "p-1")),
    P("זה הכלל: בשחלוף של מכפלה **הסדר מתהפך**.", do=show("p-2")),
    P("הסיבה: האיבר בשורה אִי ועמודה גֵ'יי של המשוחלפת הוא שורה גֵ'יי של אֵיי כפול עמודה אִי של בִּי.",
      do=hide("p-t")),
    P("וזו בדיוק שורה אִי של בִּי טרנספוז, כפול עמודה גֵ'יי של אֵיי טרנספוז.", hold=0.4),
], stage=dg.col(PTH, PT),
   panel=st.card("p-t", "trap", "⚠️ $A^TB^T\\neq(AB)^T$")
         + st.card("p-1", "ex", "$B^TA^T=(AB)^T$ ✓")
         + st.card("p-2", "rule", "🔑 $(AB)^T=B^TA^T$"))

trace = Scene("trace", "עקבה", [
    P("העקבה של מטריצה ריבועית היא סכום האיברים שעל האלכסון הראשי.", do=show("c-1")),
    P("ניקח שתי מטריצות, אֶם ואֶן. את אֶם כפול אֶן ואת אֶן כפול אֶם כבר חישבנו כאן. הן שונות זו מזו."),
    P("העקבה של אֶם אֶן: שש ועוד מינוס שלוש, כלומר שלוש.", do=show("mn-c-0-0", "mn-c-1-1")),
    P("והעקבה של אֶן אֶם: שתיים ועוד אחת, כלומר גם שלוש.",
      do=hide("mn-c-0-0", "mn-c-1-1") + show("nm-c-0-0", "nm-c-1-1", "c-2")),
    P("זה לא מקרה: תמיד העקבה של אֵיי בִּי שווה לעקבה של בִּי אֵיי, גם כשהמכפלות עצמן שונות.",
      do=hide("nm-c-0-0", "nm-c-1-1") + show("c-3")),
    P("עוד כללים: העקבה של סכום היא סכום העקבות, וקבוע יוצא החוצה. ושחלוף לא משנה את האלכסון.",
      do=show("c-4"), hold=0.4),
], stage=dg.col(TRH, TRC),
   panel=st.card("c-1", "rule", "🔑 $\\mathrm{tr}(A)=a_{11}+a_{22}+\\dots+a_{nn}$")
         + st.card("c-2", "ex", "$\\mathrm{tr}(MN)=\\mathrm{tr}(NM)=3$, אף ש-$MN\\neq NM$")
         + st.card("c-3", "rule", "🔑 $\\mathrm{tr}(AB)=\\mathrm{tr}(BA)$")
         + st.card("c-4", "plain", "$\\mathrm{tr}(A+B)=\\mathrm{tr}(A)+\\mathrm{tr}(B),\\ \\ \\mathrm{tr}(A^T)=\\mathrm{tr}(A)$"))

sym = Scene("sym", "סימטרית ואנטי-סימטרית", [
    P("מטריצה היא **סימטרית** אם היא שווה למשוחלפת שלה. כלומר, היא מראה סביב האלכסון.", do=show("s-1")),
    P("כאן מעל האלכסון שתיים, שלוש ומינוס אחת, ומתחתיו אותם מספרים בדיוק, בתמונת מראה.",
      do=show("sy-c-0-1", "sy-c-1-0", "sy-c-0-2", "sy-c-2-0")),
    P("ומטריצה היא **אנטי-סימטרית** אם המשוחלפת שלה שווה למינוס המטריצה.",
      do=hide("sy-c-0-1", "sy-c-1-0", "sy-c-0-2", "sy-c-2-0") + show("ka", "s-2")),
    P("כל איבר מתחת לאלכסון הוא מינוס האיבר המתאים מעליו: שלוש מול מינוס שלוש.",
      do=show("ka-c-0-1", "ka-c-1-0")),
    P("ועל האלכסון? איבר האלכסון שווה למינוס עצמו, ולכן הוא חייב להיות אפס.",
      do=hide("ka-c-0-1", "ka-c-1-0") + show("ka-c-0-0", "ka-c-1-1", "ka-c-2-2", "s-3")),
    P("אז מטריצה עם איבר שונה מאפס על האלכסון אף פעם אינה אנטי-סימטרית.", hold=0.4),
], stage=SYM,
   panel=st.card("s-1", "rule", "🔑 סימטרית: $A^T=A$")
         + st.card("s-2", "rule", "🔑 אנטי-סימטרית: $A^T=-A$")
         + st.card("s-3", "trap", "⚠️ באנטי-סימטרית: $a_{ii}=-a_{ii}$, ולכן האלכסון אפס"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן, בשני סעיפים. בסעיף הראשון מוכיחים בעזרת כללי השחלוף בלבד."),
    P("משחלפים את $A+A^T$: יוצא $A^T$ ועוד המשוחלפת של $A^T$, כלומר $A^T+A$.",
      say="משחלפים את אֵיי ועוד אֵיי טרנספוז: יוצא אֵיי טרנספוז ועוד המשוחלפת שלו, כלומר אֵיי טרנספוז ועוד אֵיי.",
      do=show("x-1")),
    P("וזו אותה מטריצה, כי חיבור מטריצות כן חילופי. לכן היא סימטרית.", do=show("x-s")),
    P("משחלפים את $A-A^T$: יוצא $A^T-A$, שזה בדיוק מינוס $A-A^T$. לכן היא אנטי-סימטרית.",
      say="משחלפים את אֵיי פחות אֵיי טרנספוז: יוצא אֵיי טרנספוז פחות אֵיי, שזה בדיוק מינוס המטריצה. לכן היא אנטי-סימטרית.",
      do=show("x-2")),
    P("ומכאן הפירוק: $A$ שווה לחצי של הסכום, ועוד חצי של ההפרש.",
      say="ומכאן הפירוק: אֵיי שווה לחצי של הסכום, ועוד חצי של ההפרש.", do=show("x-3")),
    P("בסעיף השני: כותבים את אֵיי ואת המשוחלפת שלה, שבע ואחת מחליפים מקום.", do=show("xa-c-0-1", "xt-c-0-1")),
    P("החלק הסימטרי: האלכסון נשאר שתיים ומינוס אחת, ומחוץ לו הממוצע של שבע ואחת, כלומר ארבע.",
      do=hide("xa-c-0-1", "xt-c-0-1") + show("xsum", "xs-c-0-1", "xs-c-1-0")),
    P("החלק האנטי-סימטרי: אפסים על האלכסון, ומחוץ לו חצי של שבע פחות אחת, כלומר שלוש ומינוס שלוש.",
      do=hide("xs-c-0-1", "xs-c-1-0") + show("xk-c-0-1", "xk-c-1-0")),
    P("והמלכודת: לשכוח את החצי. בלי החצי, הסכום יוצא פעמיים אֵיי, ולא אֵיי.", do=show("x-t")),
    P("בדיקה: ארבע ועוד שלוש זה שבע, וארבע פחות שלוש זה אחת. קיבלנו בחזרה את אֵיי.",
      do=hide("xk-c-0-1", "xk-c-1-0") + show("xa2-c-0-1", "xa2-c-1-0"), hold=0.5),
], stage=EX,
   panel=STEM
         + st.card("x-s", "plain", "✓ $A+A^T$ סימטרית, $A-A^T$ אנטי-סימטרית")
         + st.card("x-3", "rule", "🔑 $A=\\frac12(A+A^T)+\\frac12(A-A^T)$")
         + st.card("x-t", "trap", "⚠️ בלי $\\frac12$ מקבלים $2A$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: המשוחלפת הופכת שורות לעמודות, ובמכפלה הסדר מתהפך.", do=show("r-1")),
    P("העקבה היא סכום האלכסון, והעקבה של אֵיי בִּי שווה לעקבה של בִּי אֵיי.", do=show("r-2")),
    P("סימטרית שווה למשוחלפת שלה, ואנטי-סימטרית שווה למינוס המשוחלפת, עם אפסים על האלכסון.", do=show("r-3")),
    P("ושאלת \"סימטרית או לא\" פותרים בשחלוף של הביטוי. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.row(dg.mat("rs", Ssym, size=46), "+", dg.mat("rk", Kant, size=46), size=46, gap=20),
   panel=st.card("r-1", "rule", "🔑 $(AB)^T=B^TA^T$")
         + st.card("r-2", "rule", "🔑 $\\mathrm{tr}(AB)=\\mathrm{tr}(BA)$")
         + st.card("r-3", "rule", "🔑 $A^T=A$ או $A^T=-A$")
         + st.card("r-4", "plain", "משחלפים את הביטוי ומשווים"))

VIDEO = Video("M02", "matrix_inverse", "שחלוף, עקבה ומטריצות סימטריות", [title, idea, prod_, trace, sym, exam, recap],
              bank={})
