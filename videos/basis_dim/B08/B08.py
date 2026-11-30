# -*- coding: utf-8 -*-
"""B08 · קואורדינטות ומטריצת מעבר — video script (build: tools/video/vid.py B08).

Source: courses/basis_dim/C08.js (goal: coordinate vectors, the transition matrix, converting coordinates).
Exam anchor: 25A-A-Q5d (transition matrix [I]_C^B for B=((2,2),(0,5)), C=((1,3),(2,7)) in R^2), an open part
(bank key None) no guided quiz uses; answer (10 -10; -4 5). Solved with the bank's method 2, row reducing (C | B).
Trap (bank pitfall): the direction; reducing (B | C) gives the other transition matrix; and writing basis vectors
as rows. One column is checked directly: 10(1,3) - 4(2,7) = (2,2).
Avoided on purpose: every C08 quiz item ((5,3) in ((1,1),(1,-1)), 4+3x+2x^2 in (1,1+x,1+x+x^2), the formula question
C08-Q3 (so the video never states the product formula with the inverse; it uses the column definition and the
(C|B) reduction), B=((1,0),(1,1)) / C=((2,1),(1,1)), the matrix (1 0;-1 1) and its inverse in Q5/Q6) and the lesson's
B=((1,2),(0,1)), C=((1,0),(1,1)). Also the boss items 24A-A-Q5d and 25B-A-Q5d.
Worked examples are new: B=((1,2),(1,3)), v=(4,9) -> [v]_B=(3,1); [I]_C^B for B=((1,0),(1,2)), C=((1,1),(0,1)):
columns = C-coordinates of the B vectors -> (1 1; -1 1), checked on [v]_B=(1,1).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_basis_dim as bd

# ---------------------------------------------------------------- example 1: coordinates
E1 = ps.Elim([[1, 1, 4], [2, 3, 9]], 2).add(1, -2, 0)
assert E1.M == sp.Matrix([[1, 1, 4], [0, 1, 1]])
assert 3 * sp.Matrix([1, 2]) + 1 * sp.Matrix([1, 3]) == sp.Matrix([4, 9])
assert 1 * sp.Matrix([1, 2]) + 3 * sp.Matrix([1, 3]) != sp.Matrix([4, 9])     # order matters: (1,3) is wrong

# ---------------------------------------------------------------- example 2: transition matrix by definition
b1, b2 = sp.Matrix([1, 0]), sp.Matrix([1, 2])
c1, c2 = sp.Matrix([1, 1]), sp.Matrix([0, 1])
Cm = c1.row_join(c2)
k1, k2 = Cm.solve(b1), Cm.solve(b2)
assert k1 == sp.Matrix([1, -1]) and k2 == sp.Matrix([1, 1])
T = k1.row_join(k2)
assert T == sp.Matrix([[1, 1], [-1, 1]])
vB = sp.Matrix([1, 1])
v = vB[0] * b1 + vB[1] * b2
assert v == sp.Matrix([2, 2]) and Cm.solve(v) == sp.Matrix([2, 0]) and T * vB == sp.Matrix([2, 0])

# ---------------------------------------------------------------- exam 25A-A-Q5d
Q = BANK["25A-A-Q5d"]
assert Q.get("correctId") is None and "[I]_C^B" in Q["question"]
B1, B2 = sp.Matrix([2, 2]), sp.Matrix([0, 5])
C1, C2 = sp.Matrix([1, 3]), sp.Matrix([2, 7])
CB = C1.row_join(C2).row_join(B1).row_join(B2)
EX = ps.Elim(CB.tolist(), 3).add(1, -3, 0).add(0, -2, 1)
assert EX.states[1][0] == sp.Matrix([[1, 2, 2, 0], [0, 1, -4, 5]])
assert EX.M == sp.Matrix([[1, 0, 10, -10], [0, 1, -4, 5]])
TX = EX.M[:, 2:]
assert TX == sp.Matrix([[10, -10], [-4, 5]])
assert TX == C1.row_join(C2).inv() * B1.row_join(B2)                   # agrees with the bank's method 1
assert 10 * C1 - 4 * C2 == B1 and -10 * C1 + 5 * C2 == B2
assert (10 - 8, 30 - 28) == (2, 2)
wrong = sp.Matrix(B1.row_join(B2).row_join(C1).row_join(C2)).rref()[0][:, 2:]   # reducing (B | C): the other direction
assert wrong == TX.inv() and wrong != TX
assert "10&-10\\\\-4&5" in Q["solution"]

# ---------------------------------------------------------------- stage pieces
M1 = ps.states("m1", E1, size=50)
L1 = bd.lines("l1", ["B=\\big((1,2),\\,(1,3)\\big),\\ \\ v=(4,9)", "c_1(1,2)+c_2(1,3)=(4,9)",
                     "[v]_B=\\begin{pmatrix}3\\\\1\\end{pmatrix}"], size=40, gap=22)
EX2 = bd.lines("e2", ["B=\\big((1,0),\\,(1,2)\\big),\\ \\ C=\\big((1,1),\\,(0,1)\\big)",
                      "(1,0)=1\\cdot(1,1)-1\\cdot(0,1)", "(1,2)=1\\cdot(1,1)+1\\cdot(0,1)",
                      "[I]_C^B=\\begin{pmatrix}1&1\\\\-1&1\\end{pmatrix}",
                      "\\begin{pmatrix}1&1\\\\-1&1\\end{pmatrix}\\begin{pmatrix}1\\\\1\\end{pmatrix}=\\begin{pmatrix}2\\\\0\\end{pmatrix},\\ \\ (2,2)=2(1,1)+0(0,1)"],
               size=36, gap=20)
MX = bd.plain_states("mx", EX, size=48)
LX = bd.lines("lx", ["(C\\,|\\,B)\\ \\to\\ (I\\,|\\,[I]_C^B)", "[I]_C^B=\\begin{pmatrix}10&-10\\\\-4&5\\end{pmatrix}",
                     "10(1,3)-4(2,7)=(2,2)"], size=38, gap=20)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>בסיסים של $\\mathbb{{R}}^2$: '
        '$B=\\big((2,2),(0,5)\\big)$, $\\ C=\\big((1,3),(2,7)\\big)$. מצאו את מטריצת המעבר $[I]_C^B$ מבסיס $B$ לבסיס $C$.</div>')

title = Scene("title", "", [
    P("בסרטון הזה נכיר קואורדינטות לפי בסיס, ומטריצת מעבר בין שני בסיסים."),
    P("נחשב וקטור קואורדינטות, נבנה מטריצת מעבר עמודה אחר עמודה, ונראה איך היא ממירה."),
    P("ובסוף נחשב מטריצת מעבר ממבחן בדירוג אחד, ונבדוק עמודה.", hold=0.4),
], stage='<div class="kicker">B08 · תת-מרחבים, בסיס ומימד</div><h1>קואורדינטות ומטריצת מעבר</h1>'
         '<p>לחשב וקטור קואורדינטות, מטריצת מעבר בין בסיסים, ולהמיר קואורדינטות.</p>',
   layout="title")

ex1 = Scene("ex1", "וקטור קואורדינטות", [
    P("בסיס סדור הוא רשימת וקטורים בסדר קבוע. כל וקטור הוא צירוף יחיד שלהם.", do=show("a-0")),
    P("המקדמים של הצירוף, באותו סדר, הם הקואורדינטות של הוקטור לפי הבסיס.", do=show("a-1")),
    P("לדוגמה: הבסיס אחת, שתיים, ואחת, שלוש. והוקטור ארבע, תשע.", do=show("l1-0")),
    P("מחפשים מקדמים: זו מערכת, והוקטורים של הבסיס נכנסים כעמודות.", do=show("l1-1", "m1-s0")),
    P("מחסירים מהשורה השנייה פעמיים את הראשונה.", do=hide("m1-s0") + show("m1-s1")),
    P("ומקבלים: המקדם השני אחת, והראשון ארבע פחות אחת, כלומר שלוש.", do=show("l1-2", "a-2")),
    P("בדיקה: שלוש פעמים אחת, שתיים, ועוד אחת, שלוש, נותן ארבע, תשע.", hold=0.2),
    P("והסדר חשוב: אם מחליפים את סדר הבסיס, מתחלף גם סדר הקואורדינטות.", do=show("a-t"), hold=0.4),
], stage=f'<div class="ps-col">{L1}{M1}</div>',
   panel=st.card("a-0", "plain", "בסיס סדור: הסדר קבוע")
         + st.card("a-1", "rule", "🔑 $[v]_B$ = מקדמי הצירוף, לפי הסדר")
         + st.card("a-2", "plain", "$(4,9)=3(1,2)+1(1,3)$")
         + st.card("a-t", "trap", "⚠️ סדר אחר בבסיס, סדר אחר בקואורדינטות"))

ex2 = Scene("ex2", "מטריצת מעבר", [
    P("עכשיו שני בסיסים, $B$ ו-$C$. מטריצת המעבר מ-$B$ ל-$C$ הופכת קואורדינטות לפי $B$ לקואורדינטות לפי $C$.",
      say="עכשיו שני בסיסים, בִּי וסִי. מטריצת המעבר מבִּי לסִי הופכת קואורדינטות לפי בִּי לקואורדינטות לפי סִי.",
      do=show("e2-0")),
    P("ההגדרה: העמודה הראשונה שלה היא הקואורדינטות של הוקטור הראשון של $B$, לפי $C$.",
      say="ההגדרה: העמודה הראשונה שלה היא הקואורדינטות של הוקטור הראשון של בִּי, לפי סִי.", do=show("b-1")),
    P("הוקטור אחת, אפס: פעם אחת הוקטור הראשון של $C$, פחות פעם אחת השני. העמודה: אחת, מינוס אחת.",
      say="הוקטור אחת, אפס: פעם אחת הוקטור הראשון של סִי, פחות פעם אחת השני. העמודה: אחת, מינוס אחת.",
      do=show("e2-1")),
    P("הוקטור אחת, שתיים: אחת ועוד אחת. העמודה השנייה: אחת, אחת.", do=show("e2-2")),
    P("וזו מטריצת המעבר.", do=show("e2-3")),
    P("נבדוק שהיא ממירה. ניקח וקטור שהקואורדינטות שלו לפי $B$ הן אחת, אחת. זה סכום שני וקטורי $B$: שתיים, שתיים.",
      say="נבדוק שהיא ממירה. ניקח וקטור שהקואורדינטות שלו לפי בִּי הן אחת, אחת. זה סכום שני וקטורי בִּי: שתיים, שתיים."),
    P("המטריצה כפול אחת, אחת, נותנת שתיים, אפס. ובאמת שתיים, שתיים הוא פעמיים הוקטור הראשון של $C$.",
      say="המטריצה כפול אחת, אחת, נותנת שתיים, אפס. ובאמת שתיים, שתיים הוא פעמיים הוקטור הראשון של סִי.",
      do=show("e2-4", "b-2"), hold=0.4),
], stage=f'<div class="ps-col">{EX2}</div>',
   panel=st.card("b-1", "rule", "🔑 עמודה $j$ של $[I]_C^B$ היא $[b_j]_C$")
         + st.card("b-2", "plain", "✓ $[v]_C=[I]_C^B\\,[v]_B$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: שני בסיסים של $\\mathbb{R}^2$. מצאו את מטריצת המעבר מ-$B$ ל-$C$.",
      say="שאלה ממבחן: שני בסיסים של אָר שתיים. מצאו את מטריצת המעבר מבִּי לסִי."),
    P("לפי ההגדרה צריך לפתור שתי מערכות, עם אותה מטריצה של $C$. אז פותרים את שתיהן בבת אחת.",
      say="לפי ההגדרה צריך לפתור שתי מערכות, עם אותה מטריצה של סִי. אז פותרים את שתיהן בבת אחת."),
    P("כותבים משמאל את וקטורי $C$ כעמודות, ומימין את וקטורי $B$ כעמודות.",
      say="כותבים משמאל את וקטורי סִי כעמודות, ומימין את וקטורי בִּי כעמודות.",
      do=show("mx-s0", "mx-s0-col-0", "mx-s0-col-1", "lx-0")),
    P("מחסירים מהשורה השנייה שלוש פעמים את הראשונה.",
      do=hide("mx-s0", "mx-s0-col-0", "mx-s0-col-1") + show("mx-s1")),
    P("ומהראשונה מחסירים פעמיים את השנייה. משמאל נוצרה מטריצת היחידה.", do=hide("mx-s1") + show("mx-s2", "x-1")),
    P("ומה שמימין הוא מטריצת המעבר: עשר, מינוס עשר, מינוס ארבע, חמש.",
      do=show("mx-s2-col-2", "mx-s2-col-3", "lx-1", "x-2")),
    P("בדיקה של עמודה: עשר פעמים אחת, שלוש, פחות ארבע פעמים שתיים, שבע. יוצא שתיים, שתיים, הוקטור הראשון של $B$.",
      say="בדיקה של עמודה: עשר פעמים אחת, שלוש, פחות ארבע פעמים שתיים, שבע. יוצא שתיים, שתיים, הוקטור הראשון של בִּי.",
      do=show("lx-2")),
    P("והמלכודת: הכיוון. אם שמים את $B$ משמאל ואת $C$ מימין, מקבלים את המעבר ההפוך, מ-$C$ ל-$B$.",
      say="והמלכודת: הכיוון. אם שמים את בִּי משמאל ואת סִי מימין, מקבלים את המעבר ההפוך, מסִי לבִּי.",
      do=show("x-t")),
    P("ועוד מלכודת: לכתוב את וקטורי הבסיס כשורות. הם תמיד עמודות.", do=show("x-t2"), hold=0.5),
], stage=f'<div class="ps-col">{MX}{LX}</div>',
   panel=STEM
         + st.card("x-1", "plain", "משמאל: $I$")
         + st.card("x-2", "rule", "🔑 מימין: $[I]_C^B$")
         + st.card("x-t", "trap", "⚠️ $(C\\,|\\,B)$, לא $(B\\,|\\,C)$")
         + st.card("x-t2", "trap", "⚠️ וקטורי הבסיס כעמודות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הקואורדינטות הן מקדמי הצירוף, לפי סדר הבסיס.", do=show("r-1")),
    P("עמודה $j$ של מטריצת המעבר היא הוקטור ה-$j$ של $B$, בקואורדינטות לפי $C$.",
      say="עמודה גֵ'יי של מטריצת המעבר היא הוקטור הגֵ'יי של בִּי, בקואורדינטות לפי סִי.", do=show("r-2")),
    P("בפועל מדרגים את $C$ ליד $B$, עד שמשמאל יש יחידה.",
      say="בפועל מדרגים את סִי ליד בִּי, עד שמשמאל יש יחידה.", do=show("r-3")),
    P("ותמיד בודקים עמודה אחת. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{bd.lines("rc", ["(C\\,|\\,B)\\ \\to\\ (I\\,|\\,[I]_C^B)", "[v]_C=[I]_C^B\\,[v]_B"], size=46, gap=36, shown=True)}</div>',
   panel=st.card("r-1", "rule", "🔑 $[v]_B$ = מקדמי הצירוף")
         + st.card("r-2", "rule", "🔑 עמודה $j$: $\\ [b_j]_C$")
         + st.card("r-3", "plain", "מדרגים $(C\\,|\\,B)$")
         + st.card("r-4", "trap", "⚠️ בודקים עמודה אחת"))

VIDEO = Video("B08", "basis_dim", "קואורדינטות ומטריצת מעבר", [title, ex1, ex2, exam, recap], bank={"25A-A-Q5d": None})
