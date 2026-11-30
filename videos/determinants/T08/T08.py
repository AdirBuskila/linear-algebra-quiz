# -*- coding: utf-8 -*-
"""T08 · בוס: שאלות מבחן — video script (build: tools/video/vid.py T08). Boss walkthrough of 3 exam-style questions.

Source: courses/determinants/C08.js (boss: lesson strategy). The bank has no fresh determinants part: every one is a
guided-quiz/boss item (21A-A-Q3a, 22A-B-Q3a, 22A-B-Q2d, 22B-A-Q2d, 21A-A-Q1c, 25B-A-Q6c, the C04/C05/C07 bank ids) or
a twin of one (21A-A-Q1d, 22B-A-Q1c/d, 25B-A-Q6a). So all three are ORIGINAL questions "בסגנון מבחן" (bank={}),
one per strategy of the boss lesson:
  Q1  A = (a 1 1; 1 a 1; 1 1 a), a real. R1 -> R1+R2+R3 = (a+2)(1 1 1), then R2-R1, R3-R1: det = (a+2)(a-1)^2,
      invertible iff a != 1, -2. For a = 0: det = 2, (A^{-1})_{13} = C_31 / 2 = 1/2.
  Q2  A = (z 2; -i z), z complex: det = z^2 + 2i; z^2 = -2i with z = x+iy: x^2-y^2 = 0, 2xy = -2, so z = 1-i or
      z = -1+i; invertible for every other z.
  Q3  A real 3x3 invertible with A^2 = 4A^{-1}: A^3 = 4I, (det A)^3 = 64, det A = 4 (a real cube root is unique,
      unlike a square root); det(2A^{-1}A^T) = 8 * (1/4) * 4 = 8.
Avoided on purpose: the boss items above and every C01..C07 quiz item; no 2A^2 = cI equation (21A-A-Q1c's context).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg
import w_matrix_inverse as mi
import w_determinants as wd

S = sp.Matrix
R_ = sp.Rational
a, z, t = sp.symbols("a z t")
xr, yr = sp.symbols("x y", real=True)
# ---------------------------------------------------------------- Q1
A = S([[a, 1, 1], [1, a, 1], [1, 1, a]])
A1 = mi.apply(mi.apply(A, ("add", 0, 1, 1)), ("add", 0, 1, 2))
assert A1.row(0) == (a + 2) * S([[1, 1, 1]]) and sp.expand(A1.det() - A.det()) == 0
U = S([[1, 1, 1], [1, a, 1], [1, 1, a]])
U1 = mi.apply(mi.apply(U, ("add", 1, -1, 0)), ("add", 2, -1, 0))
assert U1 == S([[1, 1, 1], [0, a - 1, 0], [0, 0, a - 1]]) and sp.expand(U.det() - (a - 1)**2) == 0
assert sp.factor(A.det()) == (a - 1)**2 * (a + 2) and set(sp.solve(A.det(), a)) == {1, -2}
A0 = A.subs(a, 0)
assert A0.det() == 2 and wd.sub(A0, 2, 0) == S([[1, 1], [0, 1]]) and wd.cof(A0, 2, 0) == 1
assert A0.inv()[0, 2] == R_(1, 2)

# ---------------------------------------------------------------- Q2
Z = S([[z, 2], [-sp.I, z]])
assert sp.expand(Z.det() - (z**2 + 2 * sp.I)) == 0
w = sp.expand((xr + sp.I * yr)**2 + 2 * sp.I)
assert sp.re(w) == xr**2 - yr**2 and sp.im(w) == 2 * xr * yr + 2
sols = sp.solve([xr**2 - yr**2, 2 * xr * yr + 2], [xr, yr], dict=True)
assert {s[xr] + sp.I * s[yr] for s in sols} == {1 - sp.I, -1 + sp.I}
assert set(sp.solve(Z.det(), z)) == {1 - sp.I, -1 + sp.I}
assert sp.expand((1 - sp.I)**2) == -2 * sp.I

# ---------------------------------------------------------------- Q3
assert (4 * sp.eye(3)).det() == 64 and [s for s in sp.solve(t**3 - 64, t) if s.is_real] == [4]
assert set(sp.solve(t**2 - 64, t)) == {8, -8}                      # the square would leave a sign
assert R_(2) ** 3 * R_(1, 4) * 4 == 8
Ai = sp.cbrt(4) * sp.eye(3)                                         # an instance: A^3 = 4I
assert (Ai**3).applyfunc(sp.simplify) == 4 * sp.eye(3) and sp.simplify(Ai.det()) == 4
assert sp.simplify((Ai**2 - 4 * Ai.inv())) == sp.zeros(3)
assert sp.simplify((2 * Ai.inv() * Ai.T).det()) == 8

# ---------------------------------------------------------------- stage pieces
Q1S = dg.col(dg.stack("q1st", [f'<div id="g0" class="h">{dg.mat("gm0", A, size=40, kind="d")}</div>',
                               f'<div id="g1" class="h">{dg.row(dg.mat("gm1", A1, size=40, kind="d"), "<span class=\"dg-op\">$R_1\\to R_1+R_2+R_3$</span>", size=40)}</div>']),
             dg.row(("g2", "=(a+2)", "h"), dg.mat("gu", U1, size=38, kind="d", hidden=True), ("g3", "=(a+2)(a-1)^2", "h"),
                    size=38, gap=10),
             dg.row(("g4", "a=0:\\ \\det A=2,\\quad (A^{-1})_{13}=\\frac{C_{31}}{2}=\\frac{1}{2}", "h"), size=36))
Q2S = dg.col(dg.row(dg.mat("zm", [["z", "2"], ["-i", "z"]], size=46, kind="d", tex=True), ("h0", "=z^2+2i", "h"), size=46, gap=14),
             dg.row(("h1", "z=x+iy:\\quad x^2-y^2=0,\\quad 2xy=-2", "h"), size=40),
             dg.row(("h2", "y=-x,\\ x^2=1\\ \\Rightarrow\\ z=1-i,\\ z=-1+i", "h"), size=40),
             dg.row(("h3", "(1-i)^2=1-2i-1=-2i", "h"), size=40))
Q3S = dg.col(dg.row(("m0", "A\\cdot A^2=A\\cdot4A^{-1}\\ \\Rightarrow\\ A^3=4I", "h"), size=42),
             dg.row(("m1", "(\\det A)^3=4^3=64\\ \\Rightarrow\\ \\det A=4", "h"), size=42),
             dg.row(("m2", "\\det(2A^{-1}A^T)=2^3\\cdot\\frac14\\cdot4=8", "h"), size=42))

STEM1 = ('<div class="qstem"><span class="qid">שאלה 1 · בסגנון מבחן</span>$A=\\begin{pmatrix}a&1&1\\\\1&a&1\\\\1&1&a\\end{pmatrix}$. '
         '(א) עבור אילו $a\\in\\mathbb{R}$ המטריצה הפיכה? (ב) עבור $a=0$ חשבו את האיבר $(1,3)$ של $A^{-1}$.</div>')
STEM2 = ('<div class="qstem"><span class="qid">שאלה 2 · בסגנון מבחן</span>עבור אילו $z\\in\\mathbb{C}$ המטריצה '
         '$\\begin{pmatrix}z&2\\\\-i&z\\end{pmatrix}$ הפיכה? כתבו את התשובה בצורה $x+iy$.</div>')
STEM3 = ('<div class="qstem"><span class="qid">שאלה 3 · בסגנון מבחן</span>$A$ ממשית מסדר $3\\times3$, הפיכה, '
         'ומקיימת $A^2=4A^{-1}$. חשבו את $\\det A$ ואת $\\det\\left(2A^{-1}A^T\\right)$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון הבוס של הקורס: שלוש שאלות בסגנון מבחן, אחת לכל סוג שחוזר בבחינות."),
    P("הפיכות עם פרמטר ממשי והפכית בעזרת המצורפת, הפיכות עם פרמטר מרוכב, ומשוואה במטריצות."),
    P("עצרו את הסרטון לפני כל פתרון ונסו לבד.", hold=0.4),
], stage='<div class="kicker">T08 · דטרמיננטות</div><h1>בוס: שאלות מבחן</h1>'
         '<p>פרמטר ממשי, פרמטר מרוכב, ומשוואה מטריציונית.</p>', layout="title")

q1 = Scene("q1", "שאלה 1: פרמטר ממשי", [
    P("שאלה ראשונה: עבור אילו ערכי אֵיי המטריצה הפיכה, ומה האיבר אחת שלוש של ההפכית כשאֵיי שווה אפס?",
      do=show("g0")),
    P("סכום כל שורה הוא אֵיי ועוד שתיים. לכן נחבר לשורה הראשונה את שתי האחרות. הדטרמיננטה לא משתנה.",
      do=hide("g0") + show("g1")),
    P("עכשיו כל איבר בשורה הראשונה הוא אֵיי ועוד שתיים. מוציאים אותו כגורם מהשורה, בלי לחלק בכלום.",
      do=show("g2", "gu", "a-1")),
    P("נשארה שורה של אחדות. מחסירים אותה משתי השורות האחרות, ומקבלים משולשת עם אחת, אֵיי פחות אחת, ואֵיי פחות אחת.",
      do=show("gu-c-1-1", "gu-c-2-2")),
    P("לכן הדטרמיננטה היא אֵיי ועוד שתיים, כפול אֵיי פחות אחת בריבוע. המטריצה הפיכה לכל אֵיי חוץ מאחת ומינוס שתיים.",
      do=hide("gu-c-1-1", "gu-c-2-2") + show("g3", "a-ok")),
    P("סעיף ב: כשאֵיי שווה אפס, הדטרמיננטה היא אפס ועוד שתיים, כפול מינוס אחת בריבוע. כלומר שתיים."),
    P("האיבר אחת שלוש של ההפכית הוא המשלים של המקום שלוש אחת, חלקי הדטרמיננטה. שימו לב להיפוך.",
      do=show("a-t")),
    P("מוחקים את השורה השלישית ואת העמודה הראשונה, ונשארים אחת ואחת, אפס ואחת. המינור אחת, והסימן פלוס.",
      do=show("g4")),
    P("לכן האיבר הוא אחת חלקי שתיים. בלי לחשב את כל ההפכית.", hold=0.4),
], stage=Q1S,
   panel=STEM1
         + st.card("a-1", "rule", "🔑 מוציאים גורם משורה: מותר, בלי לחלק")
         + st.card("a-ok", "ex", "(א) הפיכה $\\iff a\\neq1,\\ a\\neq-2$")
         + st.card("a-t", "trap", "⚠️ $(A^{-1})_{13}=\\frac{C_{31}}{\\det A}$"))

q2 = Scene("q2", "שאלה 2: פרמטר מרוכב", [
    P("שאלה שנייה: עבור אילו מספרים מרוכבים זֶד המטריצה הזאת הפיכה?"),
    P("הדטרמיננטה: זֶד כפול זֶד, פחות שתיים כפול מינוס אַיי. כלומר זֶד בריבוע ועוד שתיים אַיי.", do=show("h0")),
    P("היא מתאפסת כשזֶד בריבוע שווה מינוס שתיים אַיי. נמצא את שני השורשים הריבועיים.", do=show("b-1")),
    P("נכתוב את זֶד כאִקְס ועוד אַיי וַואי, ונשווה חלק ממשי וחלק מדומה.", do=show("h1")),
    P("החלק הממשי: אִקְס בריבוע פחות וַואי בריבוע שווה אפס. החלק המדומה: שתיים אִקְס וַואי שווה מינוס שתיים."),
    P("מהשנייה, לאִקְס ולוַואי סימנים הפוכים, ולכן וַואי שווה מינוס אִקְס. אז אִקְס בריבוע שווה אחת.",
      do=show("h2")),
    P("השורשים: אחת פחות אַיי, ומינוס אחת ועוד אַיי. ובדיקה: אחת פחות אַיי בריבוע זה מינוס שתיים אַיי.",
      do=show("h3", "b-ok")),
    P("לכן המטריצה הפיכה לכל זֶד מרוכב חוץ משני הערכים האלה. ושימו לב: יש שני שורשים, לא אחד.",
      do=show("b-t"), hold=0.4),
], stage=Q2S,
   panel=STEM2
         + st.card("b-1", "plain", "$z^2=-2i$")
         + st.card("b-ok", "ex", "הפיכה $\\iff z\\neq1-i,\\ z\\neq-1+i$")
         + st.card("b-t", "trap", "⚠️ לפולינום ממעלה $2$ יש שני שורשים ב-$\\mathbb{C}$"))

q3 = Scene("q3", "שאלה 3: משוואה במטריצות", [
    P("שאלה שלישית: אֵיי ממשית מסדר שלוש, הפיכה, ואֵיי בריבוע שווה לארבע כפול ההפכית שלה."),
    P("קודם מפשטים: כופלים את שני האגפים באֵיי. משמאל אֵיי בשלישית, ומימין ארבע כפול היחידה.", do=show("m0")),
    P("עכשיו דטרמיננטה על שני האגפים. מימין ארבע כפול היחידה מסדר שלוש, ולכן ארבע בשלישית, שישים וארבע.",
      do=show("m1", "c-1")),
    P("הדטרמיננטה של אֵיי בשלישית שווה שישים וארבע. מספר ממשי שהחזקה השלישית שלו שישים וארבע הוא רק ארבע.",
      do=show("c-ok")),
    P("וזה ההבדל מריבוע: אילו הייתה החזקה זוגית, היו יוצאים פלוס או מינוס, ואסור היה לבחור סימן.",
      do=show("c-t")),
    P("החלק השני: שתיים כפול ההפכית כפול אֵיי טרנספוז. הסקלר יוצא בשלישית, שמונה.", do=show("m2")),
    P("ההפכית נותנת רבע, והשחלוף נותן שוב ארבע. שמונה כפול רבע כפול ארבע: שמונה.", do=show("c-2"), hold=0.4),
], stage=Q3S,
   panel=STEM3
         + st.card("c-1", "rule", "🔑 $\\det(4I_3)=4^3$")
         + st.card("c-ok", "ex", "$\\det A=4$")
         + st.card("c-t", "trap", "⚠️ חזקה זוגית: $\\pm$. אי-זוגית: ערך יחיד")
         + st.card("c-2", "ex", "$\\det\\left(2A^{-1}A^T\\right)=8$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הקורס: הפיכות עם פרמטר היא דטרמיננטה כפולינום, פירוק, וכל הערכים חוץ מהשורשים.", do=show("r-1")),
    P("עם פרמטר מרוכב מוצאים את כל השורשים המרוכבים, בצורה אִקְס ועוד אַיי וַואי.", do=show("r-2")),
    P("איבר של ההפכית הוא משלים עם אינדקסים הפוכים, חלקי הדטרמיננטה.", do=show("r-3")),
    P("ובמשוואה במטריצות: דטרמיננטה על שני האגפים, וסקלר בחזקת הסדר. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage=dg.col(dg.row("A^{-1}=\\frac{1}{\\det A}\\,\\mathrm{adj}(A)", size=50)),
   panel=st.card("r-1", "rule", "🔑 $\\det A$ כפולינום ופירוק")
         + st.card("r-2", "rule", "🔑 ב-$\\mathbb{C}$: כל השורשים")
         + st.card("r-3", "rule", "🔑 $(A^{-1})_{ij}=\\frac{C_{ji}}{\\det A}$")
         + st.card("r-4", "trap", "⚠️ $\\det(cI)=c^n$, ו-$\\pm$ בחזקה זוגית"))

VIDEO = Video("T08", "determinants", "בוס: שאלות מבחן", [title, q1, q2, q3, recap], bank={})
