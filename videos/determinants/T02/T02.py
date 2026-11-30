# -*- coding: utf-8 -*-
"""T02 · פיתוח לפי כל שורה ועמודה — video script (build: tools/video/vid.py T02).

Source: courses/determinants/C02.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
det of the 4x4 Q = (1 3 0 2; 0 0 2 0; 4 1 3 5; 2 0 1 1). Row 2 has one non-zero entry, 2 at (2,3), whose sign is
(-1)^5 = -; its minor (1 3 2; 4 1 5; 2 0 1) is expanded along its third row (2 0 1): 2*13 + 1*(-11) = 15, so
det Q = -2*15 = -30 (the trap: taking the sign "+" because 2 is the first non-zero of the row gives +30).
No bank anchor: every determinants item of the bank is a guided quiz/boss item or a twin of one (see T01).
Avoided on purpose: every C01..C08 quiz item (the triangular (2 7 -1;0 -3 4;0 0 5), (2 9 1;0 0 3;1 4 2), the 4x4
of C02-Q3, the zero-column question C02-Q4, which is never stated here) and the lesson matrix (1 5 2;0 3 0;4 7 1).
Worked examples are new: A = (3 0 2; 1 0 -1; 4 5 6) = 25 by the first row and by column 2; L = (4 0 0; 7 -2 0; 1 9 3)
= -24 (lower triangular).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg
import w_determinants as wd

S = sp.Matrix
# ---------------------------------------------------------------- the same det two ways
A = S([[3, 0, 2], [1, 0, -1], [4, 5, 6]])
R1 = wd.expand_row(A, 0)
assert [a * s * m for a, s, m in R1] == [15, 0, 10] and A.det() == 25
assert wd.minor(A, 0, 0) == 0 * 6 - (-1) * 5 == 5 and wd.minor(A, 0, 2) == 1 * 5 - 0 * 4 == 5
C2 = wd.expand_col(A, 1)
assert [a for a, s, m in C2] == [0, 0, 5] and C2[2][1] == -1                 # one non-zero, at (3,2), sign -
assert wd.sub(A, 2, 1) == S([[3, 2], [1, -1]]) and wd.minor(A, 2, 1) == -5 and -5 * (-5) == 25

# ---------------------------------------------------------------- triangular
L = S([[4, 0, 0], [7, -2, 0], [1, 9, 3]])
assert L.det() == 4 * (-2) * 3 == -24
assert wd.minor(L, 0, 0) == -6 and wd.expand_row(L, 0)[1][0] == 0 and wd.expand_row(L, 0)[2][0] == 0
assert L.T.det() == L.det()

# ---------------------------------------------------------------- exam (original): 4x4
Q = S([[1, 3, 0, 2], [0, 0, 2, 0], [4, 1, 3, 5], [2, 0, 1, 1]])
r2 = wd.expand_row(Q, 1)
assert [a for a, s, m in r2] == [0, 0, 2, 0] and r2[2][1] == -1
Mq = wd.sub(Q, 1, 2)
assert Mq == S([[1, 3, 2], [4, 1, 5], [2, 0, 1]])
r3 = wd.expand_row(Mq, 2)
assert [(a, s) for a, s, m in r3] == [(2, 1), (0, -1), (1, 1)]
assert wd.minor(Mq, 2, 0) == 3 * 5 - 2 * 1 == 13 and wd.minor(Mq, 2, 2) == 1 * 1 - 3 * 4 == -11
assert Mq.det() == 2 * 13 + 1 * (-11) == 15 and Q.det() == -2 * 15 == -30

# ---------------------------------------------------------------- stage pieces
TWOW = dg.col(dg.row(dg.mat("a", A, size=46, kind="d"), wd.signs("as", 3, size=36, hidden=True), size=46, gap=50),
              dg.row(("a1", "=3\\cdot5-0+2\\cdot5=25", "h"), size=40),
              dg.row(("a2", "=-5\\cdot\\det\\begin{pmatrix}3&2\\\\1&-1\\end{pmatrix}=-5\\cdot(-5)=25", "h"), size=40))
TRI = dg.col(dg.row(dg.mat("l", L, size=46, kind="d"), ("l1", "=4\\cdot\\det\\begin{pmatrix}-2&0\\\\9&3\\end{pmatrix}", "h"),
                    size=46, gap=16),
             dg.row(("l2", "=4\\cdot(-2)\\cdot3=-24", "h"), size=42),
             dg.row(("l3", "\\det(A^T)=\\det A", "h"), size=42))
EXM = dg.col(dg.row(dg.mat("q", Q, size=40, kind="d", gap=28), size=40),
             dg.row(("q1", "=-2\\cdot", "h"), dg.mat("qm", Mq, size=40, kind="d", hidden=True, gap=28), size=40, gap=12),
             dg.row(("q2", "=-2\\,(2\\cdot13+1\\cdot(-11))=-2\\cdot15=-30", "h"), size=38))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>חשבו את '
        '$\\det\\begin{pmatrix}1&3&0&2\\\\0&0&2&0\\\\4&1&3&5\\\\2&0&1&1\\end{pmatrix}$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נגלה שאפשר לפתח דטרמיננטה לפי כל שורה, וגם לפי כל עמודה."),
    P("נלמד לבחור את השורה או העמודה עם הכי הרבה אפסים, ונראה למה דטרמיננטה של מטריצה משולשת מחושבת מיד."),
    P("ובסוף נחשב דטרמיננטה ארבע על ארבע בסגנון מבחן, בכמה שורות בלבד.", hold=0.4),
], stage='<div class="kicker">T02 · דטרמיננטות</div><h1>פיתוח לפי כל שורה ועמודה</h1>'
         '<p>בוחרים את השורה או העמודה עם הכי הרבה אפסים.</p>', layout="title")

idea = Scene("idea", "אותה דטרמיננטה, שתי דרכים", [
    P("ברמה הקודמת פיתחנו תמיד לפי השורה הראשונה. אבל מותר לפתח לפי כל שורה ולפי כל עמודה."),
    P("התוצאה תמיד אותה דטרמיננטה. רק הסימנים נלקחים מלוח השחמט, לפי המקום של כל איבר.",
      do=show("as", "i-1")),
    P("נבדוק. לפי השורה הראשונה: שלוש כפול חמש, האיבר האמצעי הוא אפס, ועוד שתיים כפול חמש. יוצא עשרים וחמש.",
      do=show("a-row-0", "a1")),
    P("עכשיו הסתכלו על העמודה השנייה: אפס, אפס וחמש. יש בה איבר אחד בלבד שאינו אפס.",
      do=hide("a-row-0") + show("a-col-1")),
    P("החמש נמצא בשורה השלישית ובעמודה השנייה. שלוש ועוד שתיים זה חמש, אי-זוגי, ולכן הסימן מינוס.",
      do=show("a-c-2-1", "as-c-2-1", "i-2")),
    P("המינור שלו: שלוש ושתיים, אחת ומינוס אחת. מינוס שלוש פחות שתיים, כלומר מינוס חמש.", do=show("a2")),
    P("מינוס חמש כפול מינוס חמש: שוב עשרים וחמש. אותה תוצאה, וחישבנו רק מינור אחד.",
      do=hide("as-c-2-1") + show("i-3")),
    P("לכן הכלל: בוחרים את השורה או העמודה עם הכי הרבה אפסים, כי כל אפס חוסך מינור שלם.", hold=0.4),
], stage=TWOW,
   panel=st.card("i-1", "rule", "🔑 מפתחים לפי כל שורה או עמודה")
         + st.card("i-2", "trap", "⚠️ הסימן לפי המקום: $(-1)^{3+2}=-1$")
         + st.card("i-3", "ex", "גם כאן $\\det A=25$"))

tri = Scene("tri", "מטריצה משולשת", [
    P("מקרה מיוחד וחשוב: מטריצה משולשת. כאן כל האיברים מעל האלכסון הם אפסים."),
    P("נפתח לפי השורה הראשונה: יש בה רק ארבע, והשאר אפסים.", do=show("l-row-0", "l1")),
    P("נשארת שוב מטריצה משולשת, עם מינוס שתיים ושלוש על האלכסון.", do=hide("l-row-0")),
    P("ממשיכים כך, וכל פעם יוצא עוד איבר של האלכסון. בסוף: ארבע, כפול מינוס שתיים, כפול שלוש.",
      do=show("l-c-0-0", "l-c-1-1", "l-c-2-2", "l2")),
    P("כלומר מינוס עשרים וארבע. הדטרמיננטה של משולשת היא פשוט מכפלת האלכסון.", do=show("u-1")),
    P("זה נכון גם למשולשת עליונה, ובפרט למטריצה אלכסונית.", do=hide("l-c-0-0", "l-c-1-1", "l-c-2-2")),
    P("ועוד עובדה שמסבירה למה עמודות עובדות כמו שורות: דטרמיננטה של המשוחלפת שווה לדטרמיננטה המקורית.",
      do=show("l3", "u-2")),
    P("שחלוף הופך שורות לעמודות, ולכן כל מה שנכון לשורות נכון גם לעמודות.", hold=0.4),
], stage=TRI,
   panel=st.card("u-1", "rule", "🔑 משולשת: $\\det=$ מכפלת האלכסון")
         + st.card("u-2", "rule", "🔑 $\\det(A^T)=\\det A$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: חשבו את הדטרמיננטה של המטריצה ארבע על ארבע הזאת."),
    P("פיתוח לפי השורה הראשונה ייתן ארבעה מינורים שלוש על שלוש. חבל. נחפש אפסים.", do=show("k-1")),
    P("בשורה השנייה יש איבר אחד בלבד שאינו אפס: שתיים, בשורה השנייה ובעמודה השלישית.",
      do=show("q-row-1", "q-c-1-2")),
    P("שתיים ועוד שלוש זה חמש, אי-זוגי. לכן הסימן מינוס, למרות שזה האיבר היחיד בשורה.",
      do=show("k-t")),
    P("מוחקים את השורה השנייה ואת העמודה השלישית, ונשארת דטרמיננטה שלוש על שלוש.",
      do=hide("q-c-1-2") + show("q-col-2", "q1", "qm")),
    P("בה נפתח לפי השורה האחרונה: שתיים, אפס ואחת, עם הסימנים פלוס, מינוס, פלוס.",
      do=hide("q-row-1", "q-col-2") + show("qm-row-2")),
    P("שתיים כפול המינור שלו: שלוש כפול חמש פחות שתיים כפול אחת, כלומר שלוש עשרה.", do=show("qm-c-2-0")),
    P("והאחת כפול המינור שלה: אחת פחות שתים עשרה, כלומר מינוס אחת עשרה.",
      do=hide("qm-c-2-0") + show("qm-c-2-2")),
    P("עשרים ושש פחות אחת עשרה זה חמש עשרה. ולכן הדטרמיננטה היא מינוס שתיים כפול חמש עשרה: מינוס שלושים.",
      do=hide("qm-c-2-2", "qm-row-2") + show("q2", "k-ok")),
    P("מי שלוקח סימן פלוס בגלל שזה האיבר הראשון בשורה, מקבל פלוס שלושים. הסימן נקבע רק לפי המקום.",
      hold=0.5),
], stage=EXM,
   panel=STEM
         + st.card("k-1", "rule", "🔑 מפתחים לפי השורה עם הכי הרבה אפסים")
         + st.card("k-t", "trap", "⚠️ מקום $(2,3)$: הסימן $(-1)^5=-1$")
         + st.card("k-ok", "ex", "$\\det=-30$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: אפשר לפתח לפי כל שורה ולפי כל עמודה, והתוצאה זהה.", do=show("r-1")),
    P("בוחרים את השורה או העמודה עם הכי הרבה אפסים, והסימן נקבע לפי המקום בלוח השחמט.", do=show("r-2")),
    P("דטרמיננטה של מטריצה משולשת היא מכפלת האלכסון.", do=show("r-3")),
    P("ודטרמיננטה של המשוחלפת שווה לדטרמיננטה המקורית. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=dg.col(wd.signs("rs", 4, size=46)),
   panel=st.card("r-1", "rule", "🔑 כל שורה או עמודה, אותה תוצאה")
         + st.card("r-2", "trap", "⚠️ סימן לפי $(-1)^{i+j}$, לא לפי הסדר")
         + st.card("r-3", "rule", "🔑 משולשת: מכפלת האלכסון")
         + st.card("r-4", "rule", "🔑 $\\det(A^T)=\\det A$"))

VIDEO = Video("T02", "determinants", "פיתוח לפי כל שורה ועמודה", [title, idea, tri, exam, recap], bank={})
