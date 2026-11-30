# -*- coding: utf-8 -*-
"""B09 · מבחן גמר: תת-מרחבים, בסיס ומימד — boss walkthrough (build: tools/video/vid.py B09).

Source: courses/basis_dim/C09.js (boss). The video never solves its own boss items (24A-A-Q4a, 23A-A-Q4b,
24A-A-Q4c, 23A-A-Q4d, 24A-A-Q5d, 25B-A-Q5d) nor anything in their contexts; it walks through three fresh exam parts
(all open, bank key None):
  22A-A-Q4c  W1∩W2 for the planes through 0 with normals (1,2,-1) and (2,1,-1): Sp{(1,1,3)}, dim 1
             (solved by method A, both conditions together; the bank equates combinations and gets the same line).
  25A-A-Q4a  bases of W1={p(0)=p'(0)=p''(0)} and W2={q'(0)=0} in R3[x]: {x^3, x^2+2x+2}, dim 2; {x^3, x^2, 1}, dim 3.
             Trap (bank pitfall): p''(0)=2b, not b.
  25A-B-Q5d  [I]_C^B in R1[x] for B=(20+20x, 25+24x), C=(1+3x, 3+10x): (140 178; -40 -51), by reducing (C|B).
             Decision on its look-alike: the boss item 25B-A-Q5d has B=(1+3x, 2+4x), C=(1+4x, 3+8x) and asks for
             [p]_C given [p]_B=(20,25). Different bases, different matrix, different question: not a content twin.
             The video only builds the transition matrix, never converts a coordinate vector, and never uses
             C=(1+4x,3+8x), B=(1+3x,2+4x) or the vector (20,25) as coordinates.
No new worked example (boss walkthrough); a short reminder of the three recipes only.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_basis_dim as bd
import app_config

assert not {"22A-A-Q4c", "25A-A-Q4a", "25A-B-Q5d"} & app_config.quiz_ids()

# ---------------------------------------------------------------- 22A-A-Q4c
Q1 = BANK["22A-A-Q4c"]
assert Q1["contextId"] == "22A-A-c4" and Q1.get("correctId") is None
x, y, z = sp.symbols("x y z")
n1, n2 = sp.Matrix([1, 2, -1]), sp.Matrix([2, 1, -1])
r = sp.Matrix([x, y, z])
e1, e2 = (n1.T * r)[0], (n2.T * r)[0]
assert sp.expand(e2 - e1) == x - y
s1 = sp.solve([e1, e2], [y, z], dict=True)[0]
assert s1 == {y: x, z: 3 * x}
w = sp.Matrix([1, 1, 3])
assert (n1.T * w)[0] == 0 and (n2.T * w)[0] == 0 and n1.cross(n2) == -w
assert "\\begin{pmatrix}1\\\\1\\\\3\\end{pmatrix}" in Q1["solution"]

# ---------------------------------------------------------------- 25A-A-Q4a
Q2 = BANK["25A-A-Q4a"]
assert Q2["contextId"] == "25A-A-c4" and Q2.get("correctId") is None
X = sp.symbols("X")
a, b, c, d = sp.symbols("a b c d")
p = a * X ** 3 + b * X ** 2 + c * X + d
p0, p1, p2 = p.subs(X, 0), sp.diff(p, X).subs(X, 0), sp.diff(p, X, 2).subs(X, 0)
assert (p0, p1, p2) == (d, c, 2 * b)
sW1 = sp.solve([p0 - p1, p1 - p2], [c, d], dict=True)[0]
assert sW1 == {c: 2 * b, d: 2 * b}
assert sp.expand(p.subs(sW1) - (a * X ** 3 + b * (X ** 2 + 2 * X + 2))) == 0
f = X ** 2 + 2 * X + 2
assert f.subs(X, 0) == sp.diff(f, X).subs(X, 0) == sp.diff(f, X, 2).subs(X, 0) == 2
wrong = X ** 2 + X + 1                                             # from p''(0)=b: fails, p''(0)=2 but p(0)=1
assert wrong.subs(X, 0) != sp.diff(wrong, X, 2).subs(X, 0)
assert sp.solve(p1, c) == [0]                                      # W2: c = 0 -> {x^3, x^2, 1}
assert sp.Matrix([[1, 0, 0, 0], [0, 1, 2, 2]]).rank() == 2
assert "x^2+2x+2" in Q2["solution"] and "\\dim W_2=3" in Q2["solution"]

# ---------------------------------------------------------------- 25A-B-Q5d
Q3 = BANK["25A-B-Q5d"]
assert Q3.get("correctId") is None and "20+20x" in Q3["question"]
B = [sp.Matrix([20, 20]), sp.Matrix([25, 24])]                     # coordinates (constant, x) w.r.t. E=(1,x)
C = [sp.Matrix([1, 3]), sp.Matrix([3, 10])]
EX = ps.Elim(sp.Matrix.hstack(*C, *B).tolist(), 3).add(1, -3, 0).add(0, -3, 1)
assert EX.states[1][0] == sp.Matrix([[1, 3, 20, 25], [0, 1, -40, -51]])
assert EX.M == sp.Matrix([[1, 0, 140, 178], [0, 1, -40, -51]])
T = EX.M[:, 2:]
assert T == sp.Matrix.hstack(*C).inv() * sp.Matrix.hstack(*B)
assert 140 * C[0] - 40 * C[1] == B[0] and 178 * C[0] - 51 * C[1] == B[1]
assert (140 - 120, 420 - 400) == (20, 20) and sp.Matrix.hstack(*C).det() == 1
assert "140&178\\\\-40&-51" in Q3["solution"]
# not a twin of the boss item 25B-A-Q5d
QB = BANK["25B-A-Q5d"]
assert "1+4x" in QB["question"] and "1+4x" not in Q3["question"] and "\\begin{pmatrix}20\\\\25\\end{pmatrix}" in QB["question"]

# ---------------------------------------------------------------- stage pieces
L1 = bd.lines("a", ["W_1:\\ x+2y-z=0", "W_2:\\ 2x+y-z=0", "(2x+y-z)-(x+2y-z)=x-y=0", "y=x,\\ \\ z=x+2y=3x",
                    "(x,x,3x)=x(1,1,3)", "W_1\\cap W_2=\\mathrm{Sp}\\{(1,1,3)\\},\\ \\ \\dim=1"], size=38, gap=20)
L2 = bd.lines("b", ["p=ax^3+bx^2+cx+d", "p(0)=d,\\ \\ p'(0)=c,\\ \\ p''(0)=2b", "W_1:\\ d=c=2b",
                    "p=ax^3+b(x^2+2x+2)", "W_1:\\ \\{x^3,\\ x^2+2x+2\\},\\ \\dim=2", "W_2:\\ c=0,\\ \\ \\{x^3,\\ x^2,\\ 1\\},\\ \\dim=3"],
               size=36, gap=18)
M3 = bd.plain_states("m", EX, size=46)
L3 = bd.lines("c", ["20+20x\\to(20,20),\\ \\ 1+3x\\to(1,3)", "[I]_C^B=\\begin{pmatrix}140&178\\\\-40&-51\\end{pmatrix}",
                    "140(1+3x)-40(3+10x)=20+20x"], size=36, gap=18)

S1 = (f'<div class="qstem"><span class="qid">{Q1["id"]}</span>$W_1=\\{{r\\perp(1,2,-1)\\}}$, $\\ W_2=\\{{r\\perp(2,1,-1)\\}}$ '
      'ב-$\\mathbb{R}^3$. מצאו בסיס ומימד של $W_1\\cap W_2$.</div>')
S2 = (f'<div class="qstem"><span class="qid">{Q2["id"]}</span>ב-$\\mathbb{{R}}_3[x]$: $W_1=\\{{p(0)=p\'(0)=p\'\'(0)\\}}$, '
      '$W_2=\\{q\'(0)=0\\}$. מצאו בסיס ומימד של שניהם.</div>')
S3 = (f'<div class="qstem"><span class="qid">{Q3["id"]}</span>ב-$\\mathbb{{R}}_1[x]$: $B=(20+20x,\\ 25+24x)$, '
      '$C=(1+3x,\\ 3+10x)$. מצאו את $[I]_C^B$.</div>')

title = Scene("title", "", [
    P("זה מבחן הגמר של הקורס: תת-מרחבים, בסיס ומימד."),
    P("נפתור יחד שלוש שאלות אמיתיות ממבחנים: חיתוך, בסיסים בפולינומים, ומטריצת מעבר."),
    P("בכל אחת נעצור על המלכודת שלה.", hold=0.4),
], stage='<div class="kicker">B09 · תת-מרחבים, בסיס ומימד</div><h1>מבחן גמר: תת-מרחבים, בסיס ומימד</h1>'
         '<p>שאלות אמיתיות ממבחנים: בסיס ומימד, חיתוך, ומטריצת מעבר.</p>',
   layout="title")

intro = Scene("intro", "תזכורת", [
    P("שלושה מתכונים מלווים אותנו."),
    P("תת-מרחב בתנאים: וקטור כללי, פותרים, ומפרקים לפי המשתנים החופשיים.", do=show("i-1")),
    P("חיתוך: כשיש תנאים, פותרים את כולם יחד.", do=show("i-2")),
    P("ומטריצת מעבר: מדרגים את $C$ ליד $B$. העמודות הן וקטורי $B$ בקואורדינטות לפי $C$.",
      say="ומטריצת מעבר: מדרגים את סִי ליד בִּי. העמודות הן וקטורי בִּי בקואורדינטות לפי סִי.", do=show("i-3")),
    P("ובסוף כל סעיף, בודקים תשובה אחת ישירות.", do=show("i-4"), hold=0.4),
], stage='<div class="ps-col"><div class="ps-big" style="font-size:150px">🏆</div></div>',
   panel=st.card("i-1", "plain", "בתנאים: כללי, פותרים, מפרקים")
         + st.card("i-2", "plain", "חיתוך: כל התנאים יחד")
         + st.card("i-3", "plain", "מעבר: $(C\\,|\\,B)\\to(I\\,|\\,[I]_C^B)$")
         + st.card("i-4", "rule", "🔑 בודקים תשובה אחת"))

q1 = Scene("q1", "שאלה 1: חיתוך", [
    P("שאלה ראשונה: $W_1$ הוא כל הוקטורים שמאונכים לוקטור אחד, ו-$W_2$ כל המאונכים לוקטור אחר. מה החיתוך?",
      say="שאלה ראשונה: דַאבְּלְיוּ אחת הוא כל הוקטורים שמאונכים לוקטור אחד, ודַאבְּלְיוּ שתיים כל המאונכים לוקטור אחר. מה החיתוך?"),
    P("מאונך פירושו מכפלה סקלרית אפס. אז כל מרחב הוא מישור עם משוואה אחת.", do=show("a-0", "a-1", "p-1")),
    P("החיתוך מקיים את שתי המשוואות. מחסירים את הראשונה מהשנייה, ונשאר $x-y=0$.",
      say="החיתוך מקיים את שתי המשוואות. מחסירים את הראשונה מהשנייה, ונשאר אִקְס פחות וַואי שווה אפס.",
      do=show("a-2")),
    P("אז $y=x$, ומהמשוואה הראשונה $z$ שווה $x$ ועוד פעמיים $y$, כלומר שלוש $x$.",
      say="אז וַואי שווה אִקְס, ומהמשוואה הראשונה זֶד שווה אִקְס ועוד פעמיים וַואי, כלומר שלוש אִקְס.", do=show("a-3")),
    P("הוקטור הכללי: $x$ כפול אחת, אחת, שלוש. משתנה חופשי אחד.",
      say="הוקטור הכללי: אִקְס כפול אחת, אחת, שלוש. משתנה חופשי אחד.", do=show("a-4")),
    P("החיתוך הוא ישר: הבסיס אחת, אחת, שלוש, והמימד אחת.", do=show("a-5", "p-2")),
    P("בדיקה: אחת ועוד שתיים פחות שלוש, אפס. ושתיים ועוד אחת פחות שלוש, אפס. מאונך לשניהם.", do=show("p-3")),
    P("והמלכודת: אם עובדים בשיטת הצירופים, קל לאבד סימן מינוס כשמציבים חזרה. בשיטת התנאים אין את הסכנה הזו.",
      do=show("p-t"), hold=0.4),
], stage=f'<div class="ps-col">{L1}</div>',
   panel=S1
         + st.card("p-1", "plain", "מאונך = מכפלה סקלרית אפס")
         + st.card("p-2", "rule", "🔑 בסיס: $(1,1,3)$, מימד $1$")
         + st.card("p-3", "plain", "✓ $1+2-3=0,\\ \\ 2+1-3=0$")
         + st.card("p-t", "trap", "⚠️ בהצבה חזרה: שומרים על הסימנים"))

q2 = Scene("q2", "שאלה 2: פולינומים", [
    P("שאלה שנייה: פולינומים ממעלה שלוש לכל היותר. $W_1$: הערך, הנגזרת והנגזרת השנייה באפס שוות.",
      say="שאלה שנייה: פולינומים ממעלה שלוש לכל היותר. דַאבְּלְיוּ אחת: הערך, הנגזרת והנגזרת השנייה באפס שוות."),
    P("פולינום כללי, ומחשבים כל ערך באפס.", do=show("b-0")),
    P("הערך באפס הוא $d$. הנגזרת באפס היא $c$. והנגזרת השנייה באפס היא פעמיים $b$.",
      say="הערך באפס הוא דִּי. הנגזרת באפס היא סִי. והנגזרת השנייה באפס היא פעמיים בִּי.", do=show("b-1")),
    P("וכאן המלכודת: לא $b$, אלא פעמיים $b$. הגזירה של $x$ בריבוע מורידה שתיים.",
      say="וכאן המלכודת: לא בִּי, אלא פעמיים בִּי. הגזירה של אִקְס בריבוע מורידה שתיים.", do=show("q-t")),
    P("התנאי: $d$ ו-$c$ שווים שניהם לפעמיים $b$. החופשיים הם $a$ ו-$b$.",
      say="התנאי: דִּי וסִי שווים שניהם לפעמיים בִּי. החופשיים הם אֵיי ובִּי.", do=show("b-2")),
    P("מפרקים: $a$ כפול $x$ בשלישית, ועוד $b$ כפול $x$ בריבוע ועוד שתיים $x$ ועוד שתיים.",
      say="מפרקים: אֵיי כפול אִקְס בשלישית, ועוד בִּי כפול אִקְס בריבוע ועוד שתיים אִקְס ועוד שתיים.", do=show("b-3")),
    P("הבסיס של $W_1$: שני הפולינומים האלה, ומימד שתיים. בדיקה: לפולינום השני הערך, הנגזרת והנגזרת השנייה באפס כולן שתיים.",
      say="הבסיס של דַאבְּלְיוּ אחת: שני הפולינומים האלה, ומימד שתיים. בדיקה: לפולינום השני הערך, הנגזרת והנגזרת השנייה באפס כולן שתיים.",
      do=show("b-4", "q-1")),
    P("ו-$W_2$: הנגזרת באפס היא $c$, אז $c=0$. נשארים $x$ בשלישית, $x$ בריבוע, ואחת. מימד שלוש.",
      say="ודַאבְּלְיוּ שתיים: הנגזרת באפס היא סִי, אז סִי שווה אפס. נשארים אִקְס בשלישית, אִקְס בריבוע, ואחת. מימד שלוש.",
      do=show("b-5", "q-2")),
    P("ושימו לב: $x$ לבדו לא בבסיס של $W_2$, כי המקדם שלו התאפס.",
      say="ושימו לב: אִקְס לבדו לא בבסיס של דַאבְּלְיוּ שתיים, כי המקדם שלו התאפס.", hold=0.4),
], stage=f'<div class="ps-col">{L2}</div>',
   panel=S2
         + st.card("q-t", "trap", "⚠️ $p''(0)=2b$, לא $b$")
         + st.card("q-1", "rule", "🔑 $W_1$: $\\ \\{x^3,\\ x^2+2x+2\\}$, מימד $2$")
         + st.card("q-2", "rule", "🔑 $W_2$: $\\ \\{x^3,\\ x^2,\\ 1\\}$, מימד $3$"))

q3 = Scene("q3", "שאלה 3: מטריצת מעבר", [
    P("שאלה שלישית: שני בסיסים של פולינומים ממעלה אחת לכל היותר. מצאו את מטריצת המעבר מ-$B$ ל-$C$.",
      say="שאלה שלישית: שני בסיסים של פולינומים ממעלה אחת לכל היותר. מצאו את מטריצת המעבר מבִּי לסִי."),
    P("קודם הופכים כל פולינום לוקטור: המקדם החופשי, ואחריו המקדם של $x$.",
      say="קודם הופכים כל פולינום לוקטור: המקדם החופשי, ואחריו המקדם של אִקְס.", do=show("c-0")),
    P("ומדרגים: משמאל וקטורי $C$ כעמודות, ומימין וקטורי $B$ כעמודות.",
      say="ומדרגים: משמאל וקטורי סִי כעמודות, ומימין וקטורי בִּי כעמודות.", do=show("m-s0", "m-s0-col-0", "m-s0-col-1")),
    P("מהשורה השנייה מחסירים שלוש פעמים את הראשונה.", do=hide("m-s0", "m-s0-col-0", "m-s0-col-1") + show("m-s1")),
    P("ומהראשונה מחסירים שלוש פעמים את השנייה. משמאל, מטריצת היחידה.", do=hide("m-s1") + show("m-s2")),
    P("מימין: מאה ארבעים, מאה שבעים ושמונה, מינוס ארבעים, מינוס חמישים ואחת.",
      do=show("m-s2-col-2", "m-s2-col-3", "c-1", "r-1")),
    P("מספרים גדולים, אז בודקים עמודה: מאה ארבעים פעמים הפולינום הראשון של $C$, פחות ארבעים פעמים השני.",
      say="מספרים גדולים, אז בודקים עמודה: מאה ארבעים פעמים הפולינום הראשון של סִי, פחות ארבעים פעמים השני."),
    P("המקדם החופשי: מאה ארבעים פחות מאה עשרים, עשרים. ושל $x$: ארבע מאות עשרים פחות ארבע מאות, עשרים. זה הפולינום הראשון של $B$.",
      say="המקדם החופשי: מאה ארבעים פחות מאה עשרים, עשרים. ושל אִקְס: ארבע מאות עשרים פחות ארבע מאות, עשרים. זה הפולינום הראשון של בִּי.",
      do=show("c-2", "r-2")),
    P("והמלכודות: לכתוב את הפולינומים כשורות, או להפוך את הכיוון. כל אחת מהן נותנת מטריצה אחרת.",
      do=show("r-t"), hold=0.5),
], stage=f'<div class="ps-col">{M3}{L3}</div>',
   panel=S3
         + st.card("r-1", "rule", "🔑 $[I]_C^B$ = הצד הימני")
         + st.card("r-2", "plain", "✓ עמודה ראשונה נבדקה")
         + st.card("r-t", "trap", "⚠️ עמודות, ו-$C$ משמאל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הקורס: תת-מרחב בתנאים פותרים לוקטור כללי, ומפרקים לפי המשתנים החופשיים.", do=show("s-1")),
    P("חיתוך של מרחבים בתנאים: כל התנאים יחד. ובפרישות: משווים צירופים ומציבים חזרה.", do=show("s-2")),
    P("מטריצת מעבר: מדרגים את $C$ ליד $B$.", say="מטריצת מעבר: מדרגים את סִי ליד בִּי.", do=show("s-3")),
    P("ותמיד כותבים את הוקטורים עצמם, ובודקים אחד מהם. בהצלחה במבחן!", do=show("s-4"), hold=0.6),
], stage='<div class="ps-col"><div class="ps-big" style="font-size:150px">🏆</div></div>',
   panel=st.card("s-1", "rule", "🔑 כללי, פותרים, מפרקים")
         + st.card("s-2", "rule", "🔑 חיתוך: תנאים יחד, או צירופים")
         + st.card("s-3", "rule", "🔑 $(C\\,|\\,B)\\to(I\\,|\\,[I]_C^B)$")
         + st.card("s-4", "trap", "⚠️ כותבים וקטורים, ובודקים אחד"))

VIDEO = Video("B09", "basis_dim", "מבחן גמר: תת-מרחבים, בסיס ומימד", [title, intro, q1, q2, q3, recap],
              bank={"22A-A-Q4c": None, "25A-A-Q4a": None, "25A-B-Q5d": None})
