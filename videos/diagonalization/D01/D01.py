# -*- coding: utf-8 -*-
"""D01 · וקטור עצמי וערך עצמי — video script (build: tools/video/vid.py D01).

Source: courses/diagonalization/C01.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
A=(1 2 2; 2 1 2; 2 2 1), which of (1,1,1), (1,-1,0), (1,2,0) is an eigenvector and with which lambda (5, -1, no).
The plan gives D01 no bank anchor on purpose: the eigenvector-check proof parts of the bank (19A-A-Q3b/c/d,
23A-A-Q1a/b) answer C01-Q5 / C07-Q2,Q3, so they are avoided.
Avoided on purpose: every C01 quiz matrix ((3 1;0 2), (4 1;2 3), (1 2;2 1), (2 1;0 3)) and the C01-Q5 fact "a
multiple of an eigenvector is an eigenvector" (never computed here). No claim that the diagonal of a triangular
matrix gives the eigenvalues (C04-Q1).
Worked examples (new): A=(2 1;1 2): (1,1) -> (3,3) = 3(1,1); (1,0) -> (2,1) not a multiple. Lower-triangular
A=(2 0 0;1 3 0;0 0 4): (0,1,0) -> (0,3,0), lambda=3 (A e2 = column 2).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as w

S = sp.Matrix
# ---------------------------------------------------------------- example 1
A1 = S([[2, 1], [1, 2]])
v1, u1 = S([1, 1]), S([1, 0])
assert A1 * v1 == S([3, 3]) and w.multiple(A1, v1) == 3 and w.is_eig(A1, v1, 3)
assert A1 * u1 == S([2, 1]) and w.multiple(A1, u1) is None          # 2/1 != 1/0: no single multiple

# ---------------------------------------------------------------- example 2: lower triangular, a column
A2 = S([[2, 0, 0], [1, 3, 0], [0, 0, 4]])
v2 = S([0, 1, 0])
assert A2 * v2 == A2[:, 1] == S([0, 3, 0]) and w.multiple(A2, v2) == 3
assert all(A2[i, j] == 0 for i in range(3) for j in range(3) if j > i)   # zeros above the diagonal

# ---------------------------------------------------------------- the exam-style question (original)
AX = S([[1, 2, 2], [2, 1, 2], [2, 2, 1]])
a, b, c = S([1, 1, 1]), S([1, -1, 0]), S([1, 2, 0])
assert AX * a == S([5, 5, 5]) and w.multiple(AX, a) == 5
assert AX * b == S([-1, 1, 0]) and w.multiple(AX, b) == -1
assert AX * c == S([5, 4, 6]) and w.multiple(AX, c) is None
assert [sp.Rational(5, 1), sp.Rational(4, 2)] == [5, 2]                 # the ratios differ: 5, 2, (6/0 undefined)

# ---------------------------------------------------------------- stage pieces
PL = w.plane("pl", [("v", (1, 1), "a", "v"), ("av", (3, 3), "a", "Av"), ("u", (1, 0), "b", "u"),
                    ("au", (2, 1), "c", "Au")], w=500, h=500, lim=4)

E1A = w.row(w.mat("e1a", A1, size=46), w.mat("e1v", v1, size=46), ("e1eq", "="),
            w.mat("e1r", A1 * v1, size=46, reveal=True), ("e1k", "=3"), w.mat("e1v2", v1, size=46, hidden=True), size=46)
E1B = w.row(w.mat("e1b", A1, size=46), w.mat("e1u", u1, size=46), ("e1beq", "="),
            w.mat("e1ru", A1 * u1, size=46, reveal=True), size=46, pfx="e1bw", hidden=True)

E2 = w.row(w.mat("e2a", A2, size=44), w.mat("e2v", v2, size=44), ("e2eq", "="),
           w.mat("e2r", A2 * v2, size=44, reveal=True), ("e2k", "=3"), w.mat("e2v2", v2, size=44, hidden=True), size=44)

EXA = w.mat("xa", AX, size=40, gap=30)
def xrow(p, v):
    return w.row(w.mat(f"{p}-v", v, size=40), ("%s-eq" % p, "\\mapsto"), w.mat(f"{p}-r", AX * v, size=40, reveal=True),
                 size=40, pfx=p, hidden=True)
XR = w.stack("xs", [xrow("xp", a), xrow("xq", b), xrow("xr", c)])

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>נתונה $A=\\begin{pmatrix}1&2&2\\\\2&1&2\\\\2&2&1\\end{pmatrix}$. '
        'אילו מהוקטורים $(1,1,1)^T$, $(1,-1,0)^T$, $(1,2,0)^T$ הם וקטורים עצמיים של $A$, ומה הערך העצמי של כל אחד?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את המושג החשוב ביותר בפרק הליכסון: וקטור עצמי, והערך העצמי שלו."),
    P("נלמד לבדוק בחישוב אחד אם וקטור הוא וקטור עצמי של מטריצה, ולמצוא את הערך העצמי."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם מטריצה מסדר שלוש.", hold=0.4),
], stage='<div class="kicker">D01 · ליכסון</div><h1>וקטור עצמי וערך עצמי</h1>'
         '<p>לבדוק אם וקטור הוא וקטור עצמי של מטריצה, ולמצוא את הערך העצמי שלו.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("מטריצה מזיזה וקטורים: מכפילים אותה בוקטור, ומקבלים וקטור חדש.", hold=0.2),
    P("קחו את הוקטור אחת, אחת. המטריצה שלנו שולחת אותו לשלוש, שלוש.", do=show("pl-v", "pl-av")),
    P("הוא לא שינה כיוון. הוא רק נמתח פי שלוש.", do=show("i-1")),
    P("לעומתו, הוקטור אחת, אפס נשלח לשתיים, אחת. הכיוון השתנה.", do=show("pl-u", "pl-au")),
    P("וקטור שהמטריצה רק מותחת או מכווצת, בלי לשנות את הכיוון שלו, נקרא **וקטור עצמי**.", do=show("i-2")),
    P("במילים: $A\\vec v=\\lambda\\vec v$. ומספר המתיחה, $\\lambda$, נקרא **הערך העצמי**.",
      say="בנוסחה: אֵיי כפול וִי שווה למדא כפול וִי. ומספר המתיחה, למדא, נקרא הערך העצמי."),
    P("ותנאי אחד חשוב: וקטור עצמי חייב להיות שונה מאפס.", do=show("i-3")),
    P("וקטור האפס מקיים את השוויון עם כל מספר, ולכן הוא לא נחשב.", hold=0.4),
], stage=f'<div class="dg-col">{PL}</div>',
   panel=st.card("i-1", "ex", "$A=\\begin{pmatrix}2&1\\\\1&2\\end{pmatrix}$: $\\ (1,1)^T\\mapsto(3,3)^T$")
         + st.card("i-2", "rule", "🔑 $\\vec v\\neq\\vec 0$ וקטור עצמי עם ערך עצמי $\\lambda$ אם $A\\vec v=\\lambda\\vec v$")
         + st.card("i-3", "trap", "⚠️ וקטור האפס <b>אינו</b> וקטור עצמי"))

ex1 = Scene("ex1", "דוגמה ראשונה", [
    P("עכשיו נבדוק את זה בחישוב. המטריצה שתיים, אחת, אחת, שתיים, והוקטור אחת, אחת."),
    P("הרכיב הראשון: השורה הראשונה כפול הוקטור. שתיים ועוד אחת, שלוש.",
      do=show("e1a-row-0", "e1r-v-0-0")),
    P("הרכיב השני: אחת ועוד שתיים, גם שלוש.", do=hide("e1a-row-0") + show("e1a-row-1", "e1r-v-1-0")),
    P("קיבלנו שלוש, שלוש. וזה בדיוק שלוש פעמים הוקטור אחת, אחת.",
      do=hide("e1a-row-1") + show("e1k", "e1v2", "a-1")),
    P("לכן זה וקטור עצמי, והערך העצמי שלו הוא שלוש.", do=show("a-2")),
    P("ועכשיו הוקטור אחת, אפס. המכפלה נותנת שתיים, אחת.",
      do=show("e1bw", "e1ru-v-0-0", "e1ru-v-1-0")),
    P("כדי שזו תהיה כפולה של אחת, אפס, הרכיב השני חייב להיות אפס. אבל הוא אחת.",
      do=show("e1ru-c-1-0", "e1u-c-1-0")),
    P("אין מספר אחד שעובד לשני הרכיבים, ולכן אחת, אפס **אינו** וקטור עצמי.", do=show("a-3"), hold=0.4),
], stage=f'<div class="dg-col">{E1A}{E1B}</div>',
   panel=st.card("a-1", "ex", "$A\\vec v=(3,3)^T=3\\,(1,1)^T$")
         + st.card("a-2", "rule", "🔑 $\\lambda=3$")
         + st.card("a-3", "trap", "⚠️ $(2,1)^T$ אינו כפולה של $(1,0)^T$: אותה כפולה בכל הרכיבים"))

ex2 = Scene("ex2", "מטריצה מסדר שלוש", [
    P("אותה בדיקה עובדת בכל גודל. הנה מטריצה מסדר שלוש, ומעל האלכסון שלה רק אפסים."),
    P("נבדוק את הוקטור אפס, אחת, אפס."),
    P("כשמכפילים מטריצה בוקטור כזה, עם אחת במקום השני ואפסים בשאר, מקבלים פשוט את העמודה השנייה.",
      do=show("e2a-col-1")),
    P("העמודה השנייה היא אפס, שלוש, אפס.", do=show("e2r-v-0-0", "e2r-v-1-0", "e2r-v-2-0", "b-1")),
    P("וזה שלוש פעמים אפס, אחת, אפס. לכן זה וקטור עצמי, עם ערך עצמי שלוש.",
      do=hide("e2a-col-1") + show("e2k", "e2v2", "b-2")),
    P("שימו לב: גם ערך עצמי יכול להיות אפס או שלילי. רק הוקטור אסור שיהיה אפס.", do=show("b-3"), hold=0.4),
], stage=f'<div class="dg-col">{E2}</div>',
   panel=st.card("b-1", "ex", "$A\\,(0,1,0)^T=$ העמודה השנייה של $A$")
         + st.card("b-2", "rule", "🔑 $(0,3,0)^T=3\\,(0,1,0)^T$, $\\ \\lambda=3$")
         + st.card("b-3", "plain", "$\\lambda$ יכול להיות $0$ או שלילי; $\\vec v$ לא יכול להיות $\\vec 0$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: מטריצה מסדר שלוש, ושלושה וקטורים לבדוק."),
    P("לכל וקטור עושים את אותו הדבר: מכפילים, ובודקים אם יצאה כפולה של הוקטור."),
    P("הוקטור הראשון: אחת, אחת, אחת. כל שורה של המטריצה סכומה חמש, ולכן מתקבל חמש, חמש, חמש.",
      do=show("xp", "xp-r-v-0-0", "xp-r-v-1-0", "xp-r-v-2-0")),
    P("זה חמש פעמים הוקטור. וקטור עצמי, עם ערך עצמי חמש.", do=show("x-1")),
    P("השני: אחת, מינוס אחת, אפס. ברכיב הראשון: אחת פחות שתיים, מינוס אחת.",
      do=hide("xp") + show("xq", "xq-r-v-0-0", "xa-row-0")),
    P("ברכיב השני: שתיים פחות אחת, אחת. ובשלישי: שתיים פחות שתיים, אפס.",
      do=hide("xa-row-0") + show("xq-r-v-1-0", "xq-r-v-2-0")),
    P("קיבלנו מינוס אחת, אחת, אפס: זה מינוס פעם הוקטור. וקטור עצמי, עם ערך עצמי מינוס אחת.", do=show("x-2")),
    P("השלישי: אחת, שתיים, אפס. מתקבל חמש, ארבע, שש.",
      do=hide("xq") + show("xr", "xr-r-v-0-0", "xr-r-v-1-0", "xr-r-v-2-0")),
    P("והמלכודת: הרכיב הראשון גדל פי חמש, אבל השני רק פי שתיים. אין כפולה אחת.",
      do=show("xr-r-c-0-0", "xr-r-c-1-0", "x-t")),
    P("וגם הרכיב השלישי: אפס לא יכול להפוך לשש בשום כפל. לכן הוקטור השלישי אינו וקטור עצמי.",
      do=show("xr-r-c-2-0", "x-3"), hold=0.5),
], stage=f'<div class="dg-col">{EXA}{XR}</div>',
   panel=STEM
         + st.card("x-1", "rule", "🔑 $(1,1,1)^T$: $\\ \\lambda=5$")
         + st.card("x-2", "rule", "🔑 $(1,-1,0)^T$: $\\ \\lambda=-1$")
         + st.card("x-3", "plain", "$(1,2,0)^T$: אינו וקטור עצמי")
         + st.card("x-t", "trap", "⚠️ $(5,4,6)^T$: לכל רכיב יחס אחר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: וקטור עצמי הוא וקטור שונה מאפס שהמטריצה רק מותחת.", do=show("r-1")),
    P("בודקים בחישוב אחד: מכפילים את המטריצה בוקטור.", do=show("r-2")),
    P("אם יצאה כפולה של הוקטור, עם אותו מספר בכל הרכיבים, המספר הזה הוא הערך העצמי.", do=show("r-3")),
    P("ואם כל רכיב נותן יחס אחר, זה לא וקטור עצמי. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="dg-col">{w.row(w.mat("rc", AX, size=44), w.mat("rcv", a, size=44), "=5", w.mat("rcv2", a, size=44), size=44)}</div>',
   panel=st.card("r-1", "rule", "🔑 $A\\vec v=\\lambda\\vec v$, $\\ \\vec v\\neq\\vec 0$")
         + st.card("r-2", "rule", "🔑 מחשבים $A\\vec v$")
         + st.card("r-3", "rule", "🔑 אותה כפולה בכל הרכיבים: זה $\\lambda$")
         + st.card("r-4", "trap", "⚠️ יחסים שונים: לא וקטור עצמי"))

VIDEO = Video("D01", "diagonalization", "וקטור עצמי וערך עצמי", [title, idea, ex1, ex2, exam, recap], bank={})
