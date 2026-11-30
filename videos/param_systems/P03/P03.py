# -*- coding: utf-8 -*-
"""P03 · פתרון כללי: פרמטר חופשי — video script (build: tools/video/vid.py P03).

Source: courses/param_systems/C03.js (lesson + goal). Exam anchor: 19A-A-Q2c (k=1 in x1-x2+x3=-2, x1+kx2+x3=k+1,
kx1+kx2+x3=2: all solutions (0,2,0)+t(-1,0,1)), an open part (bank key None) that no guided quiz uses. Its trap is
the bank's own pitfall: the free variable is x3, not x2 (the x2 column has the leading entry 2), and the sign of x1=-t.
Avoided on purpose: every C03 quiz item (the echelon (1 2 -1|3; 0 1 3|1), its solution (1,1,0)+t(7,-3,1), the
candidate vectors (8,-2,1) ...) and the lesson system x+y+z=1, x+2y+3z=2 -> (0,1,0)+t(1,-2,1).
Worked examples are new: x+y-z=2, y+2z=5 -> z=t: (-3,5,0)+t(3,-2,1); four unknowns x1+2x2-x4=1, x3+3x4=2 -> two free
variables: (1,0,2,0)+s(-2,1,0,0)+t(1,0,-3,1).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as w

x, y, z, s, t, k = sp.symbols("x y z s t k")
x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4")

# ---------------------------------------------------------------- example 1: one free variable
F1 = w.Elim([[1, 1, -1, 2], [0, 1, 2, 5]], 3)
assert F1.pivots() == [(0, 0), (1, 1)]                     # z has no leading entry
y1 = 5 - 2 * t
x1_ = sp.expand(2 - y1 + t)
assert x1_ == -3 + 3 * t
p1, d1 = sp.Matrix([-3, 5, 0]), sp.Matrix([3, -2, 1])
gen1 = p1 + t * d1
assert list(gen1) == [x1_, y1, t]
A1 = sp.Matrix([[1, 1, -1], [0, 1, 2]])
assert A1 * gen1 == sp.Matrix([2, 5])                        # every t solves the system
assert A1 * d1 == sp.zeros(2, 1)                              # the direction solves the homogeneous system
assert A1 * p1 == sp.Matrix([2, 5])
assert list(p1 + d1) == [0, 3, 1]                             # t=1 check shown on screen

# ---------------------------------------------------------------- example 2: four unknowns, two free variables
F2 = w.Elim([[1, 2, 0, -1, 1], [0, 0, 1, 3, 2]], 4)
assert F2.pivots() == [(0, 0), (1, 2)]                       # free: x2 and x4
A2 = sp.Matrix([[1, 2, 0, -1], [0, 0, 1, 3]])
p2, d2a, d2b = sp.Matrix([1, 0, 2, 0]), sp.Matrix([-2, 1, 0, 0]), sp.Matrix([1, 0, -3, 1])
gen2 = p2 + s * d2a + t * d2b
assert list(gen2) == [1 - 2 * s + t, s, 2 - 3 * t, t]
assert (A2 * gen2).applyfunc(sp.expand) == sp.Matrix([1, 2])
assert A2 * d2a == sp.zeros(2, 1) and A2 * d2b == sp.zeros(2, 1)
assert 4 - A2.rank() == 2

# ---------------------------------------------------------------- exam 19A-A-Q2c
Q = BANK["19A-A-Q2c"]
assert Q["contextId"] == "19A-A-c2" and Q.get("correctId") is None and "k=1" in Q["question"]
SYSK = sp.Matrix([[1, -1, 1, -2], [1, k, 1, k + 1], [k, k, 1, 2]])
X0 = SYSK.subs(k, 1)
assert X0 == sp.Matrix([[1, -1, 1, -2], [1, 1, 1, 2], [1, 1, 1, 2]])
EX = w.Elim(X0.tolist(), 3).add(1, -1, 0).add(2, -1, 0).add(2, -1, 1)
assert EX.M == sp.Matrix([[1, -1, 1, -2], [0, 2, 0, 4], [0, 0, 0, 0]])     # = the bank's echelon at k=1
assert "0&2&0&4" in Q["solution"].replace(" ", "")
assert EX.pivots() == [(0, 0), (1, 1)]                     # x3 is free, x2 is NOT
x2v = sp.Rational(4, 2)
x1v = sp.expand(-2 + x2v - t)
assert x2v == 2 and x1v == -t
pE, dE = sp.Matrix([0, 2, 0]), sp.Matrix([-1, 0, 1])
genE = pE + t * dE
assert list(genE) == [x1v, x2v, t]
AE = X0[:, :3]
assert (AE * genE).applyfunc(sp.expand) == X0[:, 3]
assert AE * dE == sp.zeros(3, 1)
sol = sp.solve([x1 - x2 + x3 + 2, x1 + x2 + x3 - 2], [x1, x2], dict=True)[0]
assert sol == {x1: -x3, x2: 2}

# ---------------------------------------------------------------- stage pieces
MF1 = w.aug("f1", F1.M, 3, size=48, pivots=F1.pivots(), head=["x", "y", "z"])
MF2 = w.aug("f2", F2.M, 4, size=44, pivots=F2.pivots(), head=["x_1", "x_2", "x_3", "x_4"])
MX = w.states("mx", EX, size=44, pivots_last=EX.pivots())
SOL1 = (r'<div class="ps-big" id="g1" style="opacity:1">'
        r'<span id="g1-a" class="h">$\begin{pmatrix}x\\y\\z\end{pmatrix}=$</span>'
        r'<span id="g1-p" class="h">$\begin{pmatrix}-3\\5\\0\end{pmatrix}$</span>'
        r'<span id="g1-d" class="h">$+\,t\begin{pmatrix}3\\-2\\1\end{pmatrix}$</span></div>')
SOL2 = (r'<div class="ps-big h" id="g2" style="font-size:40px">'
        r'$\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}1\\0\\2\\0\end{pmatrix}'
        r'+s\begin{pmatrix}-2\\1\\0\\0\end{pmatrix}+t\begin{pmatrix}1\\0\\-3\\1\end{pmatrix}$</div>')
SOLX = (r'<div class="ps-big h" id="gx" style="font-size:44px">'
        r'$\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}=\begin{pmatrix}0\\2\\0\end{pmatrix}'
        r'+t\begin{pmatrix}-1\\0\\1\end{pmatrix}$</div>')

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        '<div dir="ltr" style="text-align:center;margin:4px 0">'
        '$\\begin{cases}x_1-x_2+x_3=-2\\\\x_1+kx_2+x_3=k+1\\\\kx_1+kx_2+x_3=2\\end{cases}$'
        '</div>עבור $k=1$ מצאו את הפתרונות של המערכת.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("כשיש משתנה חופשי, יש אינסוף פתרונות. אבל איך כותבים את כולם?"),
    P("בסרטון הזה נכתוב את קבוצת הפתרונות כפתרון פרטי, ועוד פרמטר כפול וקטור כיוון."),
    P("ובסוף נפתור סעיף כזה ממבחן.", hold=0.4),
], stage='<div class="kicker">P03 · מערכות משוואות עם פרמטר</div><h1>פתרון כללי: פרמטר חופשי</h1>'
         '<p>לכתוב את קבוצת הפתרונות כפתרון פרטי ועוד פרמטר כפול וקטור כיוון.</p>',
   layout="title")

ex1 = Scene("ex1", "משתנה חופשי אחד", [
    P("הנה מערכת שכבר מדורגת: $x+y-z=2$, וגם $y+2z=5$.",
      say="הנה מערכת שכבר מדורגת: אִקְס ועוד וַואי פחות זֶד שווה שתיים, וגם וַואי ועוד שתיים זֶד שווה חמש.",
      do=show("f1-pv-0-0", "f1-pv-1-1")),
    P("איברים מובילים יש בעמודות של $x$ ושל $y$. בעמודה של $z$ אין, ולכן $z$ חופשי.",
      say="איברים מובילים יש בעמודות של אִקְס ושל וַואי. בעמודה של זֶד אין, ולכן זֶד חופשי.",
      do=show("f1-col-2")),
    P("נותנים לו שם: $z=t$, כאשר $t$ הוא מספר ממשי כלשהו.",
      say="נותנים לו שם: זֶד שווה טִי, כאשר טִי הוא מספר ממשי כלשהו.", do=hide("f1-col-2") + show("c-1")),
    P("עכשיו עולים מלמטה. השורה השנייה: $y=5-2t$.",
      say="עכשיו עולים מלמטה. השורה השנייה: וַואי שווה חמש פחות שתיים טִי.", do=show("f1-row-1", "c-2")),
    P("השורה הראשונה: $x=2-y+z$. מציבים את $y$ ואת $z$.",
      say="השורה הראשונה: אִקְס שווה שתיים פחות וַואי ועוד זֶד. מציבים את וַואי ואת זֶד.",
      do=hide("f1-row-1") + show("f1-row-0")),
    P("שתיים פחות חמש זה מינוס שלוש. ומינוס כפול מינוס שתיים טִי נותן פלוס שתיים טִי, ועוד טִי: שלוש טִי.",
      do=show("c-3")),
    P("עכשיו כותבים את הפתרון כווקטור, ומפרידים את מה שתלוי ב-$t$ ממה שלא.",
      say="עכשיו כותבים את הפתרון כווקטור, ומפרידים את מה שתלוי בטִי ממה שלא.",
      do=hide("f1-row-0") + show("g1-a")),
    P("המספרים בלי $t$ הם הפתרון הפרטי: מינוס שלוש, חמש, אפס. זה הפתרון שמתקבל כש-$t=0$.",
      say="המספרים בלי טִי הם הפתרון הפרטי: מינוס שלוש, חמש, אפס. זה הפתרון שמתקבל כשטִי שווה אפס.",
      do=show("g1-p")),
    P("והמקדמים של $t$ הם וקטור הכיוון: שלוש, מינוס שתיים, אחת. האחת בסוף היא $z=t$ עצמו.",
      say="והמקדמים של טִי הם וקטור הכיוון: שלוש, מינוס שתיים, אחת. האחת בסוף היא זֶד שווה טִי עצמו.",
      do=show("g1-d", "c-4")),
    P("בדיקה עם $t=1$: הנקודה אפס, שלוש, אחת. אפס ועוד שלוש פחות אחת זה שתיים, ושלוש ועוד שתיים זה חמש.",
      say="בדיקה עם טִי שווה אחת: הנקודה אפס, שלוש, אחת. אפס ועוד שלוש פחות אחת זה שתיים, ושלוש ועוד שתיים זה חמש.",
      do=show("c-5"), hold=0.4),
], stage=f'<div class="ps-col">{MF1}{SOL1}</div>',
   panel=st.card("c-1", "rule", "🔑 משתנה חופשי: $z=t,\\ \\ t\\in\\mathbb{R}$")
         + st.card("c-2", "plain", "$y=5-2t$")
         + st.card("c-3", "plain", "$x=2-(5-2t)+t=-3+3t$")
         + st.card("c-4", "ex", "פתרון פרטי $+\\ t\\cdot$ וקטור כיוון")
         + st.card("c-5", "plain", "$t=1$: $\\ (0,3,1)$ ✓"))

why = Scene("why", "מה זה וקטור הכיוון", [
    P("למה זה עובד? הפתרון הפרטי לבדו כבר מקיים את המערכת.", do=show("w-1")),
    P("ווקטור הכיוון מקיים את אותה מערכת, אבל עם אפסים מימין לקו: שלוש פחות שתיים פחות אחת זה אפס.",
      do=show("w-2")),
    P("ומינוס שתיים ועוד פעמיים אחת זה שוב אפס. לכן הוספה של כל כפולה שלו לא מקלקלת את הפתרון.",
      do=show("w-3")),
    P("בשלושה נעלמים, אוסף כזה הוא ישר במרחב: נקודה אחת, וכיוון אחד.", do=show("w-4"), hold=0.4),
], stage=f'<div class="ps-col"><div class="ps-big">$\\begin{{pmatrix}}x\\\\y\\\\z\\end{{pmatrix}}='
         f'\\begin{{pmatrix}}-3\\\\5\\\\0\\end{{pmatrix}}+t\\begin{{pmatrix}}3\\\\-2\\\\1\\end{{pmatrix}}$</div></div>',
   panel=st.card("w-1", "plain", "$\\vec p=(-3,5,0)$: $\\ -3+5-0=2,\\ \\ 5+0=5$")
         + st.card("w-2", "rule", "🔑 $\\vec d$ פותר את המערכת ההומוגנית")
         + st.card("w-3", "plain", "$3-2-1=0,\\ \\ -2+2\\cdot1=0$")
         + st.card("w-4", "ex", "קבוצת הפתרונות: ישר"))

ex2 = Scene("ex2", "שני משתנים חופשיים", [
    P("ומה אם יש יותר ממשתנה חופשי אחד? הנה מערכת מדורגת עם ארבעה נעלמים.", do=show("f2")),
    P("איברים מובילים יש רק בעמודות של $x_1$ ו-$x_3$.",
      say="איברים מובילים יש רק בעמודות של אִקְס אחת ושל אִקְס שלוש.", do=show("f2-pv-0-0", "f2-pv-1-2")),
    P("לכן $x_2$ ו-$x_4$ חופשיים. כל אחד מקבל פרמטר משלו: $x_2=s$ ו-$x_4=t$.",
      say="לכן אִקְס שתיים ואִקְס ארבע חופשיים. כל אחד מקבל פרמטר משלו: אִקְס שתיים שווה אֶס, ואִקְס ארבע שווה טִי.",
      do=show("f2-col-1", "f2-col-3", "d-1")),
    P("מהשורה השנייה: $x_3=2-3t$.", say="מהשורה השנייה: אִקְס שלוש שווה שתיים פחות שלוש טִי.",
      do=hide("f2-col-1", "f2-col-3") + show("d-2")),
    P("ומהראשונה: $x_1=1-2s+t$.", say="ומהראשונה: אִקְס אחת שווה אחת פחות שתיים אֶס ועוד טִי.", do=show("d-3")),
    P("עכשיו יש פתרון פרטי, ועוד שני וקטורי כיוון: אחד כפול $s$ ואחד כפול $t$.",
      say="עכשיו יש פתרון פרטי, ועוד שני וקטורי כיוון: אחד כפול אֶס, ואחד כפול טִי.", do=show("g2")),
    P("שני פרמטרים חופשיים נותנים מישור של פתרונות, ולא ישר.", do=show("d-4")),
    P("וטיפ לבדיקה: בווקטור של $s$ יש אחת במקום של $x_2$ ואפס במקום של $x_4$. ובווקטור של $t$ להפך.",
      say="וטיפ לבדיקה: בווקטור של אֶס יש אחת במקום של אִקְס שתיים, ואפס במקום של אִקְס ארבע. ובווקטור של טִי להפך.",
      do=show("d-5"), hold=0.4),
], stage=f'<div class="ps-col">{MF2}{SOL2}</div>',
   panel=st.card("d-1", "rule", "🔑 כל משתנה חופשי מקבל פרמטר משלו")
         + st.card("d-2", "plain", "$x_3=2-3t$")
         + st.card("d-3", "plain", "$x_1=1-2s+t$")
         + st.card("d-4", "ex", "שני פרמטרים: מישור")
         + st.card("d-5", "trap", "⚠️ בשורות החופשיים: $1$ ו-$0$ בדיוק"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מערכת עם פרמטר $k$, ומבקשים את כל הפתרונות כאשר $k=1$.",
      say="שאלה ממבחן: מערכת עם פרמטר קֵיי, ומבקשים את כל הפתרונות כאשר קֵיי שווה אחת."),
    P("מציבים $k=1$. השורה השנייה והשלישית הופכות לאותה משוואה בדיוק.",
      say="מציבים קֵיי שווה אחת. השורה השנייה והשלישית הופכות לאותה משוואה בדיוק.",
      do=show("mx-s0", "mx-s0-row-1", "mx-s0-row-2")),
    P("מהשנייה ומהשלישית מחסירים את הראשונה.",
      do=hide("mx-s0", "mx-s0-row-1", "mx-s0-row-2") + show("mx-s2")),
    P("ומהשלישית מחסירים את השנייה. נשארת שורת אפסים שלמה: אין סתירה.",
      do=hide("mx-s2") + show("mx-s3", "e-1")),
    P("איברים מובילים: אחת בעמודה של $x_1$, ושתיים בעמודה של $x_2$.",
      say="איברים מובילים: אחת בעמודה של אִקְס אחת, ושתיים בעמודה של אִקְס שתיים.",
      do=show("mx-s3-pv-0-0", "mx-s3-pv-1-1")),
    P("והמלכודת: $x_2$ אינו חופשי! יש לו איבר מוביל. החופשי הוא $x_3$.",
      say="והמלכודת: אִקְס שתיים אינו חופשי! יש לו איבר מוביל. החופשי הוא אִקְס שלוש.",
      do=show("mx-s3-col-2", "e-t")),
    P("אז $x_3=t$. מהשורה השנייה: שתיים $x_2$ שווה ארבע, ולכן $x_2=2$, בלי $t$ בכלל.",
      say="אז אִקְס שלוש שווה טִי. מהשורה השנייה: שתיים אִקְס שתיים שווה ארבע, ולכן אִקְס שתיים שווה שתיים, בלי טִי בכלל.",
      do=hide("mx-s3-col-2") + show("e-2")),
    P("מהראשונה: $x_1=-2+x_2-x_3$, כלומר מינוס שתיים ועוד שתיים פחות $t$: מינוס $t$.",
      say="מהראשונה: אִקְס אחת שווה מינוס שתיים ועוד אִקְס שתיים פחות אִקְס שלוש. כלומר מינוס שתיים ועוד שתיים פחות טִי: מינוס טִי.",
      do=show("e-3")),
    P("שימו לב לסימן: $x_1$ הוא מינוס $t$, ולא $t$.",
      say="שימו לב לסימן: אִקְס אחת הוא מינוס טִי, ולא טִי."),
    P("ובצורה וקטורית: הפתרון הפרטי אפס, שתיים, אפס, ועוד $t$ כפול מינוס אחת, אפס, אחת.",
      say="ובצורה וקטורית: הפתרון הפרטי אפס, שתיים, אפס, ועוד טִי כפול מינוס אחת, אפס, אחת.",
      do=show("gx")),
    P("בדיקה: מינוס $t$ פחות שתיים ועוד $t$ זה מינוס שתיים, ומינוס $t$ ועוד שתיים ועוד $t$ זה שתיים.",
      say="בדיקה: מינוס טִי פחות שתיים ועוד טִי זה מינוס שתיים. ומינוס טִי ועוד שתיים ועוד טִי זה שתיים.",
      do=show("e-4"), hold=0.5),
], stage=f'<div class="ps-col">{MX}{SOLX}</div>',
   panel=STEM
         + st.card("e-1", "plain", "$k=1$: $\\ (0\\ \\ 0\\ \\ 0\\,|\\,0)$, אין סתירה")
         + st.card("e-t", "trap", "⚠️ החופשי הוא $x_3$, לא $x_2$")
         + st.card("e-2", "plain", "$x_3=t,\\ \\ x_2=2$")
         + st.card("e-3", "plain", "$x_1=-2+2-t=-t$")
         + st.card("e-4", "rule", "🔑 בודקים במערכת המקורית ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לכל משתנה חופשי נותנים פרמטר משלו.", do=show("r-1")),
    P("מבטאים את שאר הנעלמים מלמטה למעלה, וזהירים עם הסימנים.", do=show("r-2")),
    P("כותבים פתרון פרטי, ועוד פרמטר כפול וקטור כיוון. פרמטר אחד: ישר. שניים: מישור.", do=show("r-3")),
    P("ובודקים בהצבה במערכת המקורית. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="ps-col"><div class="ps-big">$\\vec x=\\vec p+t\\,\\vec d$</div></div>',
   panel=st.card("r-1", "rule", "🔑 חופשי $\\Rightarrow$ פרמטר: $z=t$")
         + st.card("r-2", "plain", "מלמטה למעלה, זהירות בסימנים")
         + st.card("r-3", "rule", "🔑 $\\vec p$ ועוד $t\\vec d$: ישר; שני פרמטרים: מישור")
         + st.card("r-4", "trap", "⚠️ בודקים במערכת המקורית"))

VIDEO = Video("P03", "param_systems", "פתרון כללי: פרמטר חופשי", [title, ex1, why, ex2, exam, recap],
              bank={"19A-A-Q2c": None})
