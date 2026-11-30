# -*- coding: utf-8 -*-
"""D07 · הוכחות קצרות על ערכים ווקטורים עצמיים — video script (build: tools/video/vid.py D07).

Source: courses/diagonalization/C07.js (lesson + goal). Exam anchor: 22B-B-Q1c (lambda eigenvalue of C with
eigenvector u -> lambda - s is an eigenvalue of C - sI with the same u), an open proof part (bank key None) that no
guided quiz uses. Traps from the bank's pitfalls: writing C u - s (dropping the vector), and claiming the eigenvector
changes. Its siblings 22B-B-Q1a/b/d are avoided (Q1a's formula answers D01-Q2; Q1b = 23B-B-Q1a and Q1d = 23B-B-Q1d
are boss items), as are 19A-A-Q3b/c/d and 23A-A-Q1a/b (they answer D01-Q5 / D07-Q2,Q3).
Avoided on purpose: the C07 quiz facts (combination for the same lambda, v+w for different lambdas, the inverse
1/lambda, similarity PA=BP). The A^2=A example necessarily passes through A^2 v = lambda^2 v (the lesson's own
example, also the C07-Q1 chain); it is written as one chain lambda v = Av = A^2 v = ... and used as a step only.
Worked examples (new): A^2=A -> lambda in {0,1} (sanity matrix (1 1;0 0)); A^2=0 -> lambda=0 (sanity (0 1;0 0)).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_diagonalization as w

S, L = sp.Matrix, w.L
lam = sp.Symbol("lambda")
# ---------------------------------------------------------------- example 1: idempotent
assert sp.solve(lam**2 - lam, lam) == [0, 1]
E = S([[1, 1], [0, 0]])
assert E * E == E and sp.solve(w.charpoly(E), L) == [0, 1]
assert w.is_eig(E, S([1, 0]), 1) and w.is_eig(E, S([1, -1]), 0)
# ---------------------------------------------------------------- example 2: nilpotent
N = S([[0, 1], [0, 0]])
assert N * N == sp.zeros(2) and sp.solve(w.charpoly(N), L) == [0]
assert sp.solve(lam**2, lam) == [0]

# ---------------------------------------------------------------- exam 22B-B-Q1c
Q = BANK["22B-B-Q1c"]
assert Q.get("contextId") is None and "C-sI" in Q["question"] and Q.get("correctId") is None
# a concrete sanity check of the statement (C=(4 2;1 3), lambda=5, u=(2,1), s=3)
C = S([[4, 2], [1, 3]])
u = S([2, 1])
assert w.is_eig(C, u, 5) and (C - 3 * sp.eye(2)) * u == S([4, 2]) == (5 - 3) * u
# symbolic: (C - sI)u = Cu - su
s_ = sp.Symbol("s")
a, b, c, d, u1, u2, l = sp.symbols("a b c d u1 u2 l")
CC, U = S([[a, b], [c, d]]), S([u1, u2])
assert sp.expand((CC - s_ * sp.eye(2)) * U - (CC * U - s_ * U)) == sp.zeros(2, 1)
assert "u-s" in Q["pitfalls"][0].replace(" ", "").replace("\\vec", "")

# ---------------------------------------------------------------- stage pieces
def lines(pfx, tex_lines, size=42):
    return "".join(f'<div id="{pfx}-{k}" class="dg-big h" style="font-size:{size}px">${t}$</div>'
                   for k, t in enumerate(tex_lines))

PR1 = lines("p1", ["A\\vec v=\\lambda\\vec v,\\quad \\vec v\\neq\\vec 0",
                   "\\lambda\\vec v=A\\vec v=A^2\\vec v=A(\\lambda\\vec v)=\\lambda A\\vec v=\\lambda^2\\vec v",
                   "(\\lambda^2-\\lambda)\\vec v=\\vec 0",
                   "\\lambda^2-\\lambda=0\\ \\Rightarrow\\ \\lambda\\in\\{0,1\\}"])
PR2 = lines("p2", ["\\vec 0=A^2\\vec v=\\lambda^2\\vec v", "\\lambda^2=0\\ \\Rightarrow\\ \\lambda=0"])
PRX = lines("px", ["C\\vec u=\\lambda\\vec u,\\quad \\vec u\\neq\\vec 0",
                   "(C-sI)\\vec u=C\\vec u-sI\\vec u",
                   "=\\lambda\\vec u-s\\vec u=(\\lambda-s)\\vec u"], size=44)

STEM = ('<div class="qstem"><span class="qid">22B-B-Q1c</span>הוכיחו שאם $\\lambda$ ערך עצמי של מטריצה הפיכה $C$ '
        'ו-$\\vec u$ וקטור עצמי שמתאים ל-$\\lambda$, ו-$s$ סקלר, אז $\\lambda-s$ ערך עצמי של $C-sI$ עם אותו $\\vec u$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב הוכחות קצרות על ערכים עצמיים, כמו שמופיעות כמעט בכל מבחן."),
    P("נכיר מתכון אחד שעובד כמעט תמיד, ונראה את המקום שבו רוב הסטודנטים מאבדים נקודות."),
    P("ובסוף נוכיח טענה ממבחן.", hold=0.4),
], stage='<div class="kicker">D07 · ליכסון</div><h1>הוכחות קצרות על ערכים ווקטורים עצמיים</h1>'
         '<p>לבנות הוכחות קצרות מההגדרה $A\\vec v=\\lambda\\vec v$.</p>', layout="title")

idea = Scene("idea", "המתכון", [
    P("כל ההוכחות כאן מתחילות באותה שורה: ההגדרה, $A\\vec v=\\lambda\\vec v$, עם וקטור שונה מאפס.",
      say="כל ההוכחות כאן מתחילות באותה שורה: ההגדרה, אֵיי וִי שווה למדא וִי, עם וקטור שונה מאפס.", do=show("i-1")),
    P("אחר כך מפעילים פעולה על שני האגפים: כפל במטריצה, כפל בסקלר, או הצבה של נתון.", do=show("i-2")),
    P("המטרה: להגיע לצורה של מטריצה כפול וקטור, שווה מספר כפול אותו וקטור.", do=show("i-3")),
    P("ובסוף בודקים שהוקטור באמת שונה מאפס. בלי זה ההוכחה לא גמורה.", do=show("i-t"), hold=0.4),
], stage='<div class="dg-col"><div class="dg-big">$A\\vec v=\\lambda\\vec v$</div></div>',
   panel=st.card("i-1", "rule", "🔑 (1) נתון: $A\\vec v=\\lambda\\vec v$, $\\ \\vec v\\neq\\vec 0$")
         + st.card("i-2", "rule", "🔑 (2) פעולה על שני האגפים")
         + st.card("i-3", "rule", "🔑 (3) מגיעים ל-$M\\vec x=\\mu\\vec x$")
         + st.card("i-t", "trap", "⚠️ (4) מוודאים $\\vec x\\neq\\vec 0$"))

ex1 = Scene("ex1", "דוגמה ראשונה", [
    P("טענה: אם $A^2=A$, אז כל ערך עצמי של $A$ הוא אפס או אחת.",
      say="טענה: אם אֵיי בריבוע שווה אֵיי, אז כל ערך עצמי של אֵיי הוא אפס או אחת.", do=show("a-0")),
    P("מתחילים מהנתון: וקטור עצמי, שונה מאפס, עם ערך $\\lambda$.",
      say="מתחילים מהנתון: וקטור עצמי, שונה מאפס, עם ערך למדא.", do=show("p1-0")),
    P("עכשיו שרשרת: $\\lambda\\vec v$ זה $A\\vec v$, וזה גם $A^2\\vec v$, כי $A^2=A$.",
      say="עכשיו שרשרת: למדא וִי זה אֵיי וִי, וזה גם אֵיי בריבוע וִי, כי אֵיי בריבוע שווה אֵיי.", do=show("p1-1")),
    P("ומצד שני, $A^2\\vec v$ זה $A$ כפול $\\lambda\\vec v$. מוציאים את הסקלר, ומציבים שוב: $\\lambda^2\\vec v$.",
      say="ומצד שני, אֵיי בריבוע וִי זה אֵיי כפול למדא וִי. מוציאים את הסקלר, ומציבים שוב: למדא בריבוע וִי."),
    P("מעבירים אגף: $\\lambda^2$ פחות $\\lambda$, כפול הוקטור, שווה אפס.",
      say="מעבירים אגף: למדא בריבוע פחות למדא, כפול הוקטור, שווה אפס.", do=show("p1-2")),
    P("והנה הנקודה החשובה: אי אפשר לחלק בוקטור. אבל הוקטור שונה מאפס, ולכן המספר שלפניו חייב להיות אפס.",
      do=show("a-t")),
    P("$\\lambda^2$ פחות $\\lambda$ שווה אפס, כלומר $\\lambda$ הוא אפס או אחת.",
      say="למדא בריבוע פחות למדא שווה אפס, כלומר למדא הוא אפס או אחת.", do=show("p1-3", "a-1")),
    P("בדיקת שפיות: המטריצה אחת, אחת, אפס, אפס מקיימת את הנתון, והערכים העצמיים שלה הם באמת אחת ואפס.",
      do=show("a-2"), hold=0.4),
], stage=f'<div class="dg-col">{PR1}</div>',
   panel=st.card("a-0", "ex", "נתון: $A^2=A$")
         + st.card("a-t", "trap", "⚠️ לא מחלקים בוקטור: $c\\vec v=\\vec 0$ ו-$\\vec v\\neq\\vec 0$ נותן $c=0$")
         + st.card("a-1", "rule", "🔑 $\\lambda\\in\\{0,1\\}$")
         + st.card("a-2", "plain", "בדיקה: $\\begin{pmatrix}1&1\\\\0&0\\end{pmatrix}$, ערכים $0,1$"))

ex2 = Scene("ex2", "דוגמה שנייה", [
    P("עוד טענה באותה שיטה: אם $A^2$ היא מטריצת האפס, אז הערך העצמי היחיד האפשרי הוא אפס.",
      say="עוד טענה באותה שיטה: אם אֵיי בריבוע היא מטריצת האפס, אז הערך העצמי היחיד האפשרי הוא אפס.", do=show("b-0")),
    P("אותה שרשרת: $A^2\\vec v$ שווה $\\lambda^2\\vec v$. אבל $A^2$ אפס, ולכן גם הצד הזה אפס.",
      say="אותה שרשרת: אֵיי בריבוע וִי שווה למדא בריבוע וִי. אבל אֵיי בריבוע אפס, ולכן גם הצד הזה אפס.",
      do=show("p2-0")),
    P("שוב, הוקטור שונה מאפס, ולכן $\\lambda^2=0$, כלומר $\\lambda=0$.",
      say="שוב, הוקטור שונה מאפס, ולכן למדא בריבוע שווה אפס, כלומר למדא שווה אפס.", do=show("p2-1", "b-1")),
    P("בדיקה: למטריצה אפס, אחת, אפס, אפס הריבוע הוא אפס, והפולינום האופייני שלה הוא $\\lambda^2$.",
      say="בדיקה: למטריצה אפס, אחת, אפס, אפס, הריבוע הוא אפס, והפולינום האופייני שלה הוא למדא בריבוע.",
      do=show("b-2"), hold=0.4),
], stage=f'<div class="dg-col">{PR2}</div>',
   panel=st.card("b-0", "ex", "נתון: $A^2=0$")
         + st.card("b-1", "rule", "🔑 $\\lambda=0$")
         + st.card("b-2", "plain", "בדיקה: $\\begin{pmatrix}0&1\\\\0&0\\end{pmatrix}$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $\\lambda$ ערך עצמי של $C$, עם וקטור עצמי $\\vec u$. ו-$s$ סקלר כלשהו.",
      say="שאלה ממבחן: למדא ערך עצמי של סִי, עם וקטור עצמי יוּ. ואֶס סקלר כלשהו."),
    P("צריך להוכיח: $\\lambda$ פחות $s$ ערך עצמי של $C$ פחות $s$ כפול היחידה, עם אותו $\\vec u$.",
      say="צריך להוכיח: למדא פחות אֶס ערך עצמי של סִי פחות אֶס כפול היחידה, עם אותו יוּ."),
    P("מתחילים מהנתון: $C\\vec u=\\lambda\\vec u$, ו-$\\vec u$ שונה מאפס כי הוא וקטור עצמי.",
      say="מתחילים מהנתון: סִי יוּ שווה למדא יוּ, ויוּ שונה מאפס כי הוא וקטור עצמי.", do=show("px-0")),
    P("מפעילים את $C-sI$ על $\\vec u$, ופותחים סוגריים לפי חוק הפילוג.",
      say="מפעילים את סִי פחות אֶס אַיי על יוּ, ופותחים סוגריים לפי חוק הפילוג.", do=show("px-1")),
    P("$C\\vec u$ זה $\\lambda\\vec u$, ו-$I\\vec u$ זה פשוט $\\vec u$. מוציאים גורם משותף.",
      say="סִי יוּ זה למדא יוּ, ואַיי יוּ זה פשוט יוּ. מוציאים גורם משותף.", do=show("px-2")),
    P("קיבלנו: $(C-sI)\\vec u$ שווה $\\lambda$ פחות $s$, כפול $\\vec u$. וזו בדיוק ההגדרה.",
      say="קיבלנו: סִי פחות אֶס אַיי, כפול יוּ, שווה למדא פחות אֶס, כפול יוּ. וזו בדיוק ההגדרה.", do=show("x-1")),
    P("והוקטור שונה מאפס, כי זה אותו $\\vec u$. לכן $\\lambda-s$ ערך עצמי, עם אותו וקטור עצמי.",
      say="והוקטור שונה מאפס, כי זה אותו יוּ. לכן למדא פחות אֶס ערך עצמי, עם אותו וקטור עצמי.", do=show("x-2")),
    P("המלכודת הראשונה: לכתוב $C\\vec u$ פחות $s$, בלי הוקטור. אי אפשר להחסיר מספר מוקטור.",
      say="המלכודת הראשונה: לכתוב סִי יוּ פחות אֶס, בלי הוקטור. אי אפשר להחסיר מספר מוקטור.", do=show("x-t1")),
    P("והשנייה: לטעון שהוקטור העצמי משתנה. הוא לא משתנה, רק הערך זז ב-$s$. ושימו לב: ההפיכות של $C$ לא נחוצה.",
      say="והשנייה: לטעון שהוקטור העצמי משתנה. הוא לא משתנה, רק הערך זז באֶס. ושימו לב: ההפיכות של סִי לא נחוצה.",
      do=show("x-t2"), hold=0.5),
], stage=f'<div class="dg-col">{PRX}</div>',
   panel=STEM
         + st.card("x-1", "rule", "🔑 $(C-sI)\\vec u=(\\lambda-s)\\vec u$")
         + st.card("x-2", "rule", "🔑 $\\vec u\\neq\\vec 0$: וקטור עצמי, ערך $\\lambda-s$")
         + st.card("x-t1", "trap", "⚠️ $sI\\vec u=s\\vec u$, לא $s$")
         + st.card("x-t2", "trap", "⚠️ הוקטור העצמי לא משתנה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל הוכחה מתחילה מההגדרה, עם וקטור שונה מאפס.", do=show("r-1")),
    P("מפעילים פעולה על שני האגפים, ומגיעים לצורה מטריצה כפול וקטור, שווה מספר כפול אותו וקטור.", do=show("r-2")),
    P("לא מחלקים בוקטור: משתמשים בכך שהוא שונה מאפס.", do=show("r-3")),
    P("ובסוף מוודאים שהוקטור אינו אפס. נתראה בשלב הבוס.", do=show("r-4"), hold=0.6),
], stage='<div class="dg-col"><div class="dg-big">$M\\vec x=\\mu\\vec x,\\ \\ \\vec x\\neq\\vec 0$</div></div>',
   panel=st.card("r-1", "rule", "🔑 מתחילים מ-$A\\vec v=\\lambda\\vec v$")
         + st.card("r-2", "rule", "🔑 פעולה על שני האגפים")
         + st.card("r-3", "trap", "⚠️ לא מחלקים בוקטור")
         + st.card("r-4", "rule", "🔑 $\\vec x\\neq\\vec 0$"))

VIDEO = Video("D07", "diagonalization", "הוכחות קצרות על ערכים ווקטורים עצמיים", [title, idea, ex1, ex2, exam, recap],
              bank={"22B-B-Q1c": None})
