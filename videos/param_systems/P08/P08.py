# -*- coding: utf-8 -*-
"""P08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py P08).

Source: courses/param_systems/C08.js (boss: lesson recipe + goal). A walkthrough of three fresh exam parts, no new
worked example; none of them is a boss item (22B-A-Q2a/b, 24A-A-Q2b, 25B-A-Q2b/c, 25A-A-Q2c are never shown):
  23B-B-Q2a  ax+y+z=2, x+y+2z=5, x-y+az=a+1: unique solution iff a != 0,-1, as a function of a:
             x=-2/(a+1), y=3(a-1)/(a+1), z=(a+5)/(a+1) (last row (0 0 -a(a+1) | -a(a+5)), no division by a)
  23B-B-Q2c  same system, a=0: infinitely many, (3,2,0)+t(-1,-1,1)
  21B-B-Q2b  2x+2y+(3-k^2)z=3-k, x+(k+1)y+kz=1-k, 3x+3y-k^2z=3-k: echelon (1 k+1 k|1-k; 0 -3k -k^2-3k|2k;
             0 0 9-k^2|3-k): k=0 and k=3 infinitely many, k=-3 none, otherwise unique. Trap (bank pitfall): the
             pivot -3k of the SECOND row is also critical (k=0), not only the last row.
All three are open parts (bank key None). The elimination of 23B-B differs from the bank's (which divides by a+1):
here rows are swapped so every pivot used is a constant, and the result is checked against the bank's answer.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as w

a, k, t = sp.symbols("a k t")
x, y, z = sp.symbols("x y z")


def count(M, n):
    rA, rAb = M[:, :n].rank(), M.rank()
    return 0 if rA < rAb else (1 if rA == n else "inf")


# ---------------------------------------------------------------- 23B-B-Q2a / Q2c
Q1, Q2 = BANK["23B-B-Q2a"], BANK["23B-B-Q2c"]
assert Q1["contextId"] == Q2["contextId"] == "23B-B-c2"
assert Q1.get("correctId") is None and Q2.get("correctId") is None
X1 = [[a, 1, 1, 2], [1, 1, 2, 5], [1, -1, a, a + 1]]
E1 = (w.Elim(X1, 3).swap(0, 1).add(1, -a, 0).add(2, -1, 0).swap(1, 2).scale(2, 2).add(2, 1 - a, 1))
assert E1.states[3][0] == sp.Matrix([[1, 1, 2, 5], [0, 1 - a, 1 - 2 * a, 2 - 5 * a], [0, -2, a - 2, a - 4]])
assert E1.M[:2, :] == sp.Matrix([[1, 1, 2, 5], [0, -2, a - 2, a - 4]])
pa, qa = E1.M[2, 2], E1.M[2, 3]
assert E1.M[2, :2] == sp.Matrix([[0, 0]])
assert sp.expand(pa + a * (a + 1)) == 0 and sp.expand(qa + a * (a + 5)) == 0
assert sorted(sp.solve(pa, a)) == [-1, 0]
assert qa.subs(a, 0) == 0 and qa.subs(a, -1) == 4
M1 = sp.Matrix(X1)
assert count(M1.subs(a, 0), 3) == "inf" and count(M1.subs(a, -1), 3) == 0
assert all(count(M1.subs(a, v), 3) == 1 for v in (1, 2, -2, 5, sp.Rational(1, 2)))
S = sp.solve([a * x + y + z - 2, x + y + 2 * z - 5, x - y + a * z - a - 1], [x, y, z])
zf, yf, xf = (a + 5) / (a + 1), 3 * (a - 1) / (a + 1), -2 / (a + 1)
assert all(sp.simplify(S[v] - f) == 0 for v, f in ((x, xf), (y, yf), (z, zf)))
assert sp.simplify(((a - 2) * zf - (a - 4)) / 2 - yf) == 0          # back-substitution from -2y+(a-2)z=a-4
assert sp.simplify(5 - yf - 2 * zf - xf) == 0                         # from x+y+2z=5
assert (xf.subs(a, 1), yf.subs(a, 1), zf.subs(a, 1)) == (-1, 0, 3)  # the check shown on screen (a=1)
assert 1 * -1 + 0 + 3 == 2 and -1 + 0 + 6 == 5 and -1 - 0 + 3 == 2
sol1 = Q1["solution"].replace(" ", "")
assert "a(a+1)" in sol1 and "\\frac{a+5}{a+1}" in sol1
E0 = E1.M.subs(a, 0)
assert E0 == sp.Matrix([[1, 1, 2, 5], [0, -2, -2, -4], [0, 0, 0, 0]])
gen = sp.Matrix([3, 2, 0]) + t * sp.Matrix([-1, -1, 1])
assert (M1[:, :3].subs(a, 0) * gen).applyfunc(sp.expand) == M1[:, 3].subs(a, 0)
assert "(3,2,0)" in Q2["solution"].replace(" ", "")

# ---------------------------------------------------------------- 21B-B-Q2b
Q3 = BANK["21B-B-Q2b"]
assert Q3["contextId"] == "21B-B-c2" and Q3.get("correctId") is None
X3 = [[2, 2, 3 - k ** 2, 3 - k], [1, k + 1, k, 1 - k], [3, 3, -k ** 2, 3 - k]]
E3 = w.Elim(X3, 3).swap(0, 1).swap(1, 2).add(1, -3, 0).add(2, -2, 0).scale(2, 3).add(2, -2, 1)
assert E3.states[2][0] == sp.Matrix([[1, k + 1, k, 1 - k], [3, 3, -k ** 2, 3 - k], [2, 2, 3 - k ** 2, 3 - k]])
assert E3.M == sp.Matrix([[1, k + 1, k, 1 - k], [0, -3 * k, -k ** 2 - 3 * k, 2 * k], [0, 0, 9 - k ** 2, 3 - k]])
M3 = sp.Matrix(X3)
assert count(M3.subs(k, 0), 3) == "inf" and count(M3.subs(k, 3), 3) == "inf" and count(M3.subs(k, -3), 3) == 0
assert all(count(M3.subs(k, v), 3) == 1 for v in (1, -1, 2, 5, -4))
assert E3.M.subs(k, 0) == sp.Matrix([[1, 1, 0, 1], [0, 0, 0, 0], [0, 0, 9, 3]])   # k=0: zero row in the middle
assert E3.M[2, 3].subs(k, -3) == 6 and E3.M[2, 3].subs(k, 3) == 0
assert sp.factor(M3[:, :3].det()).free_symbols == {k}
assert sorted(sp.solve(M3[:, :3].det(), k)) == [-3, 0, 3]                       # the plan's det k(k-3)(k+3)
sol3 = Q3["solution"].replace(" ", "")
assert "k=0" in sol3 and "k=3" in sol3 and "k=-3" in sol3

# ---------------------------------------------------------------- stage pieces
MA = w.states("ma", E1, size=36)
MA0 = w.aug("m0", E0, 3, size=40, hidden=True, pivots=[(0, 0), (1, 1)])
MK = w.states("mk", E3, size=34)
RECIPE = w.cases("rp", [("1", "מדרגים בלי לחלק בפרמטר", ""),
                         ("2", "אפסי האיברים המובילים: ערכים קריטיים", ""),
                         ("3", "בכל ערך קריטי מציבים ובודקים את הצד הימני", ""),
                         ("4", "בשאר הערכים: פתרון יחיד", "")], size=32)
CA = w.cases("ca", [("a\\neq0,-1", "פתרון יחיד", "one"), ("a=-1", "אין פתרון", "none"),
                     ("a=0", "אינסוף פתרונות", "inf")], size=28)
CK = w.cases("ck", [("k=0", "אינסוף פתרונות", "inf"), ("k=3", "אינסוף פתרונות", "inf"),
                     ("k=-3", "אין פתרון", "none"), ("k\\neq0,\\pm3", "פתרון יחיד", "one")], size=28)

STEM1 = (f'<div class="qstem" style="font-size:30px"><span class="qid">{Q1["id"]}</span>'
         '<div dir="ltr" style="text-align:center;margin:2px 0">'
         '$\\begin{cases}ax+y+z=2\\\\x+y+2z=5\\\\x-y+az=a+1\\end{cases}$'
         '</div>עבור אילו $a$ יש פתרון יחיד? כתבו אותו כפונקציה של $a$.</div>')
STEM2 = (f'<div class="qstem" style="font-size:30px"><span class="qid">{Q2["id"]}</span>'
         'עבור איזה $a$ יש אינסוף פתרונות? הציגו אותם בצורה פרמטרית.</div>')
STEM3 = (f'<div class="qstem" style="font-size:28px"><span class="qid">{Q3["id"]}</span>'
         '<div dir="ltr" style="text-align:center;margin:2px 0">'
         '$\\begin{cases}2x+2y+(3-k^2)z=3-k\\\\x+(k+1)y+kz=1-k\\\\3x+3y-k^2z=3-k\\end{cases}$'
         '</div>סווגו לפי $k$: פתרון יחיד, אינסוף, או אין פתרון.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זו רמת הבוס: רק שאלות אמיתיות ממבחנים."),
    P("נפתור יחד שלושה סעיפים: פתרון כפונקציה של הפרמטר, פתרון כללי, וסיווג מלא."),
    P("קודם תזכורת קצרה של המתכון.", hold=0.4),
], stage='<div class="kicker">P08 · מערכות משוואות עם פרמטר</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>סיווג, פתרון כפונקציה של הפרמטר, ופתרון כללי, בשאלות מבחינות קודמות.</p>',
   layout="title")

recipe = Scene("recipe", "המתכון", [
    P("שלב ראשון: מדרגים, ולא מחלקים בביטוי עם פרמטר. מחליפים שורות כדי שבפינה יהיה מספר.", do=show("rp-0")),
    P("שלב שני: מסתכלים על כל האיברים המובילים. האפסים שלהם הם הערכים הקריטיים.", do=show("rp-1")),
    P("שלב שלישי: בכל ערך קריטי מציבים, ובודקים: סתירה, או שורת אפסים שלמה.", do=show("rp-2")),
    P("ובכל שאר הערכים יש פתרון יחיד. עכשיו לשאלות.", do=show("rp-3"), hold=0.4),
], stage=f'<div class="ps-col">{RECIPE}</div>', layout="full")

q1 = Scene("q1", "שאלה ראשונה", [
    P("שאלה ראשונה. הפרמטר $a$ יושב בפינה של השורה הראשונה. לא נחלק בו: נחליף שורות.",
      say="שאלה ראשונה. הפרמטר אֵיי יושב בפינה של השורה הראשונה. לא נחלק בו: נחליף שורות.",
      do=show("ma-s0", "ma-s0-c-0-0")),
    P("אחרי ההחלפה, בפינה יש אחת.", do=hide("ma-s0", "ma-s0-c-0-0") + show("ma-s1")),
    P("מהשנייה מחסירים $a$ פעמים את הראשונה, ומהשלישית את הראשונה.",
      say="מהשנייה מחסירים אֵיי פעמים את הראשונה, ומהשלישית את הראשונה.", do=hide("ma-s1") + show("ma-s3")),
    P("בשורה השנייה עומד אחת פחות $a$, ובשלישית מינוס שתיים. שוב מחליפים, כדי שהמספר יהיה מוביל.",
      say="בשורה השנייה עומד אחת פחות אֵיי, ובשלישית מינוס שתיים. שוב מחליפים, כדי שהמספר יהיה מוביל.",
      do=hide("ma-s3") + show("ma-s4")),
    P("מכפילים את השורה השלישית בשתיים, ומוסיפים לה אחת פחות $a$ פעמים את השנייה.",
      say="מכפילים את השורה השלישית בשתיים, ומוסיפים לה אחת פחות אֵיי פעמים את השנייה.",
      do=hide("ma-s4") + show("ma-s6", "ma-s6-row-2")),
    P("השורה האחרונה: מינוס $a$ כפול $a$ ועוד אחת, ומימין מינוס $a$ כפול $a$ ועוד חמש.",
      say="השורה האחרונה: מינוס אֵיי כפול אֵיי ועוד אחת, ומימין מינוס אֵיי כפול אֵיי ועוד חמש.",
      do=show("q-1")),
    P("הערכים הקריטיים: $a=0$ ו-$a=-1$. בכל ערך אחר, פתרון יחיד.",
      say="הערכים הקריטיים: אֵיי שווה אפס, ואֵיי שווה מינוס אחת. בכל ערך אחר, פתרון יחיד.",
      do=hide("ma-s6-row-2") + show("ca-0")),
    P("ב-$a=-1$ הצד הימני הוא ארבע: סתירה. וב-$a=0$ גם הוא מתאפס: אינסוף. נחזור אליו מיד.",
      say="באֵיי שווה מינוס אחת הצד הימני הוא ארבע: סתירה. ובאֵיי שווה אפס גם הוא מתאפס: אינסוף. נחזור אליו מיד.",
      do=show("ca-1", "ca-2")),
    P("עכשיו הפתרון. מצמצמים את מינוס $a$, וזה מותר כי כאן $a$ שונה מאפס: $z$ שווה $a$ ועוד חמש חלקי $a$ ועוד אחת.",
      say="עכשיו הפתרון. מצמצמים את מינוס אֵיי, וזה מותר כי כאן אֵיי שונה מאפס: זֶד שווה אֵיי ועוד חמש, חלקי אֵיי ועוד אחת.",
      do=show("q-2")),
    P("מהשורה השנייה, $y$ שווה שלוש כפול $a$ פחות אחת, חלקי $a$ ועוד אחת.",
      say="מהשורה השנייה, וַואי שווה שלוש, כפול אֵיי פחות אחת, חלקי אֵיי ועוד אחת.", do=show("q-3")),
    P("ומהראשונה, $x$ שווה מינוס שתיים חלקי $a$ ועוד אחת.",
      say="ומהראשונה, אִקְס שווה מינוס שתיים, חלקי אֵיי ועוד אחת.", do=show("q-4")),
    P("בדיקה מהירה ב-$a=1$: מינוס אחת, אפס, שלוש. מציבים בשלוש המשוואות, ומקבלים שתיים, חמש ושתיים.",
      say="בדיקה מהירה באֵיי שווה אחת: מינוס אחת, אפס, שלוש. מציבים בשלוש המשוואות, ומקבלים שתיים, חמש ושתיים.",
      hold=0.4),
], stage=f'<div class="ps-col">{MA}{CA}</div>',
   panel=STEM1
         + st.card("q-1", "plain", "$(0\\ \\ 0\\ \\ {-a(a+1)}\\,|\\,{-a(a+5)})$")
         + st.card("q-2", "ex", "$z=\\frac{a+5}{a+1}$")
         + st.card("q-3", "ex", "$y=\\frac{3(a-1)}{a+1}$")
         + st.card("q-4", "ex", "$x=\\frac{-2}{a+1}$"))

q2 = Scene("q2", "שאלה שנייה", [
    P("הסעיף הבא באותה שאלה: עבור איזה $a$ יש אינסוף פתרונות, ומה הם?",
      say="הסעיף הבא באותה שאלה: עבור איזה אֵיי יש אינסוף פתרונות, ומה הם?"),
    P("ראינו: $a=0$. מציבים אפס בצורה המדורגת, והשורה האחרונה מתאפסת כולה.",
      say="ראינו: אֵיי שווה אפס. מציבים אפס בצורה המדורגת, והשורה האחרונה מתאפסת כולה.",
      do=show("m0", "m0-row-2")),
    P("איברים מובילים בעמודות של $x$ ו-$y$. לכן $z$ חופשי: $z=t$.",
      say="איברים מובילים בעמודות של אִקְס ושל וַואי. לכן זֶד חופשי: זֶד שווה טִי.",
      do=hide("m0-row-2") + show("m0-pv-0-0", "m0-pv-1-1", "s-1")),
    P("השורה השנייה: מינוס שתיים $y$ פחות שתיים $z$ שווה מינוס ארבע, אז $y=2-t$.",
      say="השורה השנייה: מינוס שתיים וַואי, פחות שתיים זֶד, שווה מינוס ארבע. אז וַואי שווה שתיים פחות טִי.",
      do=show("s-2")),
    P("והראשונה: $x$ שווה חמש פחות $y$ פחות שתיים $z$, כלומר שלוש פחות $t$.",
      say="והראשונה: אִקְס שווה חמש פחות וַואי פחות שתיים זֶד, כלומר שלוש פחות טִי.", do=show("s-3")),
    P("בצורה פרמטרית: שלוש, שתיים, אפס, ועוד $t$ כפול מינוס אחת, מינוס אחת, אחת.",
      say="בצורה פרמטרית: שלוש, שתיים, אפס, ועוד טִי כפול מינוס אחת, מינוס אחת, אחת.", do=show("s-4")),
    P("המלכודת: לכתוב רק פתרון פרטי אחד ולשכוח את וקטור הכיוון. בלעדיו זו נקודה, לא אינסוף פתרונות.",
      do=show("s-t"), hold=0.4),
], stage=f'<div class="ps-col">{MA0}</div>',
   panel=STEM2
         + st.card("s-1", "plain", "$a=0$: $\\ z=t$")
         + st.card("s-2", "plain", "$-2y-2t=-4\\ \\Rightarrow\\ y=2-t$")
         + st.card("s-3", "plain", "$x=5-(2-t)-2t=3-t$")
         + st.card("s-4", "ex", "$(x,y,z)=(3,2,0)+t(-1,-1,1)$")
         + st.card("s-t", "trap", "⚠️ בלי וקטור הכיוון זו רק נקודה"))

q3 = Scene("q3", "שאלה שלישית", [
    P("שאלה שלישית, ממבחן אחר. כאן $k$ מופיע גם בריבוע.",
      say="שאלה שלישית, ממבחן אחר. כאן קֵיי מופיע גם בריבוע.", do=show("mk-s0")),
    P("קודם מסדרים את השורות: השורה שמתחילה באחת עולה למעלה.",
      do=hide("mk-s0") + show("mk-s2")),
    P("מהשנייה מחסירים שלוש פעמים את הראשונה, ומהשלישית פעמיים.",
      do=hide("mk-s2") + show("mk-s4")),
    P("עכשיו מכפילים את השלישית בשלוש, ומחסירים ממנה פעמיים את השנייה.",
      do=hide("mk-s4") + show("mk-s6", "mk-s6-row-2")),
    P("השורה האחרונה: תשע פחות $k$ בריבוע, ומימין שלוש פחות $k$. כלומר $k=3$ ו-$k=-3$ קריטיים.",
      say="השורה האחרונה: תשע פחות קֵיי בריבוע, ומימין שלוש פחות קֵיי. כלומר קֵיי שווה שלוש וקֵיי שווה מינוס שלוש קריטיים.",
      do=show("k-1")),
    P("אבל רגע. גם האיבר המוביל של השורה השנייה הוא ביטוי: מינוס שלוש $k$. הוא מתאפס ב-$k=0$!",
      say="אבל רגע. גם האיבר המוביל של השורה השנייה הוא ביטוי: מינוס שלוש קֵיי. הוא מתאפס בקֵיי שווה אפס!",
      do=hide("mk-s6-row-2") + show("mk-s6-c-1-1", "k-t")),
    P("ב-$k=0$ השורה השנייה כולה אפסים, והשלישית היא תשע ומימין שלוש. אין סתירה, והדרגה שתיים: אינסוף.",
      say="בקֵיי שווה אפס השורה השנייה כולה אפסים, והשלישית היא תשע, ומימין שלוש. אין סתירה, והדרגה שתיים: אינסוף.",
      do=hide("mk-s6-c-1-1") + show("ck-0")),
    P("ב-$k=3$ השורה האחרונה מתאפסת כולה: שוב אינסוף פתרונות.",
      say="בקֵיי שווה שלוש השורה האחרונה מתאפסת כולה: שוב אינסוף פתרונות.", do=show("ck-1")),
    P("ב-$k=-3$ מימין לקו יוצא שש: סתירה, אין פתרון.",
      say="בקֵיי שווה מינוס שלוש מימין לקו יוצא שש: סתירה, אין פתרון.", do=show("ck-2")),
    P("ובכל ערך אחר, שלושה איברים מובילים: פתרון יחיד.", do=show("ck-3")),
    P("מי שהסתכל רק על השורה האחרונה היה מפספס את $k=0$. בודקים כל איבר מוביל.",
      say="מי שהסתכל רק על השורה האחרונה היה מפספס את קֵיי שווה אפס. בודקים כל איבר מוביל.", hold=0.5),
], stage=f'<div class="ps-col">{MK}{CK}</div>',
   panel=STEM3
         + st.card("k-1", "plain", "$9-k^2=(3-k)(3+k)$")
         + st.card("k-t", "trap", "⚠️ גם $-3k$ הוא איבר מוביל: $k=0$ קריטי"))

recap = Scene("recap", "סיכום", [
    P("סיכום הבוס: מחליפים שורות במקום לחלק בפרמטר.", do=show("r-1")),
    P("מוצאים את האפסים של כל האיברים המובילים, לא רק של השורה האחרונה.", do=show("r-2")),
    P("בכל ערך קריטי בודקים את הצד הימני, ובשאר הערכים יש פתרון יחיד.", do=show("r-3")),
    P("ובאינסוף פתרונות כותבים פתרון פרטי ועוד וקטור כיוון. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{w.cases("rr", [("1", "מדרגים בלי לחלק בפרמטר", ""), ("2", "אפסי כל האיברים המובילים", ""), ("3", "בודקים את הצד הימני", ""), ("4", "פתרון כללי: פרטי ועוד כיוון", "")], size=34, hidden=False)}</div>',
   panel=st.card("r-1", "rule", "🔑 החלפת שורות, לא חלוקה")
         + st.card("r-2", "trap", "⚠️ <b>כל</b> איבר מוביל יכול להתאפס")
         + st.card("r-3", "rule", "🔑 ערך קריטי: מציבים ובודקים")
         + st.card("r-4", "plain", "$\\vec x=\\vec p+t\\vec d$"))

VIDEO = Video("P08", "param_systems", "בוס: שאלות מבחן אמיתיות", [title, recipe, q1, q2, q3, recap],
              bank={"23B-B-Q2a": None, "23B-B-Q2c": None, "21B-B-Q2b": None})
