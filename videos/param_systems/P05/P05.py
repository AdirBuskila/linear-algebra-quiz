# -*- coding: utf-8 -*-
"""P05 · המלכודת: לא מחלקים בפרמטר — video script (build: tools/video/vid.py P05).

Source: courses/param_systems/C05.js (lesson + goal). Exam anchor: 23A-B-Q2b (ax+2ay+3az=4a,
ax+(2a+1)y+(3a+1)z=4a+1, ax+(2a-1)y=2-a: echelon (a 2a 3a|4a; 0 1 1|1; 0 0 1-3a|3-5a); a=1/3 none, a=0 infinitely
many (x free), otherwise unique), an open part (bank key None) that no guided quiz uses. Its trap is the bank's own
pitfall: dividing the first row by a loses a=0, and the last row alone (0 0 1|3 at a=0) does not reveal it.
Avoided on purpose: every C05 quiz item and the lesson system kx+y=1, x+ky=1 (its row (0 1-k^2|1-k), k=±1, x=1/(1+k),
the expression a(1-a)). Worked example is new: x+ky=2, kx+4y=4 -> (0 4-k^2|4-2k) = (0 (2-k)(2+k)|2(2-k)): k=2
infinitely many, k=-2 none, otherwise unique (4/(2+k), 2/(2+k)); the wrong path cancels 2-k and loses k=2.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as w

k, a = sp.symbols("k a")
x, y, z = sp.symbols("x y z")


def count(M, n):
    rA, rAb = M[:, :n].rank(), M.rank()
    return 0 if rA < rAb else (1 if rA == n else "inf")


# ---------------------------------------------------------------- worked example: x+ky=2, kx+4y=4
R0 = [[1, k, 2], [k, 4, 4]]
E = w.Elim(R0, 2).add(1, -k, 0)
assert E.M == sp.Matrix([[1, k, 2], [0, 4 - k ** 2, 4 - 2 * k]])
assert sp.expand(E.M[1, 1] - (2 - k) * (2 + k)) == 0 and sp.expand(E.M[1, 2] - 2 * (2 - k)) == 0
assert sorted(sp.solve(E.M[1, 1], k)) == [-2, 2]
assert E.M[1, 2].subs(k, 2) == 0 and E.M[1, 2].subs(k, -2) == 8
truth = {v: count(sp.Matrix(R0).subs(k, v), 2) for v in (2, -2, 0, 1, 5)}
assert truth == {2: "inf", -2: 0, 0: 1, 1: 1, 5: 1}
S = sp.solve([x + k * y - 2, k * x + 4 * y - 4], [x, y])
assert sp.simplify(S[x] - 4 / (2 + k)) == 0 and sp.simplify(S[y] - 2 / (2 + k)) == 0
assert (S[x].subs(k, 0), S[y].subs(k, 0)) == (2, 1)
# the wrong path: "cancel" 2-k from the row -> (0 2+k | 2): it predicts k=2 unique, but k=2 has infinitely many
bad = sp.Matrix([[1, k, 2], [0, 2 + k, 2]])
assert sp.expand((2 - k) * bad[1, :]) == E.M[1, :]
assert count(bad.subs(k, 2), 2) == 1 and truth[2] == "inf"          # the lost case
assert count(bad.subs(k, -2), 2) == 0                                 # k=-2 survives the division
# dividing the second equation by k at the start would exclude k=0: there x=2, y=1 (unique), found only separately
assert count(sp.Matrix(R0).subs(k, 0), 2) == 1

# ---------------------------------------------------------------- exam 23A-B-Q2b
Q = BANK["23A-B-Q2b"]
assert Q["contextId"] == "23A-B-c2" and Q.get("correctId") is None
X0 = [[a, 2 * a, 3 * a, 4 * a], [a, 2 * a + 1, 3 * a + 1, 4 * a + 1], [a, 2 * a - 1, 0, 2 - a]]
EX = w.Elim(X0, 3).add(1, -1, 0).add(2, -1, 0).add(2, 1, 1)
assert EX.states[2][0] == sp.Matrix([[a, 2 * a, 3 * a, 4 * a], [0, 1, 1, 1], [0, -1, -3 * a, 2 - 5 * a]])
assert EX.M == sp.Matrix([[a, 2 * a, 3 * a, 4 * a], [0, 1, 1, 1], [0, 0, 1 - 3 * a, 3 - 5 * a]])
assert sp.solve(EX.M[2, 2], a) == [sp.Rational(1, 3)]
assert EX.M[2, 3].subs(a, sp.Rational(1, 3)) == sp.Rational(4, 3)
A0 = EX.M.subs(a, 0)
assert A0 == sp.Matrix([[0, 0, 0, 0], [0, 1, 1, 1], [0, 0, 1, 3]])
assert A0[2, :] == sp.Matrix([[0, 0, 1, 3]])                     # the last row alone looks harmless at a=0
assert sp.solve([y + z - 1, z - 3], [y, z]) == {y: -2, z: 3}      # x does not appear: x is free
truthX = {v: count(sp.Matrix(X0).subs(a, v), 3) for v in (0, sp.Rational(1, 3), 1, -2, 5)}
assert truthX == {0: "inf", sp.Rational(1, 3): 0, 1: 1, -2: 1, 5: 1}
assert sp.factor(sp.Matrix(X0)[:, :3].det()) == sp.factor(-a * (3 * a - 1))   # the plan's det, cross-check
# the wrong path: divide row 1 by a first -> (1 2 3 | 4); it hides a=0 completely
W = sp.Matrix([[1, 2, 3, 4], [0, 1, 1, 1], [0, 0, 1 - 3 * a, 3 - 5 * a]])
assert count(W.subs(a, 0), 3) == 1 and truthX[0] == "inf"
sol = Q["solution"]
assert "a=0" in sol.replace(" ", "") and "\\frac{1}{3}" in sol

# ---------------------------------------------------------------- stage pieces
SYS = w.eqs("e", ["x+ky=2", "kx+4y=4"], size=40, hidden=False)
ME = w.states("me", E, size=46)
MW = w.aug("mw", E.M, 2, size=46, hidden=True)
BAD = w.aug("bd", bad, 2, size=46, hidden=True)
CE = w.cases("ce", [("k=2", "שורת אפסים: אינסוף", "inf"),
                     ("k=-2", "סתירה: אין פתרון", "none"),
                     ("k\\neq\\pm2", "פתרון יחיד", "one")], size=32)
MX = w.states("mx", EX, size=40)
MA0 = w.aug("m0", A0, 3, size=40, hidden=True, cls="ps-layer")
CX = w.cases("cx", [("a=\\frac13", "סתירה: אין פתרון", "none"),
                     ("a=0", "אינסוף פתרונות", "inf"),
                     ("a\\neq0,\\frac13", "פתרון יחיד", "one")], size=32)

STEM = (f'<div class="qstem" style="font-size:30px"><span class="qid">{Q["id"]}</span>'
        '<div dir="ltr" style="text-align:center;margin:2px 0">'
        '$\\begin{cases}ax+2ay+3az=4a\\\\ax+(2a+1)y+(3a+1)z=4a+1\\\\ax+(2a-1)y=2-a\\end{cases}$'
        '</div>עבור איזה $a$ אין פתרון? פתרון יחיד? אינסוף פתרונות?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("ברמה הזו נכיר את הטעות הנפוצה ביותר בשאלות פרמטר."),
    P("נראה למה אסור לחלק בביטוי עם פרמטר בלי לבדוק, ומה עושים במקום."),
    P("ובסוף נפתור שאלת מבחן שבנויה בדיוק סביב המלכודת הזו.", hold=0.4),
], stage='<div class="kicker">P05 · מערכות משוואות עם פרמטר</div><h1>המלכודת: לא מחלקים בפרמטר</h1>'
         '<p>לדרג בלי לחלק בביטוי עם פרמטר, ואם חילקתם, לבדוק בנפרד את האפסים שלו.</p>',
   layout="title")

ex1 = Scene("ex1", "הדרך הנכונה", [
    P("נתחיל ממערכת קטנה: $x+ky=2$, וגם $kx+4y=4$.",
      say="נתחיל ממערכת קטנה: אִקְס ועוד קֵיי וַואי שווה שתיים, וגם קֵיי אִקְס ועוד ארבע וַואי שווה ארבע.",
      do=show("me-s0")),
    P("בפינה יש אחת, ולכן אין צורך לחלק בכלום. מהשורה השנייה מחסירים $k$ פעמים את הראשונה.",
      say="בפינה יש אחת, ולכן אין צורך לחלק בכלום. מהשורה השנייה מחסירים קֵיי פעמים את הראשונה.",
      do=hide("me-s0") + show("me-s1")),
    P("מקבלים ארבע פחות $k$ בריבוע, ומימין לקו ארבע פחות שתיים $k$.",
      say="מקבלים ארבע פחות קֵיי בריבוע, ומימין לקו ארבע פחות שתיים קֵיי.", do=show("me-s1-row-1")),
    P("מפרקים: שתיים פחות $k$, כפול שתיים ועוד $k$. ומימין: פעמיים שתיים פחות $k$.",
      say="מפרקים: שתיים פחות קֵיי, כפול שתיים ועוד קֵיי. ומימין: פעמיים, שתיים פחות קֵיי.", do=show("a-1")),
    P("הערכים הקריטיים: $k=2$ ו-$k=-2$.", say="הערכים הקריטיים: קֵיי שווה שתיים, וקֵיי שווה מינוס שתיים.",
      do=hide("me-s1-row-1")),
    P("ב-$k=2$ גם הצד הימני מתאפס: שורת אפסים שלמה, אינסוף פתרונות.",
      say="בקֵיי שווה שתיים גם הצד הימני מתאפס: שורת אפסים שלמה, אינסוף פתרונות.", do=show("ce-0")),
    P("ב-$k=-2$ הצד הימני הוא שמונה: סתירה, אין פתרון.",
      say="בקֵיי שווה מינוס שתיים הצד הימני הוא שמונה: סתירה, אין פתרון.", do=show("ce-1")),
    P("ובכל השאר פתרון יחיד: $y$ שווה שתיים חלקי שתיים ועוד $k$, ו-$x$ שווה ארבע חלקי שתיים ועוד $k$.",
      say="ובכל השאר פתרון יחיד: וַואי שווה שתיים חלקי שתיים ועוד קֵיי, ואִקְס שווה ארבע חלקי שתיים ועוד קֵיי.",
      do=show("ce-2", "a-2"), hold=0.4),
], stage=f'<div class="ps-col">{SYS}{ME}{CE}</div>',
   panel=st.card("a-1", "plain", "$4-k^2=(2-k)(2+k)$, $\\ \\ 4-2k=2(2-k)$")
         + st.card("a-2", "ex", "$y=\\frac{2}{2+k},\\ \\ x=\\frac{4}{2+k}$"))

wrong = Scene("wrong", "הדרך השגויה", [
    P("ועכשיו הטעות. מישהו רואה שתיים פחות $k$ בשני הצדדים של השורה, ומחלק בו.",
      say="ועכשיו הטעות. מישהו רואה שתיים פחות קֵיי בשני הצדדים של השורה, ומחלק בו.", do=show("mw", "mw-row-1")),
    P("השורה הופכת לשתיים ועוד $k$, ומימין לקו שתיים. נראה פשוט יותר, נכון?",
      say="השורה הופכת לשתיים ועוד קֵיי, ומימין לקו שתיים. נראה פשוט יותר, נכון?",
      do=hide("mw-row-1") + show("bd", "bd-row-1", "b-1")),
    P("לפי השורה הזו, הערך הקריטי היחיד הוא מינוס שתיים. ו-$k=2$ נראה כמו פתרון יחיד.",
      say="לפי השורה הזו, הערך הקריטי היחיד הוא מינוס שתיים. וקֵיי שווה שתיים נראה כמו פתרון יחיד.",
      do=show("b-2")),
    P("אבל ראינו שב-$k=2$ יש אינסוף פתרונות! המקרה הזה פשוט נעלם.",
      say="אבל ראינו שבקֵיי שווה שתיים יש אינסוף פתרונות! המקרה הזה פשוט נעלם.", do=show("b-t")),
    P("למה? כי ב-$k=2$ חילקנו באפס. החלוקה מותרת רק כששתיים פחות $k$ שונה מאפס.",
      say="למה? כי בקֵיי שווה שתיים חילקנו באפס. החלוקה מותרת רק כששתיים פחות קֵיי שונה מאפס.",
      do=hide("bd-row-1")),
    P("הכלל: אם חילקתם בביטוי עם פרמטר, כל אפס שלו הוא מקרה נפרד. מציבים אותו במטריצה שלפני החלוקה.",
      do=show("b-3")),
    P("ועדיף בכלל לא לחלק: להחליף שורות כך שבפינה יהיה מספר, ולהשתמש רק בהוספת כפולה.",
      do=show("b-4"), hold=0.4),
], stage=f'<div class="ps-col">{MW}{BAD}</div>',
   panel=st.card("b-1", "plain", "חילוק ב-$2-k$: $\\ (0\\ \\ 2+k\\,|\\,2)$")
         + st.card("b-2", "plain", "לכאורה: $k=2$ פתרון יחיד")
         + st.card("b-t", "trap", "⚠️ המקרה $k=2$ (אינסוף פתרונות) <b>נעלם</b>")
         + st.card("b-3", "rule", "🔑 חילקתם ב-$p(k)$? כל אפס שלו נבדק בנפרד")
         + st.card("b-4", "rule", "🔑 עדיף: החלפת שורות והוספת כפולה"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. שימו לב: בעמודה של $x$, כל המקדמים הם $a$.",
      say="שאלה ממבחן. שימו לב: בעמודה של אִקְס, כל המקדמים הם אֵיי.", do=show("mx-s0", "mx-s0-col-0")),
    P("הפיתוי: לחלק את השורה הראשונה ב-$a$, ולקבל אחת, שתיים, שלוש, ארבע. לא עושים את זה!",
      say="הפיתוי: לחלק את השורה הראשונה באֵיי, ולקבל אחת, שתיים, שלוש, ארבע. לא עושים את זה!",
      do=hide("mx-s0-col-0") + show("mx-s0-row-0", "x-t")),
    P("במקום זה, פשוט מחסירים את השורה הראשונה מהשנייה ומהשלישית. זה מותר לכל $a$.",
      say="במקום זה, פשוט מחסירים את השורה הראשונה מהשנייה ומהשלישית. זה מותר לכל אֵיי.",
      do=hide("mx-s0", "mx-s0-row-0") + show("mx-s2")),
    P("ומוסיפים לשלישית את השנייה. האיבר האחרון: אחת פחות שלוש $a$, ומימין שלוש פחות חמש $a$.",
      say="ומוסיפים לשלישית את השנייה. האיבר האחרון: אחת פחות שלוש אֵיי, ומימין שלוש פחות חמש אֵיי.",
      do=hide("mx-s2") + show("mx-s3", "mx-s3-row-2")),
    P("עכשיו מחפשים את כל האיברים המובילים שיכולים להתאפס. לא רק בשורה האחרונה!",
      do=hide("mx-s3-row-2")),
    P("האיבר המוביל של השורה הראשונה הוא $a$ בעצמו. לכן $a=0$ הוא ערך קריטי.",
      say="האיבר המוביל של השורה הראשונה הוא אֵיי בעצמו. לכן אֵיי שווה אפס הוא ערך קריטי.",
      do=show("mx-s3-c-0-0")),
    P("והאיבר האחרון מתאפס כש-$a$ שווה שליש. אז יש שני ערכים קריטיים.",
      say="והאיבר האחרון מתאפס כשאֵיי שווה שליש. אז יש שני ערכים קריטיים.",
      do=hide("mx-s3-c-0-0") + show("mx-s3-c-2-2")),
    P("ב-$a$ שווה שליש: מימין לקו שלוש פחות חמישה שלישים, כלומר ארבעה שלישים. סתירה, אין פתרון.",
      say="באֵיי שווה שליש: מימין לקו שלוש פחות חמישה שלישים, כלומר ארבעה שלישים. סתירה, אין פתרון.",
      do=hide("mx-s3-c-2-2") + show("cx-0")),
    P("ב-$a=0$ מציבים במטריצה: השורה הראשונה נעלמת כולה, והשורה האחרונה היא אחת ומימין שלוש.",
      say="באֵיי שווה אפס מציבים במטריצה: השורה הראשונה נעלמת כולה, והשורה האחרונה היא אחת, ומימין שלוש.",
      do=hide("mx-s3") + show("m0", "m0-row-0")),
    P("השורה האחרונה לבדה נראית תקינה, אבל בעמודה של $x$ לא נשאר אף איבר מוביל. $x$ חופשי: אינסוף פתרונות.",
      say="השורה האחרונה לבדה נראית תקינה, אבל בעמודה של אִקְס לא נשאר אף איבר מוביל. אִקְס חופשי: אינסוף פתרונות.",
      do=hide("m0-row-0") + show("m0-col-0", "cx-1")),
    P("ובכל ערך אחר של $a$ יש שלושה איברים מובילים: פתרון יחיד.",
      say="ובכל ערך אחר של אֵיי יש שלושה איברים מובילים: פתרון יחיד.", do=show("cx-2")),
    P("מי שחילק ב-$a$ בהתחלה היה מקבל כאן 'פתרון יחיד', ומפספס את כל המקרה הזה.",
      say="מי שחילק באֵיי בהתחלה היה מקבל כאן פתרון יחיד, ומפספס את כל המקרה הזה.", hold=0.5),
], stage=f'<div class="ps-col">{MX[:-len("</div>")]}{MA0}</div>{CX}</div>',
   panel=STEM
         + st.card("x-t", "trap", "⚠️ לא מחלקים ב-$a$: זה מוחק את $a=0$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לא מחלקים שורה בביטוי עם פרמטר בלי לבדוק.", do=show("r-1")),
    P("מחליפים שורות כדי שבפינה יהיה מספר, ומשתמשים בהוספת כפולה של שורה.", do=show("r-2")),
    P("ואם חילקתם, כל אפס של המחלק הוא מקרה נפרד, שמציבים במטריצה שלפני החלוקה.", do=show("r-3")),
    P("ובודקים את כל האיברים המובילים, לא רק את השורה האחרונה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="ps-col"><div class="ps-big">$\\frac{R_2}{p(k)}\\ \\Rightarrow\\ p(k)\\neq0$</div></div>',
   panel=st.card("r-1", "trap", "⚠️ לא מחלקים בפרמטר בלי בדיקה")
         + st.card("r-2", "rule", "🔑 החלפת שורות והוספת כפולה")
         + st.card("r-3", "rule", "🔑 כל אפס של המחלק: מקרה נפרד")
         + st.card("r-4", "plain", "בודקים <b>כל</b> איבר מוביל"))

VIDEO = Video("P05", "param_systems", "המלכודת: לא מחלקים בפרמטר", [title, ex1, wrong, exam, recap],
              bank={"23A-B-Q2b": None})
