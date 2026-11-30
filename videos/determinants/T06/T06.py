# -*- coding: utf-8 -*-
"""T06 · המטריצה המצורפת וההפכית — video script (build: tools/video/vid.py T06).

Source: courses/determinants/C06.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
A = (1 a 0; 0 1 a; a 0 1). (a) det A = 1 + a^3 = (a+1)(a^2-a+1), and a^2-a+1 has no real root, so A is invertible
iff a != -1. (b) cofactors C = (1 a^2 -a; -a 1 a^2; a^2 -a 1), adj A = C^T = (1 -a a^2; a^2 1 -a; -a a^2 1),
A^{-1} = adj A / (1 + a^3) (checked: A * adj A = (1+a^3) I). The trap: forgetting the transpose.
No bank anchor: the bank's inverse-with-parameter part is the boss item 22A-B-Q3a (and 22A-B-Q3b shares its matrix);
the plain inverses (22B-A-Q3a, 23B-B-Q3a ...) belong to the matrix_inverse course.
Avoided on purpose: every C01..C08 quiz item (adj(4 1;2 3), the (2,2) entry for (2 1 0;1 1 0;0 0 1), "which entry
sits at (1,3) of adj", det(adj A) with det 3 — the formula (det A)^{n-1} is never shown). Worked examples are new:
adj(2 3;1 4) = (4 -3;-1 2), det 5; B = (1 0 2; 2 1 0; 0 1 1), det 5, its cofactor matrix, adj, inverse, and the
single entry (B^{-1})_{23} = C_32 / 5 = 4/5.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg
import w_determinants as wd

S = sp.Matrix
R_ = sp.Rational
a = sp.Symbol("a")
# ---------------------------------------------------------------- 2x2
T2 = S([[2, 3], [1, 4]])
assert T2.det() == 5 and T2.adjugate() == S([[4, -3], [-1, 2]]) and T2.inv() == T2.adjugate() / 5

# ---------------------------------------------------------------- 3x3: cofactors, adj, inverse
B = S([[1, 0, 2], [2, 1, 0], [0, 1, 1]])
CB = S(3, 3, lambda i, j: wd.cof(B, i, j))
assert CB == S([[1, -2, 2], [2, 1, -1], [-2, 4, 1]]) == B.cofactor_matrix()
assert wd.minor(B, 0, 0) == 1 and wd.minor(B, 0, 1) == 2 and wd.minor(B, 0, 2) == 2
assert wd.sub(B, 1, 0) == S([[0, 2], [1, 1]]) and wd.minor(B, 1, 0) == -2 and wd.cof(B, 1, 0) == 2
assert B.det() == 5 == 1 * 1 + 0 * (-2) + 2 * 2             # first row times its cofactors
adjB = CB.T
assert adjB == B.adjugate() and B * adjB == 5 * sp.eye(3) and B.inv() == adjB / 5
assert wd.sub(B, 2, 1) == S([[1, 2], [2, 0]]) and wd.cof(B, 2, 1) == 4 and B.inv()[1, 2] == R_(4, 5)

# ---------------------------------------------------------------- exam (original)
A = S([[1, a, 0], [0, 1, a], [a, 0, 1]])
assert sp.expand(A.det() - (1 + a**3)) == 0 and sp.factor(A.det()) == (a + 1) * (a**2 - a + 1)
assert sp.discriminant(a**2 - a + 1, a) == -3 and [s for s in sp.solve(A.det(), a) if s.is_real] == [-1]
CA = S(3, 3, lambda i, j: wd.cof(A, i, j))
assert CA == S([[1, a**2, -a], [-a, 1, a**2], [a**2, -a, 1]])
adjA = CA.T
assert adjA == S([[1, -a, a**2], [a**2, 1, -a], [-a, a**2, 1]]) and adjA == A.adjugate()
assert (A * adjA).applyfunc(sp.expand) == (1 + a**3) * sp.eye(3)
assert (A * CA).applyfunc(sp.expand) != (1 + a**3) * sp.eye(3)       # without the transpose it fails
assert A.subs(a, 2).inv() == adjA.subs(a, 2) / 9

# ---------------------------------------------------------------- stage pieces
TWO = dg.col(dg.row("\\mathrm{adj}", dg.mat("t", T2, size=44), "=", dg.mat("ta", T2.adjugate(), size=44, reveal=True),
                    size=44, gap=14),
             dg.row(("t1", "T^{-1}=\\frac15", "h"), dg.mat("ti", T2.adjugate(), size=44, hidden=True), size=44, gap=10))
COF = dg.col(dg.row("B=", dg.mat("b", B, size=42), ("cc", "C=", "h"), dg.mat("c", CB, size=42, reveal=True), size=42,
                    gap=16),
             dg.row(("c1", "C_{21}=-\\det\\begin{pmatrix}0&2\\\\1&1\\end{pmatrix}=-(0-2)=2", "h"), size=38),
             dg.row(("c2", "\\mathrm{adj}\\,B=C^T=", "h"), dg.mat("ad", adjB, size=42, hidden=True),
                    ("c3", "\\quad B^{-1}=\\frac15\\,\\mathrm{adj}\\,B", "h"), size=42, gap=12),
             dg.row(("c4", "(B^{-1})_{23}=\\frac{C_{32}}{\\det B}=\\frac45", "h"), size=40))
EXM = dg.col(dg.row(("q0", "\\det A=1\\cdot1-a\\cdot(0-a^2)+0=1+a^3", "h"), size=38),
             dg.row(("q1", "C=", "h"), dg.mat("qc", CA, size=38, hidden=True), ("q2", "\\Rightarrow\\ \\mathrm{adj}\\,A=", "h"),
                    dg.mat("qa", adjA, size=38, hidden=True), size=38, gap=10),
             dg.row(("q3", "A^{-1}=\\frac{1}{1+a^3}\\,\\mathrm{adj}\\,A,\\quad a\\neq-1", "h"), size=38))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$A=\\begin{pmatrix}1&a&0\\\\0&1&a\\\\a&0&1\\end{pmatrix}$, '
        '$a\\in\\mathbb{R}$. (א) עבור אילו ערכי $a$ המטריצה הפיכה? (ב) מצאו את $A^{-1}$ בעזרת המטריצה המצורפת.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבנה את המטריצה המצורפת מהמשלימים האלגבריים."),
    P("נראה איך היא נותנת את ההפכית בנוסחה אחת, ואיך מוצאים איבר בודד של ההפכית."),
    P("ובסוף נמצא הפכית של מטריצה עם פרמטר, בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T06 · דטרמיננטות</div><h1>המטריצה המצורפת וההפכית</h1>'
         '<p>משלימים, שחלוף, וחלוקה בדטרמיננטה.</p>', layout="title")

idea = Scene("idea", "המצורפת של 2×2", [
    P("ניקח את כל המשלימים האלגבריים של מטריצה ונסדר אותם בטבלה. זו מטריצת המשלימים."),
    P("המטריצה המצורפת היא המשוחלפת שלה. מסמנים אותה אֵיי דִּי גֵ'יי.", do=show("i-1")),
    P("והעובדה המרכזית: אֵיי כפול המצורפת שווה לדטרמיננטה של אֵיי, כפול מטריצת היחידה.", do=show("i-2")),
    P("לכן כשהדטרמיננטה שונה מאפס, ההפכית היא המצורפת חלקי הדטרמיננטה.", do=show("i-3")),
    P("עבור שתיים על שתיים זה קיצור מוכר: מחליפים את איברי האלכסון, ומשנים סימן לשני האחרים.",
      do=show("ta-v-0-0", "ta-v-1-1")),
    P("כאן: ארבע ושתיים מתחלפים, ושלוש ואחת מקבלים מינוס.", do=show("ta-v-0-1", "ta-v-1-0")),
    P("הדטרמיננטה היא שמונה פחות שלוש, כלומר חמש. לכן ההפכית היא חמישית כפול המצורפת.",
      do=show("t1", "ti"), hold=0.4),
], stage=TWO,
   panel=st.card("i-1", "rule", "🔑 $\\mathrm{adj}(A)=C^T$")
         + st.card("i-2", "rule", "🔑 $A\\cdot\\mathrm{adj}(A)=\\det A\\cdot I$")
         + st.card("i-3", "rule", "🔑 $A^{-1}=\\frac{1}{\\det A}\\mathrm{adj}(A)$"))

ex1 = Scene("ex1", "מצורפת של 3×3", [
    P("עכשיו שלוש על שלוש. צריך תשעה משלימים, כל אחד דטרמיננטה שתיים על שתיים עם סימן.", do=show("cc")),
    P("השורה הראשונה: מוחקים שורה ועמודה. יוצאים המינורים אחת, שתיים ושתיים, ועם הסימנים: אחת, מינוס שתיים, שתיים.",
      do=show("b-row-0", "c-v-0-0", "c-v-0-1", "c-v-0-2")),
    P("עוד דוגמה: המשלים בשורה השנייה ובעמודה הראשונה. מוחקים אותן, ונשארים אפס ושתיים, אחת ואחת.",
      do=hide("b-row-0") + show("b-row-1", "b-col-0")),
    P("המינור הוא מינוס שתיים, והסימן במקום הזה מינוס. לכן המשלים הוא שתיים.",
      do=show("c1", "c-v-1-0")),
    P("כך ממלאים את כל המטריצה.", do=hide("b-row-1", "b-col-0")
      + show(*[f"c-v-{i}-{j}" for i in range(3) for j in range(3)])),
    P("בדיקה טובה: השורה הראשונה של בִּי כפול המשלימים שלה. אחת ועוד אפס ועוד ארבע, חמש. זו הדטרמיננטה.",
      do=show("e-1")),
    P("עכשיו משחלפים: השורות של מטריצת המשלימים הופכות לעמודות של המצורפת.", do=show("c2", "ad", "e-t")),
    P("וההפכית היא חמישית כפול המצורפת.", do=show("c3")),
    P("ואם צריך רק איבר אחד של ההפכית? במקום שתיים שלוש עומד המשלים של המקום שלוש שתיים, חלקי הדטרמיננטה.",
      do=show("c4", "e-2")),
    P("המשלים הזה הוא ארבע, ולכן האיבר הוא ארבע חמישיות. שימו לב להיפוך האינדקסים.", hold=0.4),
], stage=COF,
   panel=st.card("e-1", "ex", "$\\det B=1\\cdot1+0+2\\cdot2=5$")
         + st.card("e-t", "trap", "⚠️ לא לשכוח לשחלף")
         + st.card("e-2", "rule", "🔑 $(B^{-1})_{ij}=\\frac{C_{ji}}{\\det B}$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: עבור אילו ערכי אֵיי המטריצה הפיכה, ומהי ההפכית שלה?"),
    P("קודם הדטרמיננטה, לפי השורה הראשונה: אחת כפול אחת, פחות אֵיי כפול מינוס אֵיי בריבוע. יוצא אחת ועוד אֵיי בשלישית.",
      do=show("q0")),
    P("אחת ועוד אֵיי בשלישית מתפרק לאֵיי ועוד אחת, כפול אֵיי בריבוע פחות אֵיי ועוד אחת.", do=show("k-1")),
    P("לגורם השני אין שורשים ממשיים, כי הדיסקרימיננטה שלו שלילית. לכן המטריצה הפיכה לכל אֵיי חוץ ממינוס אחת.",
      do=show("k-ok")),
    P("עכשיו תשעת המשלימים. למשל במקום אחת שתיים: מוחקים, נשארים אפס ואֵיי, אֵיי ואחת. המינור מינוס אֵיי בריבוע, והסימן מינוס.",
      do=show("q1", "qc")),
    P("כך יוצאת מטריצת המשלימים. בכל שורה יש אחת, אֵיי בריבוע ומינוס אֵיי, במקומות מתחלפים."),
    P("ועכשיו לא לשכוח לשחלף. המצורפת היא המשוחלפת של המטריצה הזאת.", do=show("q2", "qa", "k-t")),
    P("וההפכית: המצורפת חלקי אחת ועוד אֵיי בשלישית, לכל אֵיי שונה ממינוס אחת.", do=show("q3", "k-2")),
    P("בדיקה: כשאֵיי שווה אפס יוצאת מטריצת היחידה, כמו שצריך. ובלי השחלוף, המכפלה בבדיקה לא נותנת את היחידה.",
      hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("k-1", "plain", "$1+a^3=(a+1)(a^2-a+1)$")
         + st.card("k-ok", "ex", "(א) הפיכה $\\iff a\\neq-1$")
         + st.card("k-t", "trap", "⚠️ $\\mathrm{adj}\\,A=C^T$, לא $C$")
         + st.card("k-2", "ex", "(ב) $A^{-1}=\\frac{1}{1+a^3}\\mathrm{adj}\\,A$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מטריצת המשלימים מכילה את כל המשלימים האלגבריים, עם הסימנים של לוח השחמט.", do=show("r-1")),
    P("המצורפת היא המשוחלפת שלה, ואֵיי כפול המצורפת שווה לדטרמיננטה כפול היחידה.", do=show("r-2")),
    P("לכן ההפכית היא המצורפת חלקי הדטרמיננטה, וזה עובד גם עם פרמטר.", do=show("r-3")),
    P("ואיבר בודד של ההפכית: המשלים עם האינדקסים ההפוכים, חלקי הדטרמיננטה. נתראה ברמה הבאה.",
      do=show("r-4"), hold=0.6),
], stage=dg.col(dg.row("A^{-1}=\\frac{1}{\\det A}\\,\\mathrm{adj}(A)", size=54)),
   panel=st.card("r-1", "rule", "🔑 $C_{ij}=(-1)^{i+j}M_{ij}$")
         + st.card("r-2", "rule", "🔑 $\\mathrm{adj}(A)=C^T$")
         + st.card("r-3", "rule", "🔑 $A^{-1}=\\frac{1}{\\det A}\\mathrm{adj}(A)$")
         + st.card("r-4", "trap", "⚠️ $(A^{-1})_{ij}=\\frac{C_{ji}}{\\det A}$"))

VIDEO = Video("T06", "determinants", "המטריצה המצורפת וההפכית", [title, idea, ex1, exam, recap], bank={})
