# -*- coding: utf-8 -*-
"""B05 · בסיס מקבוצה פורשת — video script (build: tools/video/vid.py B05).

Source: courses/basis_dim/C05.js (goal: basis and dimension from a spanning set, row method and column method).
Exam anchor: 20A-A-Q2c (basis and dimension of the column space of A = (1 0 1 1; 1 1 2 0; 0 1 1 -1)), an open part
(bank key None) no guided quiz uses. Trap (bank pitfall): taking the columns of the echelon form; (1,0,0) is not
even in Col A.
Avoided on purpose: every C05 quiz item (rank of 1..9, the four R^4 vectors, the echelon rows (1,2,0),(0,1,3),
the column matrix (1 2 0 1;2 4 1 0;1 2 1 -1), the find-the-bug span of (1,2,1),(2,5,3),(3,7,4)) and the lesson's
(1,1,0,2),(2,1,1,3),(3,2,1,5). Worked examples are new: rows (1,1,2),(2,3,5),(1,2,3) -> basis (1,1,2),(0,1,1), dim 2
((2,3,5) = (1,1,2)+(1,2,3)); columns of (1 2 1 3; 1 2 0 1; 2 4 1 4): pivots in columns 1 and 3 -> (1,1,2),(1,0,1)
from the ORIGINAL matrix.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_basis_dim as bd

# ---------------------------------------------------------------- row method
R = [[1, 1, 2], [2, 3, 5], [1, 2, 3]]
E1 = ps.Elim(R, 2).add(1, -2, 0).add(2, -1, 0).add(2, -1, 1)
assert E1.M == sp.Matrix([[1, 1, 2], [0, 1, 1], [0, 0, 0]])
assert bd.pivots(E1.M) == [(0, 0), (1, 1)] and sp.Matrix(R).rank() == 2
assert sp.Matrix(R[0]) + sp.Matrix(R[2]) == sp.Matrix(R[1])
# the new rows span the same space
assert sp.Matrix(R).row_join(sp.zeros(3, 0)).rank() == sp.Matrix(R + [[1, 1, 2], [0, 1, 1]]).rank() == 2

# ---------------------------------------------------------------- column method
A2 = sp.Matrix([[1, 2, 1, 3], [1, 2, 0, 1], [2, 4, 1, 4]])
E2 = ps.Elim(A2.tolist(), 3).add(1, -1, 0).add(2, -2, 0).add(2, -1, 1)
assert E2.M == sp.Matrix([[1, 2, 1, 3], [0, 0, -1, -2], [0, 0, 0, 0]])
assert bd.pivots(E2.M) == [(0, 0), (1, 2)] and A2.rank() == 2
c = [A2[:, j] for j in range(4)]
assert c[1] == 2 * c[0] and c[3] == c[0] + 2 * c[2]                     # the non-pivot columns depend on c1, c3
assert c[0].row_join(c[2]).rank() == 2

# ---------------------------------------------------------------- exam 20A-A-Q2c
Q = BANK["20A-A-Q2c"]
assert Q["contextId"] == "20A-A-c2" and Q.get("correctId") is None
A = sp.Matrix([[1, 0, 1, 1], [1, 1, 2, 0], [0, 1, 1, -1]])
EX = ps.Elim(A.tolist(), 3).add(1, -1, 0).add(2, -1, 1)
assert EX.M == sp.Matrix([[1, 0, 1, 1], [0, 1, 1, -1], [0, 0, 0, 0]])
assert bd.pivots(EX.M) == [(0, 0), (1, 1)] and A.rank() == 2
a = [A[:, j] for j in range(4)]
assert a[2] == a[0] + a[1] and a[3] == a[0] - a[1]
e1 = sp.Matrix([1, 0, 0])
assert a[0].row_join(a[1]).row_join(e1).rank() == 3                    # (1,0,0) is NOT in Col A: the trap
assert "\\dim\\mathrm{Col}A=2" in Q["solution"].replace(" ", "")

# ---------------------------------------------------------------- stage pieces
M1 = bd.plain_states("m1", E1, size=48, pivots_last=bd.pivots(E1.M))
M2 = bd.plain_states("m2", E2, size=42, pivots_last=bd.pivots(E2.M))
M2O = bd.plain("m2o", A2, hidden=True, size=42)
MX = bd.plain_states("mx", EX, size=44, pivots_last=bd.pivots(EX.M))
MXO = bd.plain("mxo", A, hidden=True, size=44)
L1 = bd.lines("l1", ["(2,3,5)=(1,1,2)+(1,2,3)"], size=40)
ID = bd.lines("id", ["W=\\mathrm{Sp}\\{v_1,\\dots,v_k\\}", "\\dim W=\\mathrm{rank}"], size=50, gap=40)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        '<div dir="ltr" style="text-align:center;margin:6px 0">$A=\\begin{pmatrix}1&0&1&1\\\\1&1&2&0\\\\0&1&1&-1\\end{pmatrix}$</div>'
        'מצאו בסיס של מרחב העמודות של $A$ ואת מימדו.</div>')

title = Scene("title", "", [
    P("בסרטון הזה נוציא בסיס מתוך קבוצה פורשת, שאולי יש בה וקטורים מיותרים."),
    P("נלמד שתי שיטות: שיטת השורות, ושיטת העמודות. ונראה מתי כל אחת נותנת מה."),
    P("ובסוף נמצא בסיס למרחב העמודות של מטריצה ממבחן.", hold=0.4),
], stage='<div class="kicker">B05 · תת-מרחבים, בסיס ומימד</div><h1>בסיס מקבוצה פורשת</h1>'
         '<p>להוציא בסיס ומימד מקבוצה פורשת בדירוג, בשיטת השורות ובשיטת העמודות.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("נתונה פרישה של כמה וקטורים. הם פורשים, אבל אולי תלויים, ואז הם לא בסיס.", do=show("id-0")),
    P("בשתי השיטות מדרגים מטריצה, והמימד הוא הדרגה: מספר האיברים המובילים.", do=show("id-1", "i-1")),
    P("ההבדל: בשיטת השורות הוקטורים הם שורות, והבסיס הוא השורות המדורגות.", do=show("i-2")),
    P("בשיטת העמודות הוקטורים הם עמודות, והבסיס הוא חלק מהוקטורים **המקוריים**.", do=show("i-3"), hold=0.4),
], stage=f'<div class="ps-col">{ID}</div>',
   panel=st.card("i-1", "rule", "🔑 מימד = דרגה")
         + st.card("i-2", "plain", "שורות: השורות שאינן אפס אחרי הדירוג")
         + st.card("i-3", "plain", "עמודות: העמודות המקוריות במקומות המובילים"))

ex1 = Scene("ex1", "שיטת השורות", [
    P("שלושה וקטורים ב-$\\mathbb{R}^3$. כותבים אותם כשורות.", say="שלושה וקטורים באָר שלוש. כותבים אותם כשורות.",
      do=show("m1-s0")),
    P("מהשורה השנייה מחסירים פעמיים את הראשונה.", do=hide("m1-s0") + show("m1-s1")),
    P("ומהשלישית מחסירים את הראשונה.", do=hide("m1-s1") + show("m1-s2")),
    P("עכשיו השלישית שווה לשנייה. מחסירים, ונשארת שורת אפסים.", do=hide("m1-s2") + show("m1-s3")),
    P("שתי שורות שאינן אפס: הן הבסיס, והמימד שתיים.", do=show("m1-s3-pv-0-0", "m1-s3-pv-1-1", "a-1")),
    P("למה מותר לקחת שורות חדשות? כי פעולות שורה לא משנות את הפרישה של השורות.", do=show("a-2")),
    P("השורה אפס, אחת, אחת אינה אחד הוקטורים המקוריים, אבל היא באותה פרישה. זה בסדר.", hold=0.2),
    P("ובדיעבד רואים את התלות: הוקטור השני הוא סכום הראשון והשלישי.", do=show("l1-0"), hold=0.4),
], stage=f'<div class="ps-col">{M1}{L1}</div>',
   panel=st.card("a-1", "rule", "🔑 בסיס: $(1,1,2),\\ (0,1,1)$, מימד $2$")
         + st.card("a-2", "plain", "פעולות שורה שומרות על פרישת השורות"))

ex2 = Scene("ex2", "שיטת העמודות", [
    P("עכשיו ארבעה וקטורים, כתובים כעמודות של מטריצה. רוצים בסיס מתוכם.", do=show("m2-s0")),
    P("מדרגים: מהשנייה מחסירים את הראשונה, ומהשלישית פעמיים את הראשונה.",
      do=hide("m2-s0") + show("m2-s2")),
    P("ומהשלישית מחסירים את השנייה.", do=hide("m2-s2") + show("m2-s3")),
    P("האיברים המובילים נמצאים בעמודה הראשונה ובעמודה השלישית.",
      do=show("m2-s3-pv-0-0", "m2-s3-pv-1-2", "b-1")),
    P("ועכשיו הצעד החשוב: חוזרים למטריצה **המקורית**, ולוקחים ממנה את העמודה הראשונה והשלישית.",
      do=show("m2o", "m2o-col-0", "m2o-col-2", "b-2")),
    P("הבסיס הוא אחת, אחת, שתיים, ואחת, אפס, אחת. והמימד שתיים.", do=show("b-3")),
    P("למה המקורית? כי פעולות שורה משנות את העמודות. עמודה מדורגת היא בכלל לא אחד הוקטורים שלנו.",
      do=show("b-t")),
    P("אבל הן שומרות על התלויות בין העמודות. לכן המקומות המובילים אומרים בדיוק אילו עמודות מקוריות לקחת.",
      hold=0.4),
], stage=f'<div class="ps-col">{M2}{M2O}</div>',
   panel=st.card("b-1", "plain", "מובילים: עמודות $1,\\ 3$")
         + st.card("b-2", "rule", "🔑 לוקחים מהמטריצה המקורית")
         + st.card("b-3", "plain", "בסיס: $(1,1,2),\\ (1,0,1)$")
         + st.card("b-t", "trap", "⚠️ עמודות מדורגות אינן הוקטורים המקוריים"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מצאו בסיס של מרחב העמודות של $A$, ואת המימד שלו.",
      say="שאלה ממבחן: מצאו בסיס של מרחב העמודות של אֵיי, ואת המימד שלו."),
    P("מרחב העמודות הוא הפרישה של ארבע העמודות. אז שיטת העמודות: מדרגים את $A$ כמו שהיא.",
      say="מרחב העמודות הוא הפרישה של ארבע העמודות. אז שיטת העמודות: מדרגים את אֵיי כמו שהיא.", do=show("mx-s0")),
    P("מהשורה השנייה מחסירים את הראשונה.", do=hide("mx-s0") + show("mx-s1")),
    P("ומהשלישית מחסירים את השנייה. מתקבלת שורת אפסים.", do=hide("mx-s1") + show("mx-s2")),
    P("איברים מובילים בעמודה הראשונה ובשנייה. לכן הדרגה שתיים, והמימד שתיים.",
      do=show("mx-s2-pv-0-0", "mx-s2-pv-1-1", "x-1")),
    P("הבסיס: העמודות הראשונה והשנייה של $A$ המקורית. אחת, אחת, אפס, ואפס, אחת, אחת.",
      say="הבסיס: העמודות הראשונה והשנייה של אֵיי המקורית. אחת, אחת, אפס, ואפס, אחת, אחת.",
      do=show("mxo", "mxo-col-0", "mxo-col-1", "x-2")),
    P("והמלכודת: לקחת את העמודות המדורגות. העמודה אחת, אפס, אפס בכלל לא נמצאת במרחב העמודות של $A$.",
      say="והמלכודת: לקחת את העמודות המדורגות. העמודה אחת, אפס, אפס, בכלל לא נמצאת במרחב העמודות של אֵיי.",
      do=show("x-t")),
    P("ובדיקה: העמודה השלישית היא סכום שתי הראשונות, והרביעית היא ההפרש שלהן. אז הן באמת מיותרות.",
      do=show("x-3"), hold=0.5),
], stage=f'<div class="ps-col">{MX}{MXO}</div>',
   panel=STEM
         + st.card("x-1", "plain", "דרגה $2$: $\\ \\dim=2$")
         + st.card("x-2", "rule", "🔑 בסיס: $(1,1,0),\\ (0,1,1)$")
         + st.card("x-t", "trap", "⚠️ $(1,0,0)$ אינו ב-$\\mathrm{Col}A$")
         + st.card("x-3", "plain", "$c_3=c_1+c_2,\\ \\ c_4=c_1-c_2$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מקבוצה פורשת מוציאים בסיס בדירוג, והמימד הוא הדרגה.", do=show("r-1")),
    P("בשיטת השורות: השורות שאינן אפס אחרי הדירוג.", do=show("r-2")),
    P("בשיטת העמודות: העמודות המקוריות, במקומות של האיברים המובילים.", do=show("r-3")),
    P("ואף פעם לא עמודות מדורגות. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{bd.plain("rc", EX.M, size=48, pivots=bd.pivots(EX.M))}</div>',
   panel=st.card("r-1", "rule", "🔑 מימד = דרגה")
         + st.card("r-2", "plain", "שורות: השורות המדורגות שאינן אפס")
         + st.card("r-3", "plain", "עמודות: המקוריות במקומות המובילים")
         + st.card("r-4", "trap", "⚠️ לא עמודות מדורגות"))

VIDEO = Video("B05", "basis_dim", "בסיס מקבוצה פורשת", [title, idea, ex1, ex2, exam, recap], bank={"20A-A-Q2c": None})
