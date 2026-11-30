# -*- coding: utf-8 -*-
"""B04 · בסיס לתת-מרחב שמוגדר בתנאים — video script (build: tools/video/vid.py B04).

Source: courses/basis_dim/C04.js (goal: subspace given by conditions -> general vector -> split by free variables
-> basis and dimension). Exam anchor: 19A-A-Q4b (basis and dim of W={(a b;c d): b=c, a+b-d=0} in M2x2), an open part
(bank key None) no guided quiz uses. Trap: the bank's pitfall (and the official solution's own slip, noted in the
bank): offering (0 1;1 0) as a basis matrix although a+b-d = 1 for it; so every basis matrix is checked.
Avoided on purpose: every C04 quiz item (x-2y+z=0, z=x+y, trace 0, A^T=-A, p(1)=p(-1) in R3[x], y=2x) and the
lesson's x+y+z=0 and symmetric 2x2. Also the boss contexts 23A-A-c4 (symmetric + trace 0) and 24A-A-c4.
Worked examples are new: W={(x,y,z,w): x+y=0, z=2w} -> (-1,1,0,0),(0,0,2,1), dim 2;
{p in R2[x]: p(2)=0} -> x-2, x^2-4, dim 2.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_basis_dim as bd

x, y, z, w, X = sp.symbols("x y z w x_")

# ---------------------------------------------------------------- example 1
sol = sp.solve([x + y, z - 2 * w], [x, z], dict=True)[0]
assert sol == {x: -y, z: 2 * w}
gen = sp.Matrix([sol[x], y, sol[z], w])
b1, b2 = sp.Matrix([-1, 1, 0, 0]), sp.Matrix([0, 0, 2, 1])
assert gen == y * b1 + w * b2 and b1.row_join(b2).rank() == 2
for b in (b1, b2):
    assert b[0] + b[1] == 0 and b[2] == 2 * b[3]
assert 4 - 2 == 2

# ---------------------------------------------------------------- example 2: p(2)=0 in R2[x]
a0, a1, a2 = sp.symbols("a0 a1 a2")
p = a0 + a1 * X + a2 * X ** 2
s2 = sp.solve(p.subs(X, 2), a0, dict=True)[0]
assert s2 == {a0: -2 * a1 - 4 * a2}
assert sp.expand(p.subs(s2) - (a1 * (X - 2) + a2 * (X ** 2 - 4))) == 0
for q in (X - 2, X ** 2 - 4):
    assert q.subs(X, 2) == 0
assert sp.Matrix([[-2, 1, 0], [-4, 0, 1]]).rank() == 2

# ---------------------------------------------------------------- exam 19A-A-Q4b
Q = BANK["19A-A-Q4b"]
assert Q["contextId"] == "19A-A-c4" and Q.get("correctId") is None
a, b, c, d = sp.symbols("a b c d")
s = sp.solve([b - c, a + b - d], [c, d], dict=True)[0]
assert s == {c: b, d: a + b}
G = sp.Matrix([[a, b], [s[c], s[d]]])
M1, M2 = sp.Matrix([[1, 0], [0, 1]]), sp.Matrix([[0, 1], [1, 1]])
assert G == a * M1 + b * M2
inW = lambda M: M[0, 1] == M[1, 0] and M[0, 0] + M[0, 1] - M[1, 1] == 0
assert inW(M1) and inW(M2)
assert sp.Matrix([[1, 0, 0, 1], [0, 1, 1, 1]]).rank() == 2
wrong = sp.Matrix([[0, 1], [1, 0]])
assert not inW(wrong) and 0 + 1 - 0 == 1                         # the trap matrix
assert "\\dim W=2" in Q["solution"]

# ---------------------------------------------------------------- stage pieces
EX1 = bd.lines("e1", ["W=\\{(x,y,z,w)\\,:\\,x+y=0,\\ z=2w\\}", "x=-y,\\quad z=2w", "(x,y,z,w)=(-y,\\,y,\\,2w,\\,w)",
                      "=y(-1,1,0,0)+w(0,0,2,1)", "\\dim W=2"], size=40, gap=24)
EX2 = bd.lines("e2", ["U=\\{p\\in\\mathbb{R}_2[x]\\,:\\,p(2)=0\\}", "p=a+bx+cx^2,\\quad p(2)=a+2b+4c=0",
                      "a=-2b-4c", "p=-2b-4c+bx+cx^2=b(x-2)+c(x^2-4)", "\\dim U=2"], size=38, gap=24)
EXM = bd.lines("x", ["W=\\left\\{\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}:\\ b=c,\\ a+b-d=0\\right\\}",
                     "c=b,\\quad d=a+b",
                     "\\begin{pmatrix}a&b\\\\b&a+b\\end{pmatrix}=a\\begin{pmatrix}1&0\\\\0&1\\end{pmatrix}+b\\begin{pmatrix}0&1\\\\1&1\\end{pmatrix}",
                     "\\dim W=2",
                     "\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}:\\ \\ 0+1-0=1\\neq0"], size=36, gap=26)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>ב-$M_{{2\\times2}}$: '
        '$W=\\left\\{\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}:\\ b=c,\\ a+b-d=0\\right\\}$. מצאו בסיס ומימד של $W$.</div>')

title = Scene("title", "", [
    P("בסרטון הזה נמצא בסיס לתת-מרחב שנתון בתנאים."),
    P("נלמד מתכון של ארבעה צעדים, ונפעיל אותו על וקטורים, על פולינומים ועל מטריצות."),
    P("ובסוף נפתור שאלה ממבחן, שגם הפתרון הרשמי שלה נפל בה.", hold=0.4),
], stage='<div class="kicker">B04 · תת-מרחבים, בסיס ומימד</div><h1>בסיס לתת-מרחב שמוגדר בתנאים</h1>'
         '<p>לקחת תת-מרחב שנתון בתנאים, לכתוב וקטור כללי, ולפרק אותו לבסיס.</p>',
   layout="title")

idea = Scene("idea", "המתכון", [
    P("כשתת-מרחב נתון במשוואות, הבסיס מתקבל בארבעה צעדים."),
    P("צעד ראשון: כותבים וקטור כללי של המרחב הגדול, עם כל הרכיבים.", do=show("i-1")),
    P("צעד שני: פותרים את התנאים, ומבטאים חלק מהמשתנים בעזרת המשתנים החופשיים.", do=show("i-2")),
    P("צעד שלישי: מפרקים את הוקטור לסכום, כל משתנה חופשי כפול וקטור קבוע.", do=show("i-3")),
    P("צעד רביעי: הוקטורים הקבועים הם הבסיס. והמימד הוא מספר המשתנים החופשיים.", do=show("i-4"), hold=0.4),
], stage='<div class="ps-col"><div class="ps-big" style="font-size:150px">🧮</div></div>',
   panel=st.card("i-1", "plain", "1. וקטור כללי")
         + st.card("i-2", "plain", "2. מציבים ופותרים את התנאים")
         + st.card("i-3", "plain", "3. מפרקים לפי המשתנים החופשיים")
         + st.card("i-4", "rule", "🔑 4. הוקטורים הקבועים = בסיס; מימד = מספר החופשיים"))

ex1 = Scene("ex1", "דוגמה ב-R4", [
    P("תת-מרחב של $\\mathbb{R}^4$ עם שני תנאים: $x+y=0$, ו-$z=2w$.",
      say="תת-מרחב של אָר ארבע עם שני תנאים: אִקְס ועוד וַואי שווה אפס, וזֶד שווה פעמיים דַאבְּלְיוּ.", do=show("e1-0")),
    P("פותרים: $x$ שווה מינוס $y$, ו-$z$ שווה פעמיים $w$. המשתנים החופשיים הם $y$ ו-$w$.",
      say="פותרים: אִקְס שווה מינוס וַואי, וזֶד שווה פעמיים דַאבְּלְיוּ. המשתנים החופשיים הם וַואי ודַאבְּלְיוּ.",
      do=show("e1-1", "a-1")),
    P("מציבים בוקטור הכללי: מינוס $y$, $y$, פעמיים $w$, $w$.",
      say="מציבים בוקטור הכללי: מינוס וַואי, וַואי, פעמיים דַאבְּלְיוּ, דַאבְּלְיוּ.", do=show("e1-2")),
    P("ומפרקים: $y$ כפול וקטור אחד, ועוד $w$ כפול וקטור שני. כל רכיב הולך לוקטור של המשתנה שלו.",
      say="ומפרקים: וַואי כפול וקטור אחד, ועוד דַאבְּלְיוּ כפול וקטור שני. כל רכיב הולך לוקטור של המשתנה שלו.",
      do=show("e1-3")),
    P("שני הוקטורים האלה פורשים, ואינם כפולה זה של זה. לכן הם בסיס, והמימד שתיים.", do=show("e1-4", "a-2")),
    P("בדיקה מהירה: בוקטור הראשון מינוס אחת ועוד אחת זה אפס. בשני, שתיים זה פעמיים אחת. שניהם מקיימים את התנאים.",
      do=show("a-3")),
    P("ושימו לב: ארבעה משתנים, פחות שני תנאים בלתי תלויים, נותנים מימד שתיים.", do=show("a-4"), hold=0.4),
], stage=f'<div class="ps-col">{EX1}</div>',
   panel=st.card("a-1", "plain", "חופשיים: $y,\\ w$")
         + st.card("a-2", "rule", "🔑 בסיס: $(-1,1,0,0),\\ (0,0,2,1)$")
         + st.card("a-3", "plain", "✓ כל וקטור בסיס מקיים את התנאים")
         + st.card("a-4", "ex", "$4-2=2$"))

ex2 = Scene("ex2", "דוגמה בפולינומים", [
    P("עכשיו פולינומים ממעלה שתיים לכל היותר, שמתאפסים בנקודה שתיים.", do=show("e2-0")),
    P("פולינום כללי: $a$ ועוד $b$ $x$ ועוד $c$ $x$ בריבוע. והתנאי: מציבים שתיים ומקבלים אפס.",
      say="פולינום כללי: אֵיי ועוד בִּי אִקְס ועוד סִי אִקְס בריבוע. והתנאי: מציבים שתיים ומקבלים אפס.",
      do=show("e2-1")),
    P("מבטאים את $a$: מינוס פעמיים $b$, פחות ארבע $c$. החופשיים הם $b$ ו-$c$.",
      say="מבטאים את אֵיי: מינוס פעמיים בִּי, פחות ארבע סִי. החופשיים הם בִּי וסִי.", do=show("e2-2")),
    P("מציבים בחזרה ומפרקים: $b$ כפול $x$ פחות שתיים, ועוד $c$ כפול $x$ בריבוע פחות ארבע.",
      say="מציבים בחזרה ומפרקים: בִּי כפול אִקְס פחות שתיים, ועוד סִי כפול אִקְס בריבוע פחות ארבע.", do=show("e2-3")),
    P("הבסיס הוא שני הפולינומים האלה, והמימד שתיים. שניהם באמת מתאפסים בשתיים.", do=show("e2-4", "b-1")),
    P("והמלכודת: לכתוב בתשובה את המקדמים במקום את הפולינומים. הבסיס הוא פולינומים.", do=show("b-t"), hold=0.4),
], stage=f'<div class="ps-col">{EX2}</div>',
   panel=st.card("b-1", "rule", "🔑 בסיס: $x-2,\\ \\ x^2-4$")
         + st.card("b-t", "trap", "⚠️ כותבים את הפולינומים, לא את המקדמים"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מטריצות שתיים על שתיים עם שני תנאים. $b$ שווה $c$, ו-$a$ ועוד $b$ פחות $d$ שווה אפס.",
      say="שאלה ממבחן: מטריצות שתיים על שתיים עם שני תנאים. בִּי שווה סִי, ואֵיי ועוד בִּי פחות דִּי שווה אפס.",
      do=show("x-0")),
    P("פותרים: $c$ שווה $b$, ו-$d$ שווה $a$ ועוד $b$. החופשיים הם $a$ ו-$b$.",
      say="פותרים: סִי שווה בִּי, ודִּי שווה אֵיי ועוד בִּי. החופשיים הם אֵיי ובִּי.", do=show("x-1", "q-1")),
    P("מציבים במטריצה הכללית, ומפרקים לפי $a$ ולפי $b$.",
      say="מציבים במטריצה הכללית, ומפרקים לפי אֵיי ולפי בִּי.", do=show("x-2")),
    P("$a$ מופיע בפינה העליונה ובפינה התחתונה: זו מטריצת היחידה.",
      say="אֵיי מופיע בפינה העליונה ובפינה התחתונה: זו מטריצת היחידה."),
    P("ו-$b$ מופיע בשלושה מקומות: אפס, אחת, אחת, אחת.", say="ובִּי מופיע בשלושה מקומות: אפס, אחת, אחת, אחת."),
    P("שתי המטריצות האלה הן הבסיס, והמימד שתיים.", do=show("x-3", "q-2")),
    P("והמלכודת: במקור, בפתרון הרשמי, המטריצה השנייה נכתבה אפס, אחת, אחת, אפס.", do=show("x-4")),
    P("אבל אצלה $a$ ועוד $b$ פחות $d$ שווה אחת, לא אפס. היא בכלל לא שייכת ל-$W$.",
      say="אבל אצלה אֵיי ועוד בִּי פחות דִּי שווה אחת, לא אפס. היא בכלל לא שייכת לדַאבְּלְיוּ.", do=show("q-t")),
    P("לכן בסוף מציבים כל מטריצה בבסיס בתנאים. זו בדיקה של שניות שחוסכת טעות.", do=show("q-3"), hold=0.5),
], stage=f'<div class="ps-col">{EXM}</div>',
   panel=STEM
         + st.card("q-1", "plain", "חופשיים: $a,\\ b$")
         + st.card("q-2", "rule", "🔑 $\\dim W=2$")
         + st.card("q-t", "trap", "⚠️ $\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\notin W$")
         + st.card("q-3", "plain", "✓ בודקים כל איבר בסיס בתנאים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: וקטור כללי, פותרים את התנאים, מפרקים לפי המשתנים החופשיים.", do=show("r-1")),
    P("הוקטורים הקבועים הם הבסיס, והמימד הוא מספר המשתנים החופשיים.", do=show("r-2")),
    P("בפולינומים ובמטריצות עובדים עם המקדמים, אבל עונים בפולינומים ובמטריצות.", do=show("r-3")),
    P("ובסוף מציבים כל איבר בסיס בתנאים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{bd.lines("rc", ["(-y,\\,y,\\,2w,\\,w)=y(-1,1,0,0)+w(0,0,2,1)"], size=40, shown=True)}</div>',
   panel=st.card("r-1", "rule", "🔑 כללי, פותרים, מפרקים")
         + st.card("r-2", "rule", "🔑 מימד = מספר המשתנים החופשיים")
         + st.card("r-3", "plain", "עונים בוקטורים עצמם")
         + st.card("r-4", "trap", "⚠️ בודקים כל איבר בסיס"))

VIDEO = Video("B04", "basis_dim", "בסיס לתת-מרחב שמוגדר בתנאים", [title, idea, ex1, ex2, exam, recap],
              bank={"19A-A-Q4b": None})
