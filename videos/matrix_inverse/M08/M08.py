# -*- coding: utf-8 -*-
"""M08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py M08). Boss walkthrough of 3 exam parts.

Source: courses/matrix_inverse/C08.js (boss: lesson strategy). Exam parts, all open (bank key None), none of them a
guided-quiz or boss item:
  25B-A-Q3a  A=(1 -1 0;0 1 1;5 -5 9): A^{-1} by (A|I): R3-5R1, R3/9, R2-R3, R1+R2 ->
             A^{-1} = (14/9 1 -1/9; 5/9 1 -1/9; -5/9 0 1/9)
  25B-A-Q3b  A^{-1} = E4E3E2E1 = (R1+R2)(R2-R3)(R3/9)(R3-5R1)
  23A-A-Q1c  C 2x2 with C^5=(34 -55;-55 89), C^3=(5 -8;-8 13): C invertible, C^{-2} = C^3 (C^5)^{-1} = (5 3;3 2).
             Shown without determinants: C^3 is invertible (ad-bc = 1), so C * (C^2 (C^3)^{-1}) = I.
             (The bank already flags the official slip 3206-3205; the right product is 3026-3025 = 1.)
Avoided on purpose: every boss item (25A-A-Q3a, 25A-B-Q3a, 24A-A-Q3a/b, 21A-A-Q1a/b) and their twins (21A-B-Q3a =
25A-A-Q3a's matrix; 22B-A-Q1a/b = 21A-A-Q1a/b with 5I), and every C01..C07 quiz item.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_param_systems as ps
import w_diagonalization as dg
import w_matrix_inverse as mi

S = sp.Matrix
R_ = sp.Rational
I2 = sp.eye(2)
# ---------------------------------------------------------------- 25B-A-Q3a/b
Qa, Qb = BANK["25B-A-Q3a"], BANK["25B-A-Q3b"]
assert Qa["contextId"] == Qb["contextId"] == "25B-A-c3" and Qa.get("correctId") is None and Qb.get("correctId") is None
A = S([[1, -1, 0], [0, 1, 1], [5, -5, 9]])
ops = [("add", 2, -5, 0), ("scale", 2, R_(1, 9)), ("add", 1, -1, 2), ("add", 0, 1, 1)]
EA, Ai, Es = mi.inverse_run(A, ops)
assert Ai == S([[R_(14, 9), 1, R_(-1, 9)], [R_(5, 9), 1, R_(-1, 9)], [R_(-5, 9), 0, R_(1, 9)]])
assert EA.states[1][0][2, :] == S([[0, 0, 9, -5, 0, 1]])
E1, E2, E3, E4 = Es
assert E1 == S([[1, 0, 0], [0, 1, 0], [-5, 0, 1]]) and E2 == sp.diag(1, 1, R_(1, 9))
assert E3 == S([[1, 0, 0], [0, 1, -1], [0, 0, 1]]) and E4 == S([[1, 1, 0], [0, 1, 0], [0, 0, 1]])
assert E4 * E3 * E2 * E1 == Ai and E1 * E2 * E3 * E4 != Ai
assert sp.diag(1, 1, 9) * E1 * A != sp.eye(3)                       # the trap: 9 instead of 1/9 on the diagonal
assert "\\frac{14}9" in Qa["solution"]

# ---------------------------------------------------------------- 23A-A-Q1c
Qc = BANK["23A-A-Q1c"]
assert Qc.get("correctId") is None and Qc.get("contextId") is None
C3 = S([[5, -8], [-8, 13]])
C5 = S([[34, -55], [-55, 89]])
assert 5 * 13 - (-8) * (-8) == 1 and 34 * 89 - 55 * 55 == 3026 - 3025 == 1
C5i = S([[89, 55], [55, 34]])
assert C5 * C5i == I2
Cm2 = C3 * C5i
assert Cm2 == S([[5, 3], [3, 2]])
Cr = S([[1, -1], [-1, 2]])                                          # a C with these powers exists
assert Cr**3 == C3 and Cr**5 == C5 and (Cr**2).inv() == Cm2
assert C3 * C5 != Cm2                                               # the trap C^3 C^5 = C^8
assert (C3.inv() * Cr**2) * Cr == I2                               # C^{-1} = C^2 (C^3)^{-1}, C^2 commutes with C^3

# ---------------------------------------------------------------- stage pieces
MA = mi.states("ma", EA, size=38, colw=36)
PB = dg.col(dg.row("A^{-1}=E_4E_3E_2E_1", size=40),
            dg.row(dg.mat("h4", E4, size=32, gap=20), dg.mat("h3", E3, size=32, gap=20), dg.mat("h2", E2, size=32, gap=20),
                   dg.mat("h1", E1, size=32, gap=20), size=32, gap=10),
            dg.row("=", dg.mat("hx", Ai, size=34, gap=24), size=34, gap=10, pfx="hres", hidden=True))
PC = ('<div class="dg-col" style="gap:20px">'
      f'<div id="c-0" class="dg-big h" style="font-size:40px">$C^3=\\begin{{pmatrix}}5&-8\\\\-8&13\\end{{pmatrix}},\\ \\ '
      f'C^5=\\begin{{pmatrix}}34&-55\\\\-55&89\\end{{pmatrix}}$</div>'
      '<div id="c-1" class="dg-big h" style="font-size:40px">$5\\cdot13-(-8)(-8)=1\\neq0$</div>'
      '<div id="c-2" class="dg-big h" style="font-size:40px">$C\\cdot\\left(C^2(C^3)^{-1}\\right)=C^3(C^3)^{-1}=I$</div>'
      '<div id="c-3" class="dg-big h" style="font-size:40px">$C^{-5}=(C^5)^{-1}=\\begin{pmatrix}89&55\\\\55&34\\end{pmatrix}$</div>'
      '<div id="c-4" class="dg-big h" style="font-size:40px">$C^{-2}=C^3C^{-5}=\\begin{pmatrix}5&3\\\\3&2\\end{pmatrix}$</div>'
      '</div>')

STEM_A = (f'<div class="qstem"><span class="qid">{Qa["id"]}, {Qb["id"]}</span>'
          '$A=\\begin{pmatrix}1&-1&0\\\\0&1&1\\\\5&-5&9\\end{pmatrix}$. (א) מצאו את $A^{-1}$. '
          '(ב) הציגו את $A^{-1}$ כמכפלה של אלמנטריות.</div>')
STEM_C = (f'<div class="qstem"><span class="qid">{Qc["id"]}</span>$C$ ריבועית מסדר 2 עם '
          '$C^5=\\begin{pmatrix}34&-55\\\\-55&89\\end{pmatrix}$ וגם $C^3=\\begin{pmatrix}5&-8\\\\-8&13\\end{pmatrix}$. '
          'הוכיחו ש-$C$ הפיכה וחשבו את $C^{-2}$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון הבוס של הקורס: שלוש שאלות מבחן אמיתיות, אחת אחרי השנייה."),
    P("הפכית בדירוג, ההפכית כמכפלת אלמנטריות, והפיכות מתוך חזקות של מטריצה."),
    P("נסו לעצור לפני כל פתרון ולפתור לבד.", hold=0.4),
], stage='<div class="kicker">M08 · מטריצות ומטריצה הפיכה</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>הפכית בדירוג, מכפלת אלמנטריות, והפיכות מתוך משוואה.</p>', layout="title")

qa = Scene("qa", "שאלה 1: הפכית", [
    P("שאלה ראשונה: להוכיח שהמטריצה הפיכה, על ידי מציאת ההפכית. כותבים את אֵיי ולידה את היחידה.",
      do=show("ma-s0")),
    P("העמודה הראשונה: בשורה השנייה כבר אפס. בשלישית חמש, אז מחסירים ממנה חמש פעמים את הראשונה.",
      do=hide("ma-s0") + show("ma-s1")),
    P("ויצא מזל: גם המינוס חמש בעמודה השנייה התאפס. בשורה השלישית נשאר תשע, ומימין מינוס חמש, אפס, אחת.",
      do=show("ma-s1-row-2")),
    P("מחלקים את השורה השלישית בתשע. גם בצד ימין: מינוס חמש תשיעיות, אפס, ותשיעית.",
      do=hide("ma-s1", "ma-s1-row-2") + show("ma-s2", "a-t")),
    P("מעל האלכסון: מהשורה השנייה מחסירים את השלישית.", do=hide("ma-s2") + show("ma-s3")),
    P("ולשורה הראשונה מוסיפים את השנייה. משמאל היחידה.", do=hide("ma-s3") + show("ma-s4")),
    P("ההפכית: בשורה הראשונה ארבע עשרה תשיעיות, אחת, ומינוס תשיעית.",
      do=show("ma-s4-col-3", "ma-s4-col-4", "ma-s4-col-5", "a-ok")),
    P("ובדיקה מהירה של איבר אחד: שורה ראשונה של אֵיי כפול עמודה ראשונה של ההפכית. ארבע עשרה תשיעיות פחות חמש תשיעיות, אחת.",
      do=show("a-chk"), hold=0.4),
], stage=MA,
   panel=STEM_A
         + st.card("a-t", "trap", "⚠️ החלוקה בתשע חלה גם על צד ימין")
         + st.card("a-ok", "rule", "🔑 משמאל $I$: מימין $A^{-1}$")
         + st.card("a-chk", "ex", "$\\frac{14}9-\\frac59=1$ ✓"))

qb = Scene("qb", "שאלה 1ב: מכפלה", [
    P("סעיף ב: ארבע פעולות, ולכן ארבע אלמנטריות. הפעולה האחרונה הכי משמאל."),
    P("אִי אחת, הכי מימין: מינוס חמש בשורה השלישית, בעמודה הראשונה.", do=show("h1-c-2-0")),
    P("אִי שתיים: חלוקה בתשע. כלומר תשיעית באלכסון, ולא תשע.", do=hide("h1-c-2-0") + show("h2-c-2-2", "b-t1")),
    P("אִי שלוש: מינוס אחת בשורה השנייה, בעמודה השלישית.", do=hide("h2-c-2-2") + show("h3-c-1-2")),
    P("ואִי ארבע: אחת בשורה הראשונה, בעמודה השנייה.", do=hide("h3-c-1-2") + show("h4-c-0-1")),
    P("ובודקים: המכפלה של ארבע המטריצות, בסדר הזה, נותנת בדיוק את ההפכית מסעיף א.",
      do=hide("h4-c-0-1") + show("hres", "b-ok")),
    P("מי שכותב אותן בסדר הביצוע, מאִי אחת משמאל, מקבל מטריצה אחרת. זו הטעות הנפוצה ביותר כאן.",
      do=show("b-t2"), hold=0.4),
], stage=PB,
   panel=STEM_A
         + st.card("b-t1", "trap", "⚠️ $R_3\\to\\frac19R_3$: על האלכסון $\\frac19$, לא $9$")
         + st.card("b-ok", "rule", "🔑 $E_4E_3E_2E_1=A^{-1}$ ✓")
         + st.card("b-t2", "trap", "⚠️ $E_1E_2E_3E_4\\neq A^{-1}$"))

qc = Scene("qc", "שאלה 2: חזקות", [
    P("שאלה שנייה: לא יודעים מה סִי, רק את סִי בשלישית ואת סִי בחמישית. צריך להוכיח הפיכות ולחשב את סִי בחזקת מינוס שתיים.",
      do=show("c-0")),
    P("סִי בשלישית היא שתיים על שתיים. אֵיי דִּי פחות בִּי סִי שלה: שישים וחמש פחות שישים וארבע, כלומר אחת. לכן היא הפיכה.",
      do=show("c-1")),
    P("ומכאן סִי הפיכה: סִי כפול סִי בריבוע כפול ההפכית של סִי בשלישית, זה סִי בשלישית כפול ההפכית שלה. כלומר היחידה.",
      do=show("c-2")),
    P("עכשיו החשבון. כדאי לראות את מינוס שתיים כשלוש פחות חמש. לכן כופלים את סִי בשלישית בסִי בחזקת מינוס חמש.",
      do=[]),
    P("סִי בחזקת מינוס חמש היא ההפכית של סִי בחמישית. גם לה אֵיי דִּי פחות בִּי סִי שווה אחת.", do=[]),
    P("אז מחליפים את האלכסון, משנים סימן לשאר, ומקבלים שמונים ותשע, חמישים וחמש, חמישים וחמש, שלושים וארבע.",
      do=show("c-3")),
    P("ומכפילים: סִי בשלישית כפול המטריצה הזו. יוצא חמש, שלוש, שלוש, שתיים.", do=show("c-4", "q-ok")),
    P("המלכודת: לכפול את סִי בשלישית בסִי בחמישית עצמה. החזקות מתחברות, ומקבלים סִי בשמינית.", do=show("q-t")),
    P("ובדיקה: המטריצה אחת, מינוס אחת, מינוס אחת, שתיים, נותנת בדיוק את החזקות האלה. ואצלה התוצאה נכונה.",
      do=show("q-chk"), hold=0.5),
], stage=PC,
   panel=STEM_C
         + st.card("q-ok", "rule", "🔑 $C^{-2}=\\begin{pmatrix}5&3\\\\3&2\\end{pmatrix}$")
         + st.card("q-t", "trap", "⚠️ $C^3C^5=C^8$, לא $C^{-2}$")
         + st.card("q-chk", "ex", "$C=\\begin{pmatrix}1&-1\\\\-1&2\\end{pmatrix}$ ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הבוס: הפכית של מטריצה מספרית מוצאים בדירוג של אֵיי ולידה היחידה, ובודקים.", do=show("r-1")),
    P("את ההפכית כמכפלה כותבים מהפעולה האחרונה לראשונה, עם האלמנטריות עצמן.", do=show("r-2")),
    P("ובשאלות על חזקות או משוואות: מגיעים לצורה של מטריצה כפול משהו שווה היחידה.", do=show("r-3")),
    P("סיימתם את הקורס על מטריצות ומטריצה הפיכה. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="dg-big" style="font-size:54px">$\\left(A\\,\\middle|\\,I\\right)\\ \\longrightarrow\\ \\left(I\\,\\middle|\\,A^{-1}\\right)$</div>',
   panel=st.card("r-1", "rule", "🔑 $(A|I)\\to(I|A^{-1})$, ובודקים")
         + st.card("r-2", "rule", "🔑 $A^{-1}=E_k\\cdots E_1$")
         + st.card("r-3", "rule", "🔑 $A\\cdot M=I\\Rightarrow A^{-1}=M$")
         + st.card("r-4", "plain", "🏆"))

VIDEO = Video("M08", "matrix_inverse", "בוס: שאלות מבחן אמיתיות", [title, qa, qb, qc, recap],
              bank={"25B-A-Q3a": None, "25B-A-Q3b": None, "23A-A-Q1c": None})
