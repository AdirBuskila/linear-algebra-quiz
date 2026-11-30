# -*- coding: utf-8 -*-
"""B06 · סכום תתי-מרחבים — video script (build: tools/video/vid.py B06).

Source: courses/basis_dim/C06.js (goal: basis and dimension of W1+W2 from the union of the bases).
Exam anchor: 21B-B-Q4b (W1 = Sp{(1 1;0 0),(0 0;2 3),(5 5;6 9)}, W2 = {a+b=c+d} in M2x2: basis and dim of W1+W2, and
is it all of M2x2), an open part (bank key None) no guided quiz uses. Trap (bank pitfall): adding the dimensions /
listing all five matrices; the sum lives in M2x2, so its dimension is at most 4.
The video finds dim W1 = 2 and dim W2 = 3 on the way (21B-B-Q4a, not a quiz item) and does not compute W1∩W2 (Q4c).
Avoided on purpose: every C06 quiz item (Sp{(1,2,3)}+Sp{(2,4,6)}, Sp{(1,1,0),(0,1,1)}+Sp{(1,0,-1)}, two planes in
R^3, symmetric + Sp{(0 1;-1 0)}, the R^4 pair with (0,1,0,0) twice) and the lesson's coordinate planes.
Worked examples are new: W1=Sp{(1,0,1),(0,1,0)}, W2=Sp{(1,1,1),(0,0,1)}: union rank 3, W1+W2=R^3;
in R^4 W1=Sp{(1,1,0,0),(0,1,1,0)}, W2=Sp{(1,2,1,0),(0,0,0,1)}: dim 3 (not 4), since (1,2,1,0) is in W1.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_basis_dim as bd

# ---------------------------------------------------------------- example 1 (R^3)
U = [[1, 0, 1], [0, 1, 0], [1, 1, 1], [0, 0, 1]]
E1 = ps.Elim(U, 2).add(2, -1, 0).add(2, -1, 1).swap(2, 3)
assert E1.M == sp.Matrix([[1, 0, 1], [0, 1, 0], [0, 0, 1], [0, 0, 0]])
assert bd.pivots(E1.M) == [(0, 0), (1, 1), (2, 2)] and sp.Matrix(U).rank() == 3

# ---------------------------------------------------------------- example 2 (R^4)
w1, w2, w3, w4 = map(sp.Matrix, ([1, 1, 0, 0], [0, 1, 1, 0], [1, 2, 1, 0], [0, 0, 0, 1]))
assert w3 == w1 + w2
assert sp.Matrix.hstack(w1, w2, w3, w4).rank() == 3 and sp.Matrix.hstack(w1, w2, w4).rank() == 3
assert 2 + 2 - 1 == 3

# ---------------------------------------------------------------- exam 21B-B-Q4b
Q = BANK["21B-B-Q4b"]
assert Q["contextId"] == "21B-B-c4" and Q.get("correctId") is None
vec = lambda M: sp.Matrix([M[0, 0], M[0, 1], M[1, 0], M[1, 1]])
A1, A2, A3 = sp.Matrix([[1, 1], [0, 0]]), sp.Matrix([[0, 0], [2, 3]]), sp.Matrix([[5, 5], [6, 9]])
assert A3 == 5 * A1 + 3 * A2 and sp.Matrix.hstack(vec(A1), vec(A2), vec(A3)).rank() == 2       # dim W1 = 2
a, b, c, d = sp.symbols("a b c d")
G = sp.Matrix([[c + d - b, b], [c, d]])
B1, B2, B3 = sp.Matrix([[-1, 1], [0, 0]]), sp.Matrix([[1, 0], [1, 0]]), sp.Matrix([[1, 0], [0, 1]])
assert G == b * B1 + c * B2 + d * B3
inW2 = lambda M: M[0, 0] + M[0, 1] == M[1, 0] + M[1, 1]
assert all(inW2(M) for M in (B1, B2, B3)) and sp.Matrix.hstack(vec(B1), vec(B2), vec(B3)).rank() == 3
assert not inW2(A1) and (1 + 1, 0 + 0) == (2, 0)
assert inW2(A2) is False and (0 + 0, 2 + 3) == (0, 5)
allv = sp.Matrix.hstack(*[vec(M) for M in (A1, A2, B1, B2, B3)])
assert allv.rank() == 4 and sp.Matrix.hstack(vec(B1), vec(B2), vec(B3), vec(A1)).rank() == 4
assert "M_{2\\times2}" in Q["solution"] and "=4" in Q["solution"]

# ---------------------------------------------------------------- stage pieces
M1 = bd.plain_states("m1", E1, size=44, pivots_last=bd.pivots(E1.M))
L1 = bd.lines("l1", ["W_1=\\mathrm{Sp}\\{(1,0,1),(0,1,0)\\}", "W_2=\\mathrm{Sp}\\{(1,1,1),(0,0,1)\\}"], size=36, shown=True)
EX2 = bd.lines("e2", ["W_1=\\mathrm{Sp}\\{(1,1,0,0),\\ (0,1,1,0)\\}", "W_2=\\mathrm{Sp}\\{(1,2,1,0),\\ (0,0,0,1)\\}",
                      "(1,2,1,0)=(1,1,0,0)+(0,1,1,0)", "\\{(1,1,0,0),\\ (0,1,1,0),\\ (0,0,0,1)\\}",
                      "\\dim(W_1+W_2)=3\\neq2+2"], size=38, gap=26)
ID = bd.lines("id", ["W_1+W_2=\\{w_1+w_2\\}", "W_1+W_2=\\mathrm{Sp}(B_1\\cup B_2)",
                     "\\dim(W_1+W_2)\\le\\dim W_1+\\dim W_2"], size=44, gap=40)
mt = lambda M: bd.pmat(M)
EXM = bd.lines("x", [mt(A3) + "=5" + mt(A1) + "+3" + mt(A2) + "\\ \\Rightarrow\\ \\dim W_1=2",
                     "\\begin{array}{l}a=c+d-b:\\\\ " + mt(G) + "=b" + mt(B1) + "\\\\ \\qquad+c" + mt(B2)
                     + "\\\\ \\qquad+d" + mt(B3) + "\\end{array}",
                     "\\dim W_2=3", mt(A1) + ":\\ \\ 1+1=2\\neq0+0", "\\dim(W_1+W_2)=4=\\dim M_{2\\times2}"],
               size=32, gap=22)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>ב-$M_{{2\\times2}}$: '
        f'$W_1=\\mathrm{{Sp}}\\left\\{{{mt(A1)},{mt(A2)},{mt(A3)}\\right\\}}$, $\\ W_2=\\{{a+b=c+d\\}}$. '
        'מצאו בסיס ומימד של $W_1+W_2$. האם $W_1+W_2=M_{2\\times2}$ ?</div>')

title = Scene("title", "", [
    P("בסרטון הזה נחבר שני תתי-מרחבים, ונמצא בסיס ומימד לסכום שלהם."),
    P("נראה שהסכום נפרש על ידי איחוד הבסיסים, ושהמימד שלו הוא לא תמיד סכום המימדים."),
    P("ובסוף נשאל, בשאלה ממבחן, אם סכום של שני מרחבי מטריצות ממלא את כל המרחב.", hold=0.4),
], stage='<div class="kicker">B06 · תת-מרחבים, בסיס ומימד</div><h1>סכום תתי-מרחבים</h1>'
         '<p>לחשב בסיס ומימד של סכום שני תתי-מרחבים מאיחוד הבסיסים ודירוג.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("הסכום של שני תתי-מרחבים הוא אוסף כל הסכומים: וקטור מהראשון ועוד וקטור מהשני.", do=show("id-0")),
    P("והוא שווה לפרישה של איחוד הבסיסים. כי כל סכום כזה הוא צירוף של שני הבסיסים יחד.", do=show("id-1", "i-1")),
    P("אבל האיחוד הוא רק קבוצה פורשת. אם יש בו תלות, הוא לא בסיס.", do=show("i-2")),
    P("לכן המתכון: מאחדים, כותבים כשורות, ומדרגים. השורות שאינן אפס הן הבסיס.", do=show("i-3")),
    P("והמימד של הסכום קטן או שווה לסכום המימדים. שוויון רק כשאין שום חפיפה.", do=show("id-2"), hold=0.4),
], stage=f'<div class="ps-col">{ID}</div>',
   panel=st.card("i-1", "plain", "הסכום = פרישת איחוד הבסיסים")
         + st.card("i-2", "trap", "⚠️ האיחוד פורש, אבל אולי תלוי")
         + st.card("i-3", "rule", "🔑 מאחדים, מדרגים, קוראים בסיס"))

ex1 = Scene("ex1", "דוגמה ב-R3", [
    P("שני מישורים ב-$\\mathbb{R}^3$, כל אחד נפרש על ידי שני וקטורים.",
      say="שני מישורים באָר שלוש, כל אחד נפרש על ידי שני וקטורים."),
    P("מאחדים את ארבעת הוקטורים, וכותבים אותם כשורות.", do=show("m1-s0")),
    P("מהשורה השלישית מחסירים את הראשונה, ואחר כך את השנייה. היא מתאפסת.",
      do=hide("m1-s0") + show("m1-s2")),
    P("מעבירים את שורת האפסים למטה.", do=hide("m1-s2") + show("m1-s3")),
    P("שלושה איברים מובילים: הדרגה שלוש. כלומר הסכום ממימד שלוש.",
      do=show("m1-s3-pv-0-0", "m1-s3-pv-1-1", "m1-s3-pv-2-2", "a-1")),
    P("ותת-מרחב ממימד שלוש בתוך $\\mathbb{R}^3$ הוא כל $\\mathbb{R}^3$.",
      say="ותת-מרחב ממימד שלוש בתוך אָר שלוש הוא כל אָר שלוש.", do=show("a-2")),
    P("ארבעה וקטורים, אבל רק שלושה בבסיס. אחד היה מיותר.", hold=0.4),
], stage=f'<div class="ps-col">{L1}{M1}</div>',
   panel=st.card("a-1", "plain", "דרגה $3$")
         + st.card("a-2", "rule", "🔑 $W_1+W_2=\\mathbb{R}^3$"))

ex2 = Scene("ex2", "המימדים לא מתחברים", [
    P("עכשיו ב-$\\mathbb{R}^4$: שני תתי-מרחבים, כל אחד ממימד שתיים.",
      say="עכשיו באָר ארבע: שני תתי-מרחבים, כל אחד ממימד שתיים.", do=show("e2-0", "e2-1")),
    P("מתפתה לומר: שתיים ועוד שתיים, ארבע. אבל קודם בודקים תלות.", do=show("b-t")),
    P("והנה: הוקטור הראשון של $W_2$ הוא סכום שני הוקטורים של $W_1$. הוא כבר בפנים.",
      say="והנה: הוקטור הראשון של דַאבְּלְיוּ שתיים הוא סכום שני הוקטורים של דַאבְּלְיוּ אחת. הוא כבר בפנים.",
      do=show("e2-2")),
    P("מוחקים אותו, ונשארים שלושה וקטורים בלתי תלויים: רק לאחרון יש רכיב רביעי.", do=show("e2-3")),
    P("לכן המימד של הסכום הוא שלוש, לא ארבע. והסכום איננו כל $\\mathbb{R}^4$.",
      say="לכן המימד של הסכום הוא שלוש, לא ארבע. והסכום איננו כל אָר ארבע.", do=show("e2-4", "b-1"), hold=0.4),
], stage=f'<div class="ps-col">{EX2}</div>',
   panel=st.card("b-t", "trap", "⚠️ לא מחברים מימדים בלי לבדוק תלות")
         + st.card("b-1", "rule", "🔑 $\\dim(W_1+W_2)=3$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן, במטריצות שתיים על שתיים. $W_1$ נפרש על ידי שלוש מטריצות, ו-$W_2$ נתון בתנאי.",
      say="שאלה ממבחן, במטריצות שתיים על שתיים. דַאבְּלְיוּ אחת נפרש על ידי שלוש מטריצות, ודַאבְּלְיוּ שתיים נתון בתנאי."),
    P("קודם בסיס לכל אחד. ב-$W_1$, המטריצה השלישית היא חמש פעמים הראשונה ועוד שלוש פעמים השנייה. אז המימד שתיים.",
      say="קודם בסיס לכל אחד. בדַאבְּלְיוּ אחת, המטריצה השלישית היא חמש פעמים הראשונה ועוד שלוש פעמים השנייה. אז המימד שתיים.",
      do=show("x-0", "q-1")),
    P("ב-$W_2$ מבטאים את $a$, ומפרקים לפי שלושת המשתנים החופשיים. המימד שלוש.",
      say="בדַאבְּלְיוּ שתיים מבטאים את אֵיי, ומפרקים לפי שלושת המשתנים החופשיים. המימד שלוש.",
      do=show("x-1", "x-2")),
    P("והמלכודת: שתיים ועוד שלוש זה חמש. אבל כל המרחב הוא רק ממימד ארבע, אז האיחוד בטוח תלוי.",
      do=show("q-t")),
    P("מתחילים מהבסיס של $W_2$, שלוש מטריצות. ושואלים אם מטריצה מ-$W_1$ מוסיפה משהו.",
      say="מתחילים מהבסיס של דַאבְּלְיוּ שתיים, שלוש מטריצות. ושואלים אם מטריצה מדַאבְּלְיוּ אחת מוסיפה משהו."),
    P("במטריצה הראשונה של $W_1$, הסכום למעלה שתיים והסכום למטה אפס. היא לא ב-$W_2$.",
      say="במטריצה הראשונה של דַאבְּלְיוּ אחת, הסכום למעלה שתיים והסכום למטה אפס. היא לא בדַאבְּלְיוּ שתיים.",
      do=show("x-3")),
    P("וקטור מחוץ לפרישה של קבוצה בלתי תלויה מוסיף לה מימד. אז יש ארבע מטריצות בלתי תלויות.",
      do=show("q-3")),
    P("בסיס הסכום: שלוש המטריצות של $W_2$, ועוד אחת, אחת, אפס, אפס. המימד ארבע.",
      say="בסיס הסכום: שלוש המטריצות של דַאבְּלְיוּ שתיים, ועוד אחת, אחת, אפס, אפס. המימד ארבע.", do=show("x-4")),
    P("וארבע זה בדיוק המימד של כל המטריצות שתיים על שתיים. לכן כן, הסכום הוא כל המרחב.",
      do=show("q-4"), hold=0.5),
], stage=f'<div class="ps-col">{EXM}</div>',
   panel=STEM
         + st.card("q-1", "plain", "$\\dim W_1=2,\\ \\ \\dim W_2=3$")
         + st.card("q-t", "trap", "⚠️ לא $5$: המימד לכל היותר $4$")
         + st.card("q-3", "plain", "מטריצה מחוץ ל-$W_2$ מוסיפה $1$")
         + st.card("q-4", "rule", "🔑 $W_1+W_2=M_{2\\times2}$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הסכום נפרש על ידי איחוד הבסיסים.", do=show("r-1")),
    P("את האיחוד מדרגים, ומה שנשאר הוא הבסיס. המימד הוא הדרגה.", do=show("r-2")),
    P("לא מחברים מימדים בלי לבדוק תלות, והמימד לא עולה על מימד המרחב כולו.", do=show("r-3")),
    P("ומימד מלא פירושו כל המרחב. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{bd.lines("rc", ["W_1+W_2=\\mathrm{Sp}(B_1\\cup B_2)", "\\dim(W_1+W_2)\\le\\dim W_1+\\dim W_2"], size=44, gap=36, shown=True)}</div>',
   panel=st.card("r-1", "rule", "🔑 איחוד הבסיסים פורש")
         + st.card("r-2", "plain", "מדרגים: בסיס ומימד")
         + st.card("r-3", "trap", "⚠️ לא מחברים מימדים")
         + st.card("r-4", "plain", "מימד מלא = כל המרחב"))

VIDEO = Video("B06", "basis_dim", "סכום תתי-מרחבים", [title, idea, ex1, ex2, exam, recap], bank={"21B-B-Q4b": None})
