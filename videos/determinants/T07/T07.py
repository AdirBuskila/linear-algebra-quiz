# -*- coding: utf-8 -*-
"""T07 · הוכחות עם דטרמיננטות — video script (build: tools/video/vid.py T07).

Source: courses/determinants/C07.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
A, B real 5x5, B invertible, AB = -BA. Prove A is not invertible: det(AB) = det(-BA) = (-1)^5 det B det A, so
det A det B = -det A det B, 2 det A det B = 0, det B != 0, hence det A = 0. The trap: det(-BA) is (-1)^n det(BA),
and for even n the argument gives nothing: A = (1 0;0 -1), B = (0 1;1 0) anticommute and both are invertible.
No bank anchor: the bank's determinant proofs are C07 quiz items (22A-A-Q1a, 23A-A-Q1d, 21A-B-Q1a/b, 22A-B-Q1a) or
twins of them (25B-A-Q6a = 22A-A-Q1a with H for C).
Avoided on purpose: every C01..C08 quiz item (A^2 = -I for 3x3, similar matrices P^{-1}BP, odd antisymmetric, AB = B
with antisymmetric A, (PQ)^{-1}CPQ = D, CD^2 = D^3C^{-1}, 2A^2 = 3I). Worked examples are new: A^TA = I gives
det A = +-1 (both happen: I and diag(-1,1,1)); A^2 = A with A != I gives det A = 0 (det alone only says 0 or 1;
the invertibility argument finishes it; instance (1 0;0 0)).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg

S = sp.Matrix
t = sp.Symbol("t")
# ---------------------------------------------------------------- A^T A = I
assert set(sp.solve(t**2 - 1, t)) == {1, -1}
O1, O2 = sp.eye(3), sp.diag(-1, 1, 1)
assert O1.T * O1 == sp.eye(3) and O2.T * O2 == sp.eye(3) and O1.det() == 1 and O2.det() == -1

# ---------------------------------------------------------------- A^2 = A, A != I
assert set(sp.solve(t**2 - t, t)) == {0, 1}
Pr = S([[1, 0], [0, 0]])
assert Pr**2 == Pr and Pr != sp.eye(2) and Pr.det() == 0
assert sp.eye(2)**2 == sp.eye(2) and sp.eye(2).det() == 1          # det 1 does happen, but only for A = I

# ---------------------------------------------------------------- exam (original): n = 5, AB = -BA, B invertible
dA, dB = sp.symbols("dA dB")
assert (-1) ** 5 == -1
assert sp.solve(sp.Eq(dA * dB, (-1) ** 5 * dB * dA), dA) == [0]           # with dB != 0
X = S([[1, 0], [0, -1]])
Y = S([[0, 1], [1, 0]])
assert X * Y == -(Y * X) and X.det() == -1 and Y.det() == -1                # even n: no conclusion
Z5 = sp.zeros(5)
assert Z5 * sp.eye(5) == -(sp.eye(5) * Z5)                                # odd n: e.g. A = 0, B = I

# ---------------------------------------------------------------- stage pieces
ORT = dg.col(dg.row(("o0", "A^TA=I", "h"), size=46),
             dg.row(("o1", "\\det(A^T)\\cdot\\det A=\\det I", "h"), size=44),
             dg.row(("o2", "(\\det A)^2=1\\ \\Rightarrow\\ \\det A=\\pm1", "h"), size=44),
             dg.row(("o3", "\\det I=1,\\quad \\det\\begin{pmatrix}-1&0&0\\\\0&1&0\\\\0&0&1\\end{pmatrix}=-1", "h"), size=40))
IDM = dg.col(dg.row(("p0", "A^2=A,\\quad A\\neq I", "h"), size=46),
             dg.row(("p1", "(\\det A)^2=\\det A\\ \\Rightarrow\\ \\det A\\in\\{0,1\\}", "h"), size=42),
             dg.row(("p2", "A^{-1}A^2=A^{-1}A\\ \\Rightarrow\\ A=I", "h"), size=42),
             dg.row(("p3", "\\det A=0", "h"), size=46))
EXM = dg.col(dg.row(("y0", "\\det(AB)=\\det(-BA)", "h"), size=44),
             dg.row(("y1", "\\det A\\det B=(-1)^5\\det B\\det A", "h"), size=42),
             dg.row(("y2", "2\\det A\\det B=0,\\quad \\det B\\neq0", "h"), size=42),
             dg.row(("y3", "\\det A=0", "h"), size=46),
             dg.row(("y4", "n=2:", "h"), dg.mat("ya", X, size=36, hidden=True), dg.mat("yb", Y, size=36, hidden=True),
                    size=36, gap=14))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$A,B$ מטריצות ממשיות מסדר $5\\times5$, $B$ הפיכה, '
        'ומתקיים $AB=-BA$. הוכיחו ש-$A$ אינה הפיכה.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשתמש בדטרמיננטה ככלי להוכחות."),
    P("נפעיל דטרמיננטה על שני האגפים של משוואה במטריצות, ונסיק הפיכות, סימן או ערך."),
    P("ובסוף נוכיח טענה בסגנון מבחן, שבה הזוגיות של הסדר קובעת הכול.", hold=0.4),
], stage='<div class="kicker">T07 · דטרמיננטות</div><h1>הוכחות עם דטרמיננטות</h1>'
         '<p>משוואה במטריצות הופכת למשוואה במספרים.</p>', layout="title")

ex1 = Scene("ex1", "דטרמיננטה על שני האגפים", [
    P("הרעיון פשוט: אם שתי מטריצות שוות, גם הדטרמיננטות שלהן שוות. וכך משוואה במטריצות הופכת למשוואה במספרים.",
      do=show("i-1")),
    P("דוגמה: מטריצה ריבועית אֵיי מקיימת אֵיי טרנספוז כפול אֵיי שווה ליחידה. מה אפשר לומר על הדטרמיננטה שלה?",
      do=show("o0")),
    P("מפעילים דטרמיננטה על שני האגפים. משמאל: מכפלה, ולכן מכפלת הדטרמיננטות. מימין: הדטרמיננטה של היחידה, אחת.",
      do=show("o1")),
    P("ולשחלוף אותה דטרמיננטה, אז הדטרמיננטה של אֵיי בריבוע שווה אחת. לכן היא אחת או מינוס אחת.",
      do=show("o2", "i-2")),
    P("ואי אפשר לבחור ביניהן: היחידה נותנת אחת, ומטריצה אלכסונית עם מינוס אחת אחד נותנת מינוס אחת.",
      do=show("o3", "i-3")),
    P("זה לקח חשוב להוכחות: מריבוע של דטרמיננטה מקבלים רק פלוס או מינוס. בלי נימוק נוסף, אסור לבחור סימן.",
      hold=0.4),
], stage=ORT,
   panel=st.card("i-1", "rule", "🔑 $X=Y\\Rightarrow\\det X=\\det Y$")
         + st.card("i-2", "ex", "$\\det A=\\pm1$")
         + st.card("i-3", "trap", "⚠️ $(\\det A)^2=1$ לא קובע סימן"))

ex2 = Scene("ex2", "כשהדטרמיננטה לא מספיקה", [
    P("דוגמה שנייה: אֵיי בריבוע שווה לאֵיי, ואֵיי שונה מהיחידה. נוכיח שאֵיי אינה הפיכה.", do=show("p0")),
    P("דטרמיננטה על שני האגפים: הדטרמיננטה בריבוע שווה לדטרמיננטה. לכן היא אפס או אחת.", do=show("p1")),
    P("כאן הדטרמיננטה לבדה לא מכריעה. נניח בשלילה שאֵיי הפיכה, ונכפול את שני האגפים בהפכית שלה משמאל.",
      do=show("j-1")),
    P("משמאל נשאר אֵיי, ומימין נשארת היחידה. כלומר אֵיי שווה ליחידה, בסתירה לנתון.", do=show("p2")),
    P("לכן אֵיי אינה הפיכה, והדטרמיננטה שלה אפס. למשל המטריצה אחת אפס, אפס אפס.", do=show("p3", "j-2")),
    P("שימו לב לתבנית: מחלקים או כופלים בהפכית רק כשיודעים שהמטריצה הפיכה, או כהנחה בשלילה.",
      hold=0.4),
], stage=IDM,
   panel=st.card("j-1", "rule", "🔑 הנחה בשלילה: $A$ הפיכה")
         + st.card("j-2", "ex", "$\\det A=0$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: אֵיי ובִּי מסדר חמש על חמש, בִּי הפיכה, ואֵיי בִּי שווה למינוס בִּי אֵיי. הוכיחו שאֵיי אינה הפיכה."),
    P("מפעילים דטרמיננטה על שני האגפים.", do=show("y0", "k-1")),
    P("משמאל: הדטרמיננטה של אֵיי כפול זו של בִּי. מימין: מינוס בִּי אֵיי, כלומר מינוס אחת כפול מטריצה מסדר חמש.",
      do=show("y1")),
    P("לכן יוצא מינוס אחת בחזקת חמש, שהוא מינוס אחת. זה המקום שבו משתמשים בכך שהסדר אי-זוגי.", do=show("k-t")),
    P("מספר ששווה למינוס עצמו הוא אפס. לכן פעמיים המכפלה שווה אפס, והמכפלה עצמה אפס.", do=show("y2")),
    P("בִּי הפיכה, אז הדטרמיננטה שלה שונה מאפס ומותר לחלק בה. נשאר שהדטרמיננטה של אֵיי היא אפס.",
      do=show("y3", "k-ok")),
    P("ולכן אֵיי אינה הפיכה. ומה היה קורה בסדר זוגי? אז מינוס אחת בחזקת אֶן היא אחת, והשוויון לא אומר כלום.",
      do=show("y4")),
    P("ואכן בסדר שתיים יש זוג כזה ששתיהן הפיכות: אחת אפס, אפס מינוס אחת, ואפס אחת, אחת אפס.",
      do=show("ya", "yb", "k-2"), hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("k-1", "rule", "🔑 $\\det$ על שני האגפים")
         + st.card("k-t", "trap", "⚠️ $\\det(-X)=(-1)^n\\det X$")
         + st.card("k-ok", "ex", "$\\det A=0$: $A$ אינה הפיכה")
         + st.card("k-2", "plain", "בסדר זוגי הטענה לא נכונה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מפעילים דטרמיננטה על שני האגפים, ומשתמשים בכפליות.", do=show("r-1")),
    P("מחלקים רק במה שידוע שאינו אפס, כמו דטרמיננטה של מטריצה הפיכה.", do=show("r-2")),
    P("מריבוע של דטרמיננטה מקבלים רק פלוס או מינוס, ולפעמים צריך גם נימוק של הפיכות.", do=show("r-3")),
    P("ומינוס מטריצה מסדר אֶן נותן מינוס אחת בחזקת אֶן. הזוגיות קובעת. נתראה ברמה הבאה.", do=show("r-4"),
      hold=0.6),
], stage=dg.col(dg.row("\\det(-X)=(-1)^n\\det X", size=54)),
   panel=st.card("r-1", "rule", "🔑 $\\det$ על שני האגפים")
         + st.card("r-2", "rule", "🔑 מחלקים רק במה ששונה מאפס")
         + st.card("r-3", "trap", "⚠️ $(\\det A)^2=c$ נותן $\\pm$")
         + st.card("r-4", "trap", "⚠️ $(-1)^n$: הזוגיות קובעת"))

VIDEO = Video("T07", "determinants", "הוכחות עם דטרמיננטות", [title, ex1, ex2, exam, recap], bank={})
