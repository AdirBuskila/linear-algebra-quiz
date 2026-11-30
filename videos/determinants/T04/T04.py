# -*- coding: utf-8 -*-
"""T04 · תכונות: מכפלה, שחלוף והפכית — video script (build: tools/video/vid.py T04).

Source: courses/determinants/C04.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
A, B real 3x3 with AB^2 = -2I and det B = 2. (a) det A: det A * (det B)^2 = det(-2I) = (-2)^3 = -8, so det A = -2
(the trap: det(-2I) = -2 gives -1/2). (b) det(2A^{-1}B^T) = 2^3 * (1/det A) * det B = 8 * (-1/2) * 2 = -8.
No bank anchor: every determinants item of the bank is a guided quiz/boss item or a twin of one (see T01); the C04
quiz holds 19A-A-Q5d and 22A-B-Q1b/c/d, so the exam here uses another equation, order and numbers.
Avoided on purpose: every C01..C08 quiz item (det(A^2B^{-1}) with 2, -1; det(A+B) for 2x2 with det 1, so the sum is
never discussed; the lesson's det(2A^{-1}B^TA^2)). Worked examples are new: P = (2 1;1 3), Q = (1 -1;2 0), PQ =
(4 -2;7 -1): 10 = 5*2; det A = -2, det B = 3 (3x3): det(3A^TB^{-1}A^2) = 27*(-2)*(1/3)*4 = -72.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg

S = sp.Matrix
R_ = sp.Rational
# ---------------------------------------------------------------- multiplicativity on a 2x2
Pm, Qm = S([[2, 1], [1, 3]]), S([[1, -1], [2, 0]])
assert Pm.det() == 5 and Qm.det() == 2 and Pm * Qm == S([[4, -2], [7, -1]]) and (Pm * Qm).det() == 10 == 5 * 2
assert (Pm.inv()).det() == R_(1, 5) and Pm.T.det() == 5

# ---------------------------------------------------------------- a product expression (generic 3x3 with given dets)
dA, dB, n = -2, 3, 3
assert R_(3) ** n * dA * R_(1, dB) * dA**2 == -72
Ag = S([[-2, 0, 0], [0, 1, 0], [0, 0, 1]])                 # a concrete check: det -2 and det 3
Bg = S([[3, 1, 0], [0, 1, 2], [0, 0, 1]])
assert Ag.det() == dA and Bg.det() == dB and (3 * Ag.T * Bg.inv() * Ag**2).det() == -72

# ---------------------------------------------------------------- exam (original): AB^2 = -2I, det B = 2, 3x3
detI = (-2 * sp.eye(3)).det()
assert detI == -8
x = sp.Symbol("x")
dAx = sp.solve(sp.Eq(x * 2**2, detI), x)
assert dAx == [-2]
assert R_(2) ** 3 * R_(1, -2) * 2 == -8
B2 = S([[1, 0, 0], [0, 1, 0], [0, 0, 2]])                  # an instance: det B = 2, A = -2 B^{-2}
A2 = -2 * (B2**2).inv()
assert B2.det() == 2 and A2 * B2**2 == -2 * sp.eye(3) and A2.det() == -2 and (2 * A2.inv() * B2.T).det() == -8

# ---------------------------------------------------------------- stage pieces
MUL = dg.col(dg.row(dg.mat("p", Pm, size=44), dg.mat("q", Qm, size=44), "=", dg.mat("pq", Pm * Qm, size=44), size=44,
                    gap=14),
             dg.row(("m1", "\\det P=5,\\quad \\det Q=2", "h"), size=40),
             dg.row(("m2", "\\det(PQ)=-4+14=10=5\\cdot2", "h"), size=40),
             dg.row(("m3", "\\det A\\cdot\\det(A^{-1})=\\det I=1", "h"), size=40))
EXP = dg.col(dg.row("\\det\\left(3A^TB^{-1}A^2\\right)", size=46),
             dg.row(("x1", "=3^3", "h"), ("x2", "\\cdot(-2)", "h"), ("x3", "\\cdot\\frac13", "h"), ("x4", "\\cdot(-2)^2", "h"),
                    size=46, gap=8),
             dg.row(("x5", "=27\\cdot(-2)\\cdot\\frac13\\cdot4=-72", "h"), size=44))
EXM = dg.col(dg.row(("y0", "\\det(AB^2)=\\det(-2I)", "h"), size=44),
             dg.row(("y1", "\\det A\\cdot(\\det B)^2", "h"), ("y2", "=(-2)^3=-8", "h"), size=44, gap=10),
             dg.row(("y3", "4\\det A=-8\\ \\Rightarrow\\ \\det A=-2", "h"), size=44),
             dg.row(("y4", "\\det(2A^{-1}B^T)=2^3\\cdot\\frac{1}{-2}\\cdot2=-8", "h"), size=42))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$A,B$ מטריצות ממשיות מסדר $3\\times3$ המקיימות '
        '$AB^2=-2I$, ו-$\\det B=2$. (א) חשבו את $\\det A$. (ב) חשבו את $\\det\\left(2A^{-1}B^T\\right)$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את התכונות שהופכות חישוב של דטרמיננטה לכמעט מיידי."),
    P("דטרמיננטה של מכפלה, של משוחלפת, של הפכית ושל כפל בסקלר."),
    P("ובסוף נפתור שאלה בסגנון מבחן, שבה נתונה משוואה במטריצות בלי אף מספר בתוכן.", hold=0.4),
], stage='<div class="kicker">T04 · דטרמיננטות</div><h1>תכונות: מכפלה, שחלוף והפכית</h1>'
         '<p>מפרקים לגורמים וכופלים.</p>', layout="title")

idea = Scene("idea", "דטרמיננטה של מכפלה", [
    P("התכונה החשובה ביותר: הדטרמיננטה של מכפלה היא מכפלת הדטרמיננטות.", do=show("i-1")),
    P("נבדוק על דוגמה. לפִּי יש דטרמיננטה חמש: שש פחות אחת. ולקְיוּ יש שתיים: אפס פחות מינוס שתיים.",
      do=show("m1")),
    P("המכפלה פִּי קְיוּ היא ארבע ומינוס שתיים, שבע ומינוס אחת. הדטרמיננטה שלה: מינוס ארבע ועוד ארבע עשרה, עשר.",
      do=show("m2")),
    P("ואכן עשר שווה חמש כפול שתיים. מכאן גם שדטרמיננטה של חזקה היא חזקה של הדטרמיננטה.", do=show("i-2")),
    P("עכשיו ההפכית. אֵיי כפול ההפכית שלה זו מטריצת היחידה, שהדטרמיננטה שלה אחת.", do=show("m3")),
    P("לכן הדטרמיננטה של ההפכית היא אחת חלקי הדטרמיננטה של אֵיי.", do=show("i-3")),
    P("וזה גם מסביר למה מטריצה הפיכה בדיוק כשהדטרמיננטה שלה שונה מאפס: אי אפשר לחלק באפס.",
      do=show("i-4")),
    P("ועוד שתי תכונות מהרמות הקודמות: שחלוף לא משנה את הדטרמיננטה, וסקלר יוצא בחזקת אֶן.",
      do=show("i-5"), hold=0.4),
], stage=MUL,
   panel=st.card("i-1", "rule", "🔑 $\\det(AB)=\\det A\\cdot\\det B$")
         + st.card("i-2", "rule", "🔑 $\\det(A^k)=(\\det A)^k$")
         + st.card("i-3", "rule", "🔑 $\\det(A^{-1})=\\frac{1}{\\det A}$")
         + st.card("i-4", "rule", "🔑 $A$ הפיכה $\\iff\\det A\\neq0$")
         + st.card("i-5", "rule", "🔑 $\\det(A^T)=\\det A,\\ \\det(cA)=c^n\\det A$"))

ex1 = Scene("ex1", "מפרקים לגורמים", [
    P("דוגמה. אֵיי ובִּי מסדר שלוש על שלוש. הדטרמיננטה של אֵיי היא מינוס שתיים, ושל בִּי שלוש.", do=show("e-0")),
    P("רוצים את הדטרמיננטה של שלוש, כפול אֵיי טרנספוז, כפול בִּי בחזקת מינוס אחת, כפול אֵיי בריבוע."),
    P("קודם הסקלר. המטריצות מסדר שלוש, ולכן שלוש יוצא בחזקת שלוש, כלומר עשרים ושבע.",
      do=show("x1", "e-1")),
    P("אֵיי טרנספוז: אותה דטרמיננטה כמו אֵיי, מינוס שתיים.", do=show("x2")),
    P("בִּי בחזקת מינוס אחת: אחת חלקי שלוש.", do=show("x3")),
    P("ואֵיי בריבוע: מינוס שתיים בריבוע, כלומר ארבע.", do=show("x4")),
    P("כופלים: עשרים ושבע כפול מינוס שתיים, כפול אחת חלקי שלוש, כפול ארבע. יוצא מינוס שבעים ושתיים.",
      do=show("x5", "e-2")),
    P("שימו לב שאת סדר הגורמים במכפלה לא היה צריך לשנות: מכפילים מספרים, והסדר לא משנה.", hold=0.4),
], stage=EXP,
   panel=st.card("e-0", "plain", "$\\det A=-2,\\ \\det B=3$, מסדר $3$")
         + st.card("e-1", "trap", "⚠️ הסקלר יוצא בחזקת $n$: $3^3$")
         + st.card("e-2", "ex", "$-72$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: $A,B$ מסדר שלוש, $AB^2=-2I$, ו-$\\det B=2$.",
      say="שאלה בסגנון מבחן: אֵיי ובִּי מסדר שלוש. אֵיי כפול בִּי בריבוע שווה למינוס שתיים כפול אַיי, והדטרמיננטה של בִּי היא שתיים."),
    P("השיטה: מפעילים דטרמיננטה על שני האגפים, והמשוואה במטריצות הופכת למשוואה במספרים.",
      do=show("y0", "k-1")),
    P("באגף שמאל: הדטרמיננטה של אֵיי, כפול הדטרמיננטה של בִּי בריבוע.", do=show("y1")),
    P("באגף ימין המלכודת: מינוס שתיים כפול אַיי היא מטריצה מסדר שלוש, ולכן הדטרמיננטה שלה מינוס שתיים בשלישית.",
      do=show("y2", "k-t")),
    P("כלומר מינוס שמונה, ולא מינוס שתיים. אז ארבע כפול הדטרמיננטה של אֵיי שווה מינוס שמונה.", do=show("y3")),
    P("ולכן הדטרמיננטה של אֵיי היא מינוס שתיים. בפרט היא שונה מאפס, ולכן אֵיי הפיכה.", do=show("k-ok")),
    P("סעיף ב: שתיים כפול ההפכית של אֵיי, כפול בִּי טרנספוז. הסקלר יוצא כשתיים בשלישית, שמונה.",
      do=show("y4")),
    P("ההפכית נותנת אחת חלקי מינוס שתיים, והשחלוף משאיר את השתיים של בִּי. שמונה כפול מינוס חצי כפול שתיים: מינוס שמונה.",
      do=show("k-2"), hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("k-1", "rule", "🔑 $\\det$ על שני האגפים")
         + st.card("k-t", "trap", "⚠️ $\\det(-2I)=(-2)^3$, לא $-2$")
         + st.card("k-ok", "ex", "(א) $\\det A=-2$")
         + st.card("k-2", "ex", "(ב) $-8$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הדטרמיננטה של מכפלה היא מכפלת הדטרמיננטות, ולכן גם של חזקה.", do=show("r-1")),
    P("דטרמיננטה של משוחלפת לא משתנה, ושל הפכית היא אחת חלקי הדטרמיננטה.", do=show("r-2")),
    P("מטריצה הפיכה בדיוק כשהדטרמיננטה שלה שונה מאפס.", do=show("r-3")),
    P("וסקלר יוצא בחזקת הסדר, גם באגף של מטריצת היחידה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.col(dg.row("\\det(AB)=\\det A\\cdot\\det B", size=52)),
   panel=st.card("r-1", "rule", "🔑 $\\det(AB)=\\det A\\det B$")
         + st.card("r-2", "rule", "🔑 $\\det(A^T)=\\det A,\\ \\det(A^{-1})=\\frac1{\\det A}$")
         + st.card("r-3", "rule", "🔑 הפיכה $\\iff\\det\\neq0$")
         + st.card("r-4", "trap", "⚠️ $\\det(cI)=c^n$"))

VIDEO = Video("T04", "determinants", "תכונות: מכפלה, שחלוף והפכית", [title, idea, ex1, exam, recap], bank={})
