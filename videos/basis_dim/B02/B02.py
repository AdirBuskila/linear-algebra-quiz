# -*- coding: utf-8 -*-
"""B02 · פרישה ואי-תלות לינארית — video script (build: tools/video/vid.py B02).

Source: courses/basis_dim/C02.js (goal: is a vector in a span; is a set linearly independent).
Exam anchor: 22B-A-Q4d (is (5,-10,-5) in W1∩W2, W1 = column space of A, W2 = the plane x+2y-3z=0), an open part
(bank key None) no guided quiz uses. Solved as the plan says: span membership through an augmented system with the
columns of A, plus plugging into the plane. Its trap is the bank's pitfall: checking only W2.
The sibling parts 22B-A-Q4a/b/c are not solved (the video never finds a basis of W1 or of the intersection).
Avoided on purpose: every C02 quiz item ((5,3)=a(1,1)+b(1,-1), Sp{(1,0,1),(0,1,1)} with (2,3,5)..., the four
independence options, rank of (1 2 1;2 4 2;0 1 1), (1,2,3),(2,4,k), four vectors in R^3) and the lesson's
(1,0,1),(0,1,1),(1,1,2). Worked examples are new: (3,1,k) in Sp{(1,0,2),(0,1,1)} iff k=7 (3v1+v2), so (3,1,7) yes
and (3,1,5) no; {(1,1,0),(0,1,1),(1,2,1)} dependent (v3=v1+v2), rank 2.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_basis_dim as bd

k = sp.symbols("k")

# ---------------------------------------------------------------- example 1: (3,1,k) in Sp{(1,0,2),(0,1,1)}
v1, v2 = sp.Matrix([1, 0, 2]), sp.Matrix([0, 1, 1])
E1 = ps.Elim([[1, 0, 3], [0, 1, 1], [2, 1, k]], 2).add(2, -2, 0).add(2, -1, 1)
assert E1.M == sp.Matrix([[1, 0, 3], [0, 1, 1], [0, 0, k - 7]])
assert 3 * v1 + 1 * v2 == sp.Matrix([3, 1, 7])
for kv, ok in [(7, True), (5, False)]:
    A = v1.row_join(v2)
    sol = sp.linsolve((A, sp.Matrix([3, 1, kv])))
    assert (sol != sp.EmptySet) == ok

# ---------------------------------------------------------------- example 2: dependence
R = [[1, 1, 0], [0, 1, 1], [1, 2, 1]]
E2 = ps.Elim(R, 2).add(2, -1, 0).add(2, -1, 1)
assert E2.M == sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 0]])
assert sp.Matrix(R).rank() == 2 and bd.pivots(E2.M) == [(0, 0), (1, 1)]
assert sp.Matrix(R[0]) + sp.Matrix(R[1]) == sp.Matrix(R[2])

# ---------------------------------------------------------------- exam 22B-A-Q4d
Q = BANK["22B-A-Q4d"]
assert Q["contextId"] == "22B-A-c4" and Q.get("correctId") is None and "כן" in Q["solution"]
A = sp.Matrix([[1, 2, -4], [-2, 3, -13], [-1, -1, 1]])
w = sp.Matrix([5, -10, -5])
assert w[0] + 2 * w[1] - 3 * w[2] == 0 and (5, -20, 15) == (w[0], 2 * w[1], -3 * w[2])   # in W2
EX = ps.Elim(A.row_join(w).tolist(), 3).add(1, 2, 0).add(2, 1, 0).add(2, sp.Rational(-1, 7), 1)
assert EX.states[2][0] == sp.Matrix([[1, 2, -4, 5], [0, 7, -21, 0], [0, 1, -3, 0]])
assert EX.M == sp.Matrix([[1, 2, -4, 5], [0, 7, -21, 0], [0, 0, 0, 0]])
assert A.rank() == A.row_join(w).rank() == 2                       # consistent: w in Col A
assert A * sp.Matrix([5, 0, 0]) == w                               # gamma = 0 -> beta = 0, alpha = 5
# the trap: a vector of W2 that is NOT in W1
t = sp.Matrix([3, 0, 1])
assert t[0] + 2 * t[1] - 3 * t[2] == 0 and A.row_join(t).rank() == 3

# ---------------------------------------------------------------- stage pieces
M1 = ps.states("m1", E1, size=48, pivots_last=E1.pivots())
M2 = bd.plain_states("m2", E2, size=48, pivots_last=bd.pivots(E2.M))
MX = ps.states("mx", EX, size=42)
L1 = bd.lines("l1", ["(3,1,k)=c_1(1,0,2)+c_2(0,1,1)\\ ?"], size=38, shown=True)
L2 = bd.lines("l2", ["(1,1,0)+(0,1,1)=(1,2,1)"], size=40)
LX = bd.lines("lx", ["5+2\\cdot(-10)-3\\cdot(-5)=0", "(5,-10,-5)=5\\cdot(1,-2,-1)"], size=38)
ID = bd.lines("id", ["c_1v_1+c_2v_2+\\dots+c_kv_k", "\\mathrm{Sp}\\{v_1,\\dots,v_k\\}",
                     "c_1v_1+\\dots+c_kv_k=0\\ \\Rightarrow\\ c_1=\\dots=c_k=0"], size=44, gap=40)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>$W_1=\\{{A\\vec x\\}}$ (מרחב העמודות של $A$), '
        '$W_2=\\{x+2y-3z=0\\}$. האם $(5,-10,-5)\\in W_1\\cap W_2$ ?'
        '<div dir="ltr" style="text-align:center;margin-top:6px">$A=\\begin{pmatrix}1&2&-4\\\\-2&3&-13\\\\-1&-1&1\\end{pmatrix}$</div></div>')

title = Scene("title", "", [
    P("בסרטון הזה נלמד שני כלים: פרישה, ואי-תלות לינארית."),
    P("נבדוק אם וקטור נמצא בפרישה של קבוצה, ונבדוק אם קבוצה בלתי תלויה. שתי הבדיקות בדירוג."),
    P("ובסוף נשתמש בזה בשאלה ממבחן על חיתוך של שני תתי-מרחבים.", hold=0.4),
], stage='<div class="kicker">B02 · תת-מרחבים, בסיס ומימד</div><h1>פרישה ואי-תלות לינארית</h1>'
         '<p>לבדוק אם וקטור נמצא בפרישה של קבוצה, ואם קבוצת וקטורים בלתי תלויה.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("צירוף לינארי הוא סכום של וקטורים, כשכל אחד מוכפל במספר.", do=show("id-0")),
    P("הפרישה של קבוצה היא אוסף כל הצירופים האלה. והיא תמיד תת-מרחב.", do=show("id-1", "i-1")),
    P("וקבוצה בלתי תלויה, אם הצירוף היחיד שנותן אפס הוא זה שכל המקדמים בו אפס.", do=show("id-2", "i-2")),
    P("אחרת היא תלויה: אחד הוקטורים הוא צירוף של האחרים, כלומר מיותר.", do=show("i-3")),
    P("שתי השאלות הופכות למערכת משוואות, ומערכת פותרים בדירוג.", do=show("i-4"), hold=0.4),
], stage=f'<div class="ps-col">{ID}</div>',
   panel=st.card("i-1", "plain", "פרישה = כל הצירופים הלינאריים")
         + st.card("i-2", "plain", "בלתי תלויה: רק הצירוף הטריוויאלי נותן $0$")
         + st.card("i-3", "plain", "תלויה: אחד הוקטורים צירוף של האחרים")
         + st.card("i-4", "rule", "🔑 שתי הבדיקות: מערכת משוואות ודירוג"))

ex1 = Scene("ex1", "שייכות לפרישה", [
    P("האם הוקטור $(3,1,k)$ נמצא בפרישה של שני הוקטורים האלה? נמצא את כל ה-$k$ שעבורם כן.",
      say="האם הוקטור שלוש, אחת, קֵיי נמצא בפרישה של שני הוקטורים האלה? נמצא את כל הקֵיי שעבורם כן."),
    P("מחפשים מקדמים $c_1$ ו-$c_2$. כל רכיב נותן משוואה, אז יש כאן שלוש משוואות בשני נעלמים.",
      say="מחפשים מקדמים סִי אחת וסִי שתיים. כל רכיב נותן משוואה, אז יש כאן שלוש משוואות בשני נעלמים."),
    P("שימו לב: הוקטורים הפורשים נכנסים כ**עמודות**, והוקטור הנבדק מימין לקו.",
      do=show("m1-s0", "m1-s0-col-0", "m1-s0-col-1", "a-1")),
    P("מאפסים את השתיים בשורה השלישית: מחסירים ממנה פעמיים את הראשונה.",
      do=hide("m1-s0", "m1-s0-col-0", "m1-s0-col-1") + show("m1-s1")),
    P("ואת האחת שנשארה: מחסירים את השורה השנייה.", do=hide("m1-s1") + show("m1-s2")),
    P("השורה האחרונה אומרת: אפס שווה $k$ פחות שבע.", say="השורה האחרונה אומרת: אפס שווה קֵיי פחות שבע.",
      do=show("m1-s2-c-2-2")),
    P("אם $k=7$ המערכת פתירה, והוקטור בפרישה: שלוש פעמים הראשון ועוד השני.",
      say="אם קֵיי שווה שבע המערכת פתירה, והוקטור בפרישה: שלוש פעמים הראשון ועוד השני.", do=show("a-2")),
    P("ואם $k=5$, מתקבל אפס שווה מינוס שתיים. סתירה, והוקטור שלוש, אחת, חמש איננו בפרישה.",
      say="ואם קֵיי שווה חמש, מתקבל אפס שווה מינוס שתיים. סתירה, והוקטור שלוש, אחת, חמש, איננו בפרישה.",
      do=show("a-3", "a-4"), hold=0.4),
], stage=f'<div class="ps-col">{L1}{M1}</div>',
   panel=st.card("a-1", "rule", "🔑 הפורשים כעמודות, הנבדק מימין לקו")
         + st.card("a-2", "plain", "$k=7$: $\\ (3,1,7)=3v_1+v_2$ ✓")
         + st.card("a-3", "plain", "$k=5$: $\\ 0=-2$, סתירה ✗")
         + st.card("a-4", "rule", "🔑 בפרישה ⇔ המערכת פתירה"))

ex2 = Scene("ex2", "תלות לינארית", [
    P("עכשיו שלושה וקטורים, ושואלים אם הם בלתי תלויים.", do=show("m2-s0")),
    P("לבדיקת תלות כותבים את הוקטורים כשורות, ומדרגים. כל שורה היא וקטור.", do=show("b-1")),
    P("מחסירים את השורה הראשונה מהשלישית.", do=hide("m2-s0") + show("m2-s1")),
    P("ועכשיו השורה השלישית שווה לשנייה. מחסירים, ומקבלים שורת אפסים.", do=hide("m2-s1") + show("m2-s2")),
    P("נשארו שתי שורות שאינן אפס, כלומר הדרגה היא שתיים. ושלושה וקטורים בדרגה שתיים הם תלויים.",
      do=show("m2-s2-pv-0-0", "m2-s2-pv-1-1", "b-2")),
    P("ובאמת, הוקטור השלישי הוא סכום שני הראשונים.", do=show("l2-0", "b-3")),
    P("ולמה אי אפשר לראות את זה בעין? כי אף וקטור כאן אינו כפולה של וקטור אחר. בשלושה ומעלה, מדרגים.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="ps-col">{M2}{L2}</div>',
   panel=st.card("b-1", "rule", "🔑 לתלות: הוקטורים כשורות")
         + st.card("b-2", "plain", "דרגה $2<3$: תלויים")
         + st.card("b-3", "plain", "$v_3=v_1+v_2$")
         + st.card("b-t", "trap", "⚠️ אין כפולות, ובכל זאת תלויים"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $W_1$ הוא מרחב העמודות של המטריצה $A$, ו-$W_2$ הוא מישור. האם הוקטור הזה נמצא בחיתוך שלהם?",
      say="שאלה ממבחן: דַאבְּלְיוּ אחת הוא מרחב העמודות של המטריצה אֵיי, ודַאבְּלְיוּ שתיים הוא מישור. "
          "האם הוקטור הזה נמצא בחיתוך שלהם?"),
    P("וקטור בחיתוך חייב להיות בשני המרחבים. אז יש שתי בדיקות.", hold=0.2),
    P("הבדיקה הקלה: מציבים במשוואת המישור. חמש, פחות עשרים, ועוד חמש עשרה: אפס. הוקטור ב-$W_2$.",
      say="הבדיקה הקלה: מציבים במשוואת המישור. חמש, פחות עשרים, ועוד חמש עשרה: אפס. הוקטור בדַאבְּלְיוּ שתיים.",
      do=show("lx-0", "x-1")),
    P("והמלכודת: לעצור כאן. יש וקטורים במישור שאינם בחיתוך, למשל שלוש, אפס, אחת.", do=show("x-t")),
    P("הבדיקה השנייה: מרחב העמודות הוא הפרישה של העמודות. אז שואלים אם המערכת הזו פתירה.",
      do=show("mx-s0", "mx-s0-col-3")),
    P("מוסיפים לשורה השנייה פעמיים את הראשונה, ולשלישית את הראשונה.", do=hide("mx-s0", "mx-s0-col-3") + show("mx-s2")),
    P("השורה השלישית היא שביעית מהשנייה. מחסירים, ומתקבלת שורת אפסים שלמה, גם מימין לקו.",
      do=hide("mx-s2") + show("mx-s3", "mx-s3-row-2")),
    P("אין סתירה, אז המערכת פתירה, והוקטור במרחב העמודות.", do=hide("mx-s3-row-2") + show("x-2")),
    P("ואפשר גם לראות מקדם מפורש: הוקטור הוא פשוט חמש פעמים העמודה הראשונה.", do=show("lx-1")),
    P("שני התנאים מתקיימים, ולכן התשובה: כן, הוקטור שייך לחיתוך.", do=show("x-3"), hold=0.5),
], stage=f'<div class="ps-col">{MX}{LX}</div>',
   panel=STEM
         + st.card("x-1", "plain", "✓ במישור $W_2$")
         + st.card("x-t", "trap", "⚠️ בדיקה של $W_2$ בלבד לא מספיקה")
         + st.card("x-2", "plain", "✓ המערכת פתירה: ב-$W_1$")
         + st.card("x-3", "rule", "🔑 כן, שייך ל-$W_1\\cap W_2$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: וקטור בפרישה בדיוק כשהמערכת עם הפורשים כעמודות פתירה.", do=show("r-1")),
    P("קבוצה בלתי תלויה בדיוק כשהדרגה שווה למספר הוקטורים.", do=show("r-2")),
    P("שורת סתירה פירושה לא בפרישה. שורת אפסים בבדיקת תלות פירושה תלות.", do=show("r-3")),
    P("ובחיתוך בודקים את שני המרחבים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{ps.aug("rc", E1.M.subs(k, 5), 2, size=48)}</div>',
   panel=st.card("r-1", "rule", "🔑 בפרישה ⇔ המערכת פתירה")
         + st.card("r-2", "rule", "🔑 בלתי תלויה ⇔ דרגה = מספר הוקטורים")
         + st.card("r-3", "plain", "סתירה: לא בפרישה. אפסים: תלות")
         + st.card("r-4", "trap", "⚠️ בחיתוך: שתי בדיקות"))

VIDEO = Video("B02", "basis_dim", "פרישה ואי-תלות לינארית", [title, idea, ex1, ex2, exam, recap],
              bank={"22B-A-Q4d": None})
