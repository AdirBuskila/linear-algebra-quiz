# -*- coding: utf-8 -*-
"""D08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py D08). Boss walkthrough.

Source: courses/diagonalization/C08.js (boss: true). The boss quiz bankIds (22B-A-Q3c, 23A-A-Q3c, 24A-A-Q3c,
25A-B-Q3b, 23B-B-Q1a, 23B-B-Q1d) are never solved here. Walkthrough of three fresh exam parts (open, bank key None):
  20A-A-Q3c  eigenvalues/eigenvectors of A=(1 1 -1; 1 1 1; 1 1 1): R2 - R3 pulls out lambda; 0, 1, 2
  20A-A-Q3d  P, D with D = P^-1 A P for the same A (P=(-1 -1 0; 1 1 1; 0 1 1), D=diag(0,1,2), AP=PD)
  25B-A-Q3c  B=(7 0 1; 0 6 0; 1 0 7): lambda=6 double with geometric 2, P, D, PD=BP
Traps are the bank's pitfalls: the lost factor lambda after the row subtraction, rows instead of columns in P,
"6 is double so not diagonalizable", and the column order of P vs D.
Avoided: 22A-A-c3b (= 24A-A-Q3c, a boss item), 23A-B-Q3c (= 22B-A-Q3c + I). No new worked example (boss).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as w

S, L = sp.Matrix, w.L
I3 = sp.eye(3)
# ---------------------------------------------------------------- 20A-A-Q3c
Q1, Q2, Q3 = BANK["20A-A-Q3c"], BANK["20A-A-Q3d"], BANK["25B-A-Q3c"]
assert Q1["contextId"] == Q2["contextId"] == "20A-A-c3b" and Q3.get("contextId") is None
assert all(q.get("correctId") is None for q in (Q1, Q2, Q3))
A = S([[1, 1, -1], [1, 1, 1], [1, 1, 1]])
MA = L * I3 - A
assert MA == S([[L - 1, -1, 1], [-1, L - 1, -1], [-1, -1, L - 1]])
MA2 = MA.copy(); MA2[1, :] = MA[1, :] - MA[2, :]
assert MA2.row(1) == S([[0, L, -L]]) and MA2.det() == MA.det()            # R2 - R3 keeps the determinant
MA3 = MA2.copy(); MA3[1, :] = MA2[1, :] / L
assert MA3 == S([[L - 1, -1, 1], [0, 1, -1], [-1, -1, L - 1]]) and sp.expand(L * MA3.det() - MA.det()) == 0
t1 = (L - 1) * S([[1, -1], [-1, L - 1]]).det()
t3 = (-1) * (-1) ** (2 + 0) * S([[-1, 1], [1, -1]]).det()
assert sp.expand(t1 + t3 - MA3.det()) == 0 and S([[-1, 1], [1, -1]]).det() == 0
assert sp.factor(MA.det()) == L * (L - 1) * (L - 2)
VA = {0: S([-1, 1, 0]), 1: S([-1, 1, 1]), 2: S([0, 1, 1])}
for l, v in VA.items():
    assert w.is_eig(A, v, l) and w.kernel_basis(l * I3 - A)[0] in (v, -v)
assert A * VA[1] == VA[1] and A * VA[2] == S([0, 2, 2])
# ---------------------------------------------------------------- 20A-A-Q3d
PA = S.hstack(VA[0], VA[1], VA[2])
DA = sp.diag(0, 1, 2)
assert PA == S([[-1, -1, 0], [1, 1, 1], [0, 1, 1]]) and PA.det() == 1
assert A * PA == PA * DA == S([[0, -1, 0], [0, 1, 2], [0, 1, 2]])
assert A * PA.T != PA.T * DA                                              # rows instead of columns: wrong
assert "0&-1&0" in Q2["solution"].replace(" ", "")
# ---------------------------------------------------------------- 25B-A-Q3c
B = S([[7, 0, 1], [0, 6, 0], [1, 0, 7]])
MB = L * I3 - B
assert MB.row(1) == S([[0, L - 6, 0]])
assert sp.expand(S([[L - 7, -1], [-1, L - 7]]).det()) == sp.expand((L - 7) ** 2 - 1) == L**2 - 14 * L + 48
assert sp.factor(MB.det()) == (L - 8) * (L - 6) ** 2
M6 = 6 * I3 - B
assert M6 == S([[-1, 0, -1], [0, 0, 0], [-1, 0, -1]]) and w.rank(M6) == 1 and 3 - w.rank(M6) == 2
PB = S([[-1, 0, 1], [0, 1, 0], [1, 0, 1]])
DB = sp.diag(6, 6, 8)
assert w.is_eig(B, PB[:, 0], 6) and w.is_eig(B, PB[:, 1], 6) and w.is_eig(B, PB[:, 2], 8) and PB.det() != 0
assert PB * DB == B * PB == S([[-6, 0, 8], [0, 6, 0], [6, 0, 8]])
assert "6" in Q3["pitfalls"][0] and B.is_diagonalizable()

# ---------------------------------------------------------------- stage pieces
XA0 = w.mat("xa", MA, size=36, kind="d", gap=24)
XA1 = w.mat("xa1", MA2, size=36, kind="d", gap=24, hidden=True)
XA2 = w.row("\\lambda", w.mat("xa2", MA3, size=36, kind="d", gap=24), size=36, pfx="xa2w", hidden=True)
XA = w.stack("xas", [f'<div id="xa0w">{XA0}</div>', XA1, XA2])
XAP = ('<div id="xap" class="dg-big h" style="font-size:36px">$\\lambda\\left[(\\lambda-1)(\\lambda-2)+(-1)\\cdot0\\right]'
       '=\\lambda(\\lambda-1)(\\lambda-2)$</div>')
XQ = w.row(w.mat("xq", PA, size=38), w.mat("xqd", DA, size=38), size=38, pfx="xqw", hidden=True)
XQC = w.row("AP=PD=", w.mat("xqc", A * PA, size=38), size=38, pfx="xqcw", hidden=True)
XB = w.mat("xb", MB, size=36, kind="d", gap=24)
XBP = ('<div id="xbp" class="dg-big h" style="font-size:36px">$(\\lambda-6)\\left[(\\lambda-7)^2-1\\right]'
       '=(\\lambda-6)^2(\\lambda-8)$</div>')
XB6 = w.mat("xb6", M6, size=38, hidden=True)
XBR = w.row(w.mat("xbp", PB, size=36), w.mat("xbd", DB, size=36), size=36, pfx="xbpw", hidden=True)
XBC = w.row("PD=BP=", w.mat("xbc", B * PB, size=36), size=36, pfx="xbcw", hidden=True)

STEM1 = ('<div class="qstem"><span class="qid">20A-A-Q3c · 20A-A-Q3d</span>נתונה $A=\\begin{pmatrix}1&1&-1\\\\1&1&1\\\\1&1&1\\end{pmatrix}$. '
         'מצאו את הערכים והווקטורים העצמיים, ו-$P,D$ עם $D=P^{-1}AP$.</div>')
STEM3 = ('<div class="qstem"><span class="qid">25B-A-Q3c</span>נתונה $B=\\begin{pmatrix}7&0&1\\\\0&6&0\\\\1&0&7\\end{pmatrix}$. '
         'האם $B$ ניתנת לליכסון? אם כן, מצאו $P$ הפיכה ו-$D$ אלכסונית עם $PD=BP$, והראו שהשוויון מתקיים.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("הגענו לשלב הבוס של פרק הליכסון. כאן כל השאלות מבחינות אמיתיות."),
    P("נעבור יחד על שלוש שאלות ממבחנים, שלא מופיעות בשלב עצמו, ונראה את המתכון המלא בפעולה."),
    P("ובכל אחת נעצור על המלכודת שלה.", hold=0.4),
], stage='<div class="kicker">D08 · ליכסון · בוס</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שאלות ליכסון והוכחות על ערכים עצמיים מבחינות קודמות.</p>', layout="title")

plan = Scene("plan", "המתכון", [
    P("תזכורת קצרה. שלב ראשון: הפולינום האופייני, עם פיתוח לפי שורה או עמודה עם אפסים.", do=show("m-1")),
    P("שני: לכל ערך עצמי מוצאים מרחב עצמי, ואת המימד שלו.", do=show("m-2")),
    P("שלישי: משווים ריבוי גיאומטרי לאלגברי. אם הם שונים, אי אפשר ללכסן.", do=show("m-3")),
    P("ורביעי: בונים את $P$ ואת $D$ באותו סדר, ובודקים בשני האגפים.",
      say="ורביעי: בונים את פִּי ואת דִּי באותו סדר, ובודקים בשני האגפים.", do=show("m-4"), hold=0.4),
], stage='<div class="dg-col"><div class="dg-big">$AP=PD$</div></div>',
   panel=st.card("m-1", "rule", "🔑 (1) $p(\\lambda)=\\det(\\lambda I-A)$")
         + st.card("m-2", "rule", "🔑 (2) מרחב עצמי ומימד לכל ערך")
         + st.card("m-3", "rule", "🔑 (3) גיאומטרי = אלגברי?")
         + st.card("m-4", "rule", "🔑 (4) $P,D$ באותו סדר; בודקים $AP=PD$"))

q1 = Scene("q1", "שאלה ראשונה", [
    P("השאלה הראשונה: כל הערכים והווקטורים העצמיים של המטריצה הזו. כאן אין אף אפס לפתח לפיו."),
    P("אבל השורות השנייה והשלישית דומות מאוד. מחסירים את השלישית מהשנייה. פעולה כזו לא משנה את הדטרמיננטה.",
      do=show("xa-row-1", "xa-row-2")),
    P("השורה השנייה הופכת לאפס, $\\lambda$, מינוס $\\lambda$. ואפשר להוציא ממנה את $\\lambda$ כגורם.",
      say="השורה השנייה הופכת לאפס, למדא, מינוס למדא. ואפשר להוציא ממנה את למדא כגורם.",
      do=hide("xa0w") + show("xa1", "xa1-row-1")),
    P("עכשיו מפתחים לפי העמודה הראשונה. שני מחוברים, והשני מתאפס.", do=hide("xa1") + show("xa2w", "xa2-col-0")),
    P("נשאר $\\lambda$ כפול $\\lambda$ פחות אחת, כפול $\\lambda$ פחות שתיים. הערכים: אפס, אחת ושתיים.",
      say="נשאר למדא, כפול למדא פחות אחת, כפול למדא פחות שתיים. הערכים: אפס, אחת ושתיים.",
      do=hide("xa2-col-0") + show("xap", "a-1")),
    P("המלכודת: לשכוח את הגורם $\\lambda$ שהוצאנו, ולאבד את הערך העצמי אפס.",
      say="המלכודת: לשכוח את הגורם למדא שהוצאנו, ולאבד את הערך העצמי אפס.", do=show("a-t")),
    P("הוקטורים: לאפס, מינוס אחת, אחת, אפס. לאחת, מינוס אחת, אחת, אחת. ולשתיים, אפס, אחת, אחת.", do=show("a-2")),
    P("בדיקה אחת לדוגמה: $A$ שולחת את אפס, אחת, אחת לאפס, שתיים, שתיים. פי שתיים.",
      say="בדיקה אחת לדוגמה: אֵיי שולחת את אפס, אחת, אחת, לאפס, שתיים, שתיים. פי שתיים."),
    P("והסעיף הבא של אותה שאלה: למצוא $P$ ו-$D$. שלושה ערכים שונים, ולכן אפשר ללכסן.",
      say="והסעיף הבא של אותה שאלה: למצוא פִּי ודִּי. שלושה ערכים שונים, ולכן אפשר ללכסן.",
      do=hide("xa2w", "xap") + show("xqw")),
    P("הוקטורים נכנסים כ**עמודות**, באותו סדר כמו אפס, אחת, שתיים על האלכסון.",
      do=show("xq-col-0", "xq-col-1", "xq-col-2", "a-3")),
    P("והבדיקה: $AP$ ו-$PD$ שתיהן אפס, מינוס אחת, אפס; אפס, אחת, שתיים; אפס, אחת, שתיים.",
      say="והבדיקה: אֵיי פִּי ופִּי דִּי שתיהן: אפס, מינוס אחת, אפס; אפס, אחת, שתיים; אפס, אחת, שתיים.",
      do=hide("xq-col-0", "xq-col-1", "xq-col-2") + show("xqcw")),
    P("ומי שכותב את הוקטורים כשורות של $P$ מקבל מטריצה שלא מקיימת את השוויון.",
      say="ומי שכותב את הוקטורים כשורות של פִּי מקבל מטריצה שלא מקיימת את השוויון.", do=show("a-t2"), hold=0.5),
], stage=f'<div class="dg-col">{XA}{XAP}{XQ}{XQC}</div>',
   panel=STEM1
         + st.card("a-1", "ex", "$\\lambda=0,\\ 1,\\ 2$")
         + st.card("a-t", "trap", "⚠️ לא לאבד את הגורם $\\lambda$")
         + st.card("a-2", "plain", "$(-1,1,0)^T,\\ (-1,1,1)^T,\\ (0,1,1)^T$")
         + st.card("a-3", "rule", "🔑 $D=\\mathrm{diag}(0,1,2)$")
         + st.card("a-t2", "trap", "⚠️ וקטורים כעמודות, לא כשורות"))

q3 = Scene("q3", "שאלה שנייה", [
    P("השאלה השנייה: האם המטריצה ניתנת לליכסון, ואם כן, למצוא $P$ ו-$D$ ולהראות שהשוויון מתקיים.",
      say="השאלה השנייה: האם המטריצה ניתנת לליכסון, ואם כן, למצוא פִּי ודִּי ולהראות שהשוויון מתקיים."),
    P("בשורה השנייה יש רק איבר אחד, $\\lambda$ פחות שש, על האלכסון. מפתחים לפיה.",
      say="בשורה השנייה יש רק איבר אחד, למדא פחות שש, על האלכסון. מפתחים לפיה.", do=show("xb-row-1")),
    P("$\\lambda$ פחות שבע בריבוע, פחות אחת, מתפרק לשש ולשמונה. ושש מופיע פעמיים.",
      say="למדא פחות שבע בסוגריים בריבוע, פחות אחת, מתפרק לשש ולשמונה. ושש מופיע פעמיים.",
      do=hide("xb-row-1") + show("xbp", "b-1")),
    P("המלכודת של השאלה: לקבוע מיד שאי אפשר ללכסן, רק כי שש כפול. צריך לבדוק.", do=show("b-t")),
    P("ב-$6I-B$ השורה הראשונה והשלישית זהות, והאמצעית אפס. הדרגה אחת.",
      say="בשש אַיי פחות בִּי השורה הראשונה והשלישית זהות, והאמצעית אפס. הדרגה אחת.",
      do=hide("xb", "xbp") + show("xb6", "xb6-row-0", "xb6-row-2")),
    P("הריבוי הגיאומטרי שתיים, שווה לאלגברי. לכן $B$ ניתנת לליכסון.",
      say="הריבוי הגיאומטרי שתיים, שווה לאלגברי. לכן בִּי ניתנת לליכסון.",
      do=hide("xb6-row-0", "xb6-row-2") + show("b-2")),
    P("לשש: מינוס אחת, אפס, אחת, וגם אפס, אחת, אפס. ולשמונה: אחת, אפס, אחת.", do=show("b-3")),
    P("$P$ מהוקטורים, ו-$D$ באותו סדר: שש, שש, שמונה.",
      say="פִּי מהוקטורים, ודִּי באותו סדר: שש, שש, שמונה.", do=hide("xb6") + show("xbpw")),
    P("ומראים שהשוויון מתקיים: מחשבים את $PD$ ואת $BP$, ושתיהן יוצאות אותה מטריצה.",
      say="ומראים שהשוויון מתקיים: מחשבים את פִּי דִּי ואת בִּי פִּי, ושתיהן יוצאות אותה מטריצה.",
      do=show("xbcw", "b-4")),
    P("העמודה האחרונה, שמונה, אפס, שמונה, היא שמונה פעמים הוקטור של שמונה. בדיוק כמו שצריך.",
      do=show("xbc-col-2"), hold=0.5),
], stage=f'<div class="dg-col">{XB}{XBP}{XB6}{XBR}{XBC}</div>',
   panel=STEM3
         + st.card("b-1", "ex", "$\\lambda=6,\\ 6,\\ 8$")
         + st.card("b-t", "trap", "⚠️ ערך כפול לא אומר שאי אפשר ללכסן")
         + st.card("b-2", "rule", "🔑 $\\mathrm{rank}(6I-B)=1$: גיאומטרי $2$")
         + st.card("b-3", "plain", "$P=\\begin{pmatrix}-1&0&1\\\\0&1&0\\\\1&0&1\\end{pmatrix},\\ D=\\mathrm{diag}(6,6,8)$")
         + st.card("b-4", "rule", "🔑 $PD=BP$ ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום השלב: כשאין אפסים, פעולת שורה על הדטרמיננטה יכולה ליצור אותם. רק לא לאבד גורם.", do=show("r-1")),
    P("ערך כפול לא מכריע לבד: מחשבים את הדרגה.", do=show("r-2")),
    P("הוקטורים כעמודות של $P$, באותו סדר כמו $D$.",
      say="הוקטורים כעמודות של פִּי, באותו סדר כמו דִּי.", do=show("r-3")),
    P("ותמיד בודקים בשני האגפים. בהצלחה בשלב הבוס!", do=show("r-4"), hold=0.6),
], stage='<div class="dg-col"><div class="dg-big">$AP=PD$</div></div>',
   panel=st.card("r-1", "trap", "⚠️ הוצאתם גורם? הוא נשאר בפולינום")
         + st.card("r-2", "trap", "⚠️ ערך כפול: מחשבים דרגה")
         + st.card("r-3", "rule", "🔑 עמודות $P$ ↔ אלכסון $D$")
         + st.card("r-4", "rule", "🔑 בודקים $AP=PD$"))

VIDEO = Video("D08", "diagonalization", "בוס: שאלות מבחן אמיתיות", [title, plan, q1, q3, recap],
              bank={"20A-A-Q3c": None, "20A-A-Q3d": None, "25B-A-Q3c": None})
