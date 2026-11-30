# -*- coding: utf-8 -*-
"""D05 · ריבוי אלגברי וגיאומטרי: מתי מלכסנים — video script (build: tools/video/vid.py D05).

Source: courses/diagonalization/C05.js (lesson + goal). Exam anchor: 23B-B-Q3c (B=(1 2 1; -3 6 1; 0 0 4): lambda=4
is double with geometric multiplicity 2 -> diagonalizable; P=(1 2 1;1 3 0;0 0 3), D=diag(3,4,4), PD=BP checked), an
open part (bank key None) that no guided quiz uses. Traps from the bank's pitfalls: the row-3 expansion, and the
column order of P vs D.
Avoided on purpose: every C05 quiz matrix ((3 1 0;0 3 0;0 0 5), (2 0 0;0 2 0;1 0 5), (5 1;0 5), (5 0;0 5),
(5 1;0 6), (0 1;1 0)) and the lesson matrices (1 1;0 1), 2I.
Worked examples (new): (4 0 1; 2 3 2; 1 0 4) (its eigenvalues 3,3,5 come from D04): rank(3I-A)=1 -> geometric 2,
diagonalizable; (1 1 0; 0 1 1; 0 0 2): lambda=1 algebraic 2, rank(I-A)=2 -> geometric 1, not diagonalizable.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as w

S, L = sp.Matrix, w.L
I3 = sp.eye(3)
# ---------------------------------------------------------------- example 1: diagonalizable
A = S([[4, 0, 1], [2, 3, 2], [1, 0, 4]])
assert sp.factor(w.charpoly(A)) == (L - 5) * (L - 3) ** 2
M3 = 3 * I3 - A
assert M3 == S([[-1, 0, -1], [-2, 0, -2], [-1, 0, -1]]) and w.rank(M3) == 1 and 3 - w.rank(M3) == 2
assert M3.row(1) == 2 * M3.row(0) and M3.row(2) == M3.row(0)
assert 3 - w.rank(5 * I3 - A) == 1 and A.is_diagonalizable()

# ---------------------------------------------------------------- example 2: not diagonalizable
C = S([[1, 1, 0], [0, 1, 1], [0, 0, 2]])
assert sp.factor(w.charpoly(C)) == (L - 2) * (L - 1) ** 2
assert sp.expand((L * I3 - C).det() - (L - 1) * (L - 1) * (L - 2)) == 0               # triangular: product of the diagonal
N1 = I3 - C
assert N1 == S([[0, -1, 0], [0, 0, -1], [0, 0, -1]]) and w.rank(N1) == 2 and 3 - w.rank(N1) == 1
assert w.kernel_basis(N1) == [S([1, 0, 0])] and not C.is_diagonalizable()

# ---------------------------------------------------------------- exam 23B-B-Q3c
Q = BANK["23B-B-Q3c"]
assert Q.get("contextId") is None and "PD=BP" in Q["question"] and Q.get("correctId") is None
B = S([[1, 2, 1], [-3, 6, 1], [0, 0, 4]])
MB = L * I3 - B
assert MB.row(2) == S([[0, 0, L - 4]])
mb = MB[:2, :2]
assert sp.expand(mb.det()) == sp.expand((L - 1) * (L - 6) + 6) == L**2 - 7 * L + 12
assert sp.factor(MB.det()) == (L - 3) * (L - 4) ** 2
M4 = 4 * I3 - B
assert M4 == S([[3, -2, -1], [3, -2, -1], [0, 0, 0]]) and w.rank(M4) == 1 and 3 - w.rank(M4) == 2
M3B = 3 * I3 - B
assert w.rank(M3B) == 2
P_ = S([[1, 2, 1], [1, 3, 0], [0, 0, 3]])
D_ = sp.diag(3, 4, 4)
assert w.is_eig(B, P_[:, 0], 3) and w.is_eig(B, P_[:, 1], 4) and w.is_eig(B, P_[:, 2], 4)
assert P_.det() != 0 and B * P_ == P_ * D_ == S([[3, 8, 4], [3, 12, 0], [0, 0, 12]])
assert P_.det() == 3
# 3x - 2y - z = 0: y=3, z=0 -> x=2 ; y=0, z=3 -> x=1
assert 3 * 2 - 2 * 3 - 0 == 0 and 3 * 1 - 0 - 3 == 0

# ---------------------------------------------------------------- stage pieces
XA = w.mat("ka", M3, size=44)
XC = w.mat("kc", N1, size=44)
XM = w.stack("km", [f'<div id="km-a" class="h">{w.row(w.mat("kaa", A, size=40), ("kaa-ar", "\\Rightarrow"), XA, size=40)}</div>',
                    f'<div id="km-c" class="h">{w.row(w.mat("kcc", C, size=40), ("kcc-ar", "\\Rightarrow"), XC, size=40)}</div>'])
TAB = '<div id="tb" class="dg-tag h" style="font-size:38px">גיאומטרי: לפחות 1, ולכל היותר האלגברי</div>'
XB = w.mat("xb", MB, size=36, kind="d", gap=24)
XB1 = ('<div id="xb1" class="dg-big h" style="font-size:36px">$(\\lambda-4)\\left[(\\lambda-1)(\\lambda-6)+6\\right]'
       '=(\\lambda-3)(\\lambda-4)^2$</div>')
X4 = w.mat("x4", M4, size=38, hidden=True)
XPD = w.row(w.mat("xpd", B * P_, size=36, hidden=True), size=36)

STEM = ('<div class="qstem"><span class="qid">23B-B-Q3c</span>נתונה $B=\\begin{pmatrix}1&2&1\\\\-3&6&1\\\\0&0&4\\end{pmatrix}$. '
        'האם $B$ ניתנת לליכסון? אם כן, מצאו $P$ הפיכה ו-$D$ אלכסונית עם $PD=BP$, ובדקו.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נענה על השאלה המרכזית של הפרק: מתי אפשר ללכסן מטריצה?"),
    P("נכיר שני מספרים לכל ערך עצמי, ריבוי אלגברי וריבוי גיאומטרי, ונשווה ביניהם."),
    P("ובסוף נכריע בשאלה ממבחן עם ערך עצמי כפול.", hold=0.4),
], stage='<div class="kicker">D05 · ליכסון</div><h1>ריבוי אלגברי וגיאומטרי: מתי מלכסנים</h1>'
         '<p>לחשב ריבוי אלגברי וגיאומטרי ולקבוע אם מטריצה ניתנת לליכסון.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("ללכסן מטריצה מסדר שלוש פירושו למצוא שלושה וקטורים עצמיים בלתי תלויים. הם יהיו העמודות של $P$.",
      say="ללכסן מטריצה מסדר שלוש פירושו למצוא שלושה וקטורים עצמיים בלתי תלויים. הם יהיו העמודות של פִּי.",
      do=show("i-0")),
    P("לכל ערך עצמי יש שני מספרים. **ריבוי אלגברי**: כמה פעמים הוא שורש של הפולינום האופייני.", do=show("i-1")),
    P("**ריבוי גיאומטרי**: מימד המרחב העצמי שלו. מחשבים אותו כסדר המטריצה, פחות הדרגה של $\\lambda I-A$.",
      say="ריבוי גיאומטרי: מימד המרחב העצמי שלו. מחשבים אותו כסדר המטריצה, פחות הדרגה של למדא אַיי פחות אֵיי.",
      do=show("i-2")),
    P("תמיד הגיאומטרי לפחות אחת, ולכל היותר האלגברי.", do=show("tb")),
    P("והקריטריון: אפשר ללכסן בדיוק כשלכל ערך עצמי, הריבוי הגיאומטרי שווה לאלגברי.", do=show("i-3")),
    P("לכן ערך עצמי פשוט, שמופיע פעם אחת, אף פעם לא מפריע. את מה שצריך לבדוק יש רק בערכים הכפולים.", hold=0.4),
], stage=f'<div class="dg-col">{TAB}</div>',
   panel=st.card("i-0", "plain", "ליכסון: $n$ וקטורים עצמיים בלתי תלויים")
         + st.card("i-1", "ex", "אלגברי: הריבוי של $\\lambda$ כשורש של $p$")
         + st.card("i-2", "ex", "גיאומטרי: $n-\\mathrm{rank}(\\lambda I-A)$")
         + st.card("i-3", "rule", "🔑 ניתנת לליכסון $\\iff$ גיאומטרי = אלגברי לכל ערך עצמי"))

ex1 = Scene("ex1", "ערך כפול שעובד", [
    P("נחזור למטריצה מהרמה הקודמת. הערכים העצמיים שלה: שלוש, שלוש וחמש.", do=show("km-a", "a-1")),
    P("לחמש ריבוי אלגברי אחת, ולכן הכול בסדר איתו. בודקים רק את שלוש."),
    P("מציבים: $3I-A$. כל שלוש השורות הן כפולות של מינוס אחת, אפס, מינוס אחת.",
      say="מציבים: שלוש אַיי פחות אֵיי. כל שלוש השורות הן כפולות של מינוס אחת, אפס, מינוס אחת.",
      do=show("ka-row-0", "ka-row-1", "ka-row-2")),
    P("לכן הדרגה אחת, והריבוי הגיאומטרי הוא שלוש פחות אחת: שתיים.",
      do=hide("ka-row-0", "ka-row-1", "ka-row-2") + show("a-2")),
    P("שתיים שווה לאלגברי. לכן המטריצה ניתנת לליכסון, למרות הערך הכפול.", do=show("a-3"), hold=0.4),
], stage=f'<div class="dg-col">{XM}</div>',
   panel=st.card("a-1", "ex", "$\\lambda=3,3,5$")
         + st.card("a-2", "plain", "$\\mathrm{rank}(3I-A)=1$: גיאומטרי $3-1=2$")
         + st.card("a-3", "rule", "🔑 $2=2$: ניתנת לליכסון"))

ex2 = Scene("ex2", "ערך כפול שנכשל", [
    P("ועכשיו מטריצה אחרת: אחת, אחת, אפס; אפס, אחת, אחת; אפס, אפס, שתיים.", do=hide("km-a") + show("km-c")),
    P("מתחת לאלכסון יש רק אפסים, אז הדטרמיננטה של $\\lambda I-A$ היא מכפלת האלכסון.",
      say="מתחת לאלכסון יש רק אפסים, אז הדטרמיננטה של למדא אַיי פחות אֵיי היא מכפלת האלכסון.", do=show("b-1")),
    P("הערך אחת כפול: ריבוי אלגברי שתיים."),
    P("מציבים: $I-A$. יש בה שתי שורות שאינן כפולה זו של זו, ולכן הדרגה שתיים.",
      say="מציבים: אַיי פחות אֵיי. יש בה שתי שורות שאינן כפולה זו של זו, ולכן הדרגה שתיים.",
      do=show("kc-row-0", "kc-row-1")),
    P("הריבוי הגיאומטרי: שלוש פחות שתיים, אחת. וזה פחות מהאלגברי.",
      do=hide("kc-row-0", "kc-row-1") + show("b-2")),
    P("לערך אחת יש רק כיוון אחד של וקטורים עצמיים, ולכן המטריצה **אינה** ניתנת לליכסון.", do=show("b-3")),
    P("והמלכודת: ערך כפול לבדו לא מכריע לשום כיוון. בשתי הדוגמאות היה ערך כפול, והתשובות הפוכות.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="dg-col">{XM}</div>',
   panel=st.card("b-1", "ex", "$p(\\lambda)=(\\lambda-1)^2(\\lambda-2)$")
         + st.card("b-2", "plain", "$\\mathrm{rank}(I-A)=2$: גיאומטרי $1<2$")
         + st.card("b-3", "rule", "🔑 לא ניתנת לליכסון")
         + st.card("b-t", "trap", "⚠️ ערך כפול? חייבים לחשב את הדרגה"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: האם המטריצה ניתנת לליכסון, ואם כן, למצוא $P$ ו-$D$ ולבדוק.",
      say="שאלה ממבחן: האם המטריצה ניתנת לליכסון, ואם כן, למצוא פִּי ודִּי ולבדוק."),
    P("בשורה השלישית יש שני אפסים. מפתחים לפיה, ונשארת דטרמיננטה מסדר שתיים.", do=show("xb-row-2")),
    P("$\\lambda$ פחות אחת כפול $\\lambda$ פחות שש, ועוד שש. זה מתפרק לשלוש ולארבע.",
      say="למדא פחות אחת, כפול למדא פחות שש, ועוד שש. זה מתפרק לשלוש ולארבע.",
      do=hide("xb-row-2") + show("xb1")),
    P("הערכים: שלוש, וארבע פעמיים. הערך ארבע כפול, אז בודקים אותו.", do=show("x-1")),
    P("ב-$4I-B$ שתי השורות הראשונות זהות, והשלישית אפס. הדרגה אחת.",
      say="בארבע אַיי פחות בִּי שתי השורות הראשונות זהות, והשלישית אפס. הדרגה אחת.",
      do=hide("xb", "xb1") + show("x4", "x4-row-0", "x4-row-1")),
    P("הגיאומטרי שתיים, שווה לאלגברי. לכן $B$ ניתנת לליכסון.",
      say="הגיאומטרי שתיים, שווה לאלגברי. לכן בִּי ניתנת לליכסון.",
      do=hide("x4-row-0", "x4-row-1") + show("x-2")),
    P("מהמשוואה שלוש $x$ פחות שתיים $y$ פחות $z$: שני וקטורים, שתיים, שלוש, אפס, וגם אחת, אפס, שלוש.",
      say="מהמשוואה שלוש אִקְס פחות שתיים וַואי פחות זֶד שווה אפס: שני וקטורים. שתיים, שלוש, אפס, וגם אחת, אפס, שלוש."),
    P("ולשלוש יוצא אחת, אחת, אפס. בונים את $P$, ו-$D$ באותו סדר: שלוש, ארבע, ארבע.",
      say="ולשלוש יוצא אחת, אחת, אפס. בונים את פִּי, ודִּי באותו סדר: שלוש, ארבע, ארבע.", do=show("x-3")),
    P("בדיקה: מחשבים את שני האגפים, $BP$ ו-$PD$, ומקבלים את אותה מטריצה.",
      say="בדיקה: מחשבים את שני האגפים, בִּי פִּי ופִּי דִּי, ומקבלים את אותה מטריצה.", do=hide("x4") + show("xpd", "x-4")),
    P("והמלכודת: לסדר את העמודות של $P$ בסדר אחר מהאלכסון של $D$. אז השוויון נשבר.",
      say="והמלכודת: לסדר את העמודות של פִּי בסדר אחר מהאלכסון של דִּי. אז השוויון נשבר.", do=show("x-t"), hold=0.5),
], stage=f'<div class="dg-col">{XB}{XB1}{X4}{XPD}</div>',
   panel=STEM
         + st.card("x-1", "ex", "$\\lambda=3,\\ 4,\\ 4$")
         + st.card("x-2", "rule", "🔑 $\\mathrm{rank}(4I-B)=1$: גיאומטרי $2$ = אלגברי $2$")
         + st.card("x-3", "plain", "$P=\\begin{pmatrix}1&2&1\\\\1&3&0\\\\0&0&3\\end{pmatrix},\\ D=\\mathrm{diag}(3,4,4)$")
         + st.card("x-4", "rule", "🔑 $BP=PD$ ✓")
         + st.card("x-t", "trap", "⚠️ עמודה $j$ של $P$ ↔ איבר $j$ של $D$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ריבוי אלגברי הוא ריבוי השורש בפולינום האופייני.", do=show("r-1")),
    P("ריבוי גיאומטרי הוא סדר המטריצה פחות הדרגה של $\\lambda I-A$.",
      say="ריבוי גיאומטרי הוא סדר המטריצה פחות הדרגה של למדא אַיי פחות אֵיי.", do=show("r-2")),
    P("ניתנת לליכסון בדיוק כששניהם שווים לכל ערך עצמי.", do=show("r-3")),
    P("וערך כפול לא מכריע לבד: תמיד מחשבים את הדרגה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="dg-col"><div class="dg-tag" style="font-size:38px">גיאומטרי = אלגברי, לכל ערך עצמי</div></div>',
   panel=st.card("r-1", "rule", "🔑 אלגברי: ריבוי השורש")
         + st.card("r-2", "rule", "🔑 גיאומטרי: $n-\\mathrm{rank}(\\lambda I-A)$")
         + st.card("r-3", "rule", "🔑 שווים לכל ערך עצמי $\\iff$ ליכסון")
         + st.card("r-4", "trap", "⚠️ ערך כפול לא מכריע לבד"))

VIDEO = Video("D05", "diagonalization", "ריבוי אלגברי וגיאומטרי: מתי מלכסנים", [title, idea, ex1, ex2, exam, recap],
              bank={"23B-B-Q3c": None})
