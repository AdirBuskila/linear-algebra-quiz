# -*- coding: utf-8 -*-
"""K05 · משפט המימדים, חח״ע ועל — video script (build: tools/video/vid.py K05).

Source: courses/kernel_image/C05.js (lesson + goal). Exam anchor: 21A-B-Q5d (is T: M2x2 -> R2[x],
T(a b; c d) = (a+2b+8c+d) + (-3a+2b+5d)x + (a+b+5c)x^2 invertible? no: rank 2, dim Ker 2, and 4 != 3), an open part
(bank key None) that no guided quiz uses; trap = the bank's pitfall (stopping at "not onto" without concluding).
Avoided on purpose: every C05 quiz item (R^5 -> R^3 with dim Im 3, R^4 -> R^3 "necessarily", R1[x] -> R^4, the
R3[x] -> R^3 map with dims 2/2, the "which reason proves not onto" MCQ, M2x2 -> R3[x] injective, bankId 24A-A-Q5b).
Worked examples are new: T(x,y,z)=(x+y, y+z): dim Ker 1, dim Im 2 -> onto, not 1-1; dimension-only arguments for
R^3 -> R^2 (never 1-1) and R^2 -> R^3 (never onto).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_kernel_image as w

# ---------------------------------------------------------------- example
A = sp.Matrix([[1, 1, 0], [0, 1, 1]])
assert A.rank() == 2 and A.cols - A.rank() == 1
K = w.null_basis(A)
assert [list(v) for v in K] == [[1, -1, 1]]
assert w.pivot_cols(A) == [0, 1]
MA = w.mat("ma", A, size=54, pivots=[(0, 0), (1, 1)], hidden=True)
# R^3 -> R^2: dim Ker = 3 - dim Im >= 3 - 2 = 1;  R^2 -> R^3: dim Im <= 2 < 3
assert all(3 - r >= 1 for r in range(0, 3)) and all(r < 3 for r in range(0, 3))

# ---------------------------------------------------------------- exam 21A-B-Q5d
Q = BANK["21A-B-Q5d"]
assert Q["contextId"] == "21A-B-c5" and Q.get("correctId") is None and Q["solution"].startswith("**לא.**")
a, b, c, d, x = sp.symbols("a b c d x")
img = (a + 2 * b + 8 * c + d) + (-3 * a + 2 * b + 5 * d) * x + (a + b + 5 * c) * x**2
AX = sp.Matrix([[sp.Poly(img, x).coeff_monomial(x**k).coeff(s) for s in (a, b, c, d)] for k in range(3)])
assert AX == sp.Matrix([[1, 2, 8, 1], [-3, 2, 0, 5], [1, 1, 5, 0]])
EX = w.Elim(AX.tolist(), 3).add(1, 3, 0).add(2, -1, 0).scale(1, sp.Rational(1, 8)).add(2, 1, 1)
assert EX.M == sp.Matrix([[1, 2, 8, 1], [0, 1, 3, 1], [0, 0, 0, 0]])
assert AX.rank() == 2 and 4 - AX.rank() == 2
MX = w.states("mx", EX, size=44, pivots_last=[(0, 0), (1, 1)], gap=40)

STEM = (f'<div class="qstem" style="line-height:1.2"><span class="qid">{Q["id"]}</span>$T:M_{{2\\times2}}\\to\\mathbb{{R}}_2[x]$,'
        '<div dir="ltr" style="text-align:center;margin:2px 0;font-size:28px">$T\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}=(a+2b+8c+d)$<br>$+(-3a+2b+5d)x+(a+b+5c)x^2$</div>'
        'האם $T$ הפיכה? נמקו!</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחבר בין הגרעין לתמונה בעזרת משפט המימדים."),
    P("נלמד להכריע ולנמק אם העתקה היא חד חד ערכית, ואם היא על."),
    P("ובסוף נכריע בשאלה ממבחן אם העתקה הפיכה.", hold=0.4),
], stage='<div class="kicker">K05 · העתקות לינאריות: גרעין ותמונה</div><h1>משפט המימדים, חח״ע ועל</h1>'
         '<p>להשתמש במשפט המימדים, ולהכריע ולנמק אם העתקה חח״ע ואם היא על.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("משפט המימדים: מימד הגרעין ועוד מימד התמונה שווה למימד התחום.", do=show("i-1")),
    P("למה? מימד התמונה הוא מספר עמודות הציר, ומימד הגרעין הוא מספר המשתנים החופשיים.", do=show("i-c0")),
    P("ויחד הם בדיוק כל העמודות, כלומר מימד התחום.", hold=0.2),
    P("העתקה היא **חד חד ערכית** אם ורק אם הגרעין מכיל רק את וקטור האפס. כלומר מימד הגרעין אפס.",
      do=show("i-2", "i-c1")),
    P("והיא **על** אם ורק אם התמונה היא כל הטווח. כלומר מימד התמונה שווה למימד **הטווח**.", do=show("i-3", "i-c2")),
    P("שימו לב לשתי ההשוואות: חד חד ערכית נבדקת בגרעין, ועל נבדקת בתמונה מול הטווח.", do=show("i-t"), hold=0.4),
], stage='<div class="ki-col">'
         '<div id="i-1" class="ki-big h">$\\dim\\mathrm{Ker}\\,T+\\dim\\mathrm{Im}\\,T=\\dim V$</div>'
         '<div id="i-2" class="ki-big h" dir="rtl">חח״ע &nbsp;⟺&nbsp; $\\dim\\mathrm{Ker}\\,T=0$</div>'
         '<div id="i-3" class="ki-big h" dir="rtl">על &nbsp;⟺&nbsp; $\\dim\\mathrm{Im}\\,T=\\dim W$</div></div>',
   panel=st.card("i-c0", "plain", "חופשיים + צירים = מספר העמודות")
         + st.card("i-c1", "rule", "🔑 חח״ע: $\\mathrm{Ker}\\,T=\\{\\vec 0\\}$")
         + st.card("i-c2", "rule", "🔑 על: $\\mathrm{Im}\\,T=W$")
         + st.card("i-t", "trap", "⚠️ על: משווים ל-$\\dim W$, לא ל-$\\dim V$"))

ex1 = Scene("ex1", "דוגמה", [
    P("ההעתקה: $T(x,y,z)=(x+y,\\ y+z)$. מהמרחב התלת-ממדי אל המישור.", do=show("a-0", "ma"),
      say="ההעתקה: טִי של אִקְס וַואי זֶד, שווה אִקְס ועוד וַואי, ווַואי ועוד זֶד. מהמרחב התלת ממדי אל המישור."),
    P("המטריצה כבר מדורגת, עם שתי עמודות ציר.", do=show("ma-pv-0-0", "ma-pv-1-1")),
    P("לכן מימד התמונה שתיים. ולפי משפט המימדים, מימד הגרעין שלוש פחות שתיים, כלומר אחת.", do=show("a-1")),
    P("בדיקה: הגרעין נפרש על ידי אחת, מינוס אחת, אחת. ואכן אחת פחות אחת זה אפס, וגם מינוס אחת ועוד אחת.", do=show("a-2")),
    P("האם היא חד חד ערכית? לא: מימד הגרעין אחת, שונה מאפס.", do=show("a-c1")),
    P("האם היא על? כן: מימד התמונה שתיים, שווה למימד הטווח, שהוא שתיים.", do=show("a-c2")),
    P("זו העתקה שהיא על, ולא חד חד ערכית. אחת לא גוררת את השנייה!", do=show("a-t"), hold=0.4),
], stage=f'<div class="ki-col" style="gap:30px">'
         '<div id="a-0" class="ki-big h">$T(x,y,z)=(x+y,\\ y+z)$</div>'
         f'{MA}'
         '<div id="a-1" class="ki-mid h">$\\dim\\mathrm{Im}\\,T=2,\\ \\ \\dim\\mathrm{Ker}\\,T=3-2=1$</div>'
         '<div id="a-2" class="ki-mid h">$\\mathrm{Ker}\\,T=\\mathrm{Sp}\\{(1,-1,1)\\}$</div></div>',
   panel=st.card("a-c1", "rule", "🔑 $\\dim\\mathrm{Ker}\\,T=1\\neq0$: לא חח״ע")
         + st.card("a-c2", "rule", "🔑 $\\dim\\mathrm{Im}\\,T=2=\\dim\\mathbb{R}^2$: על")
         + st.card("a-t", "trap", "⚠️ על לא גורר חח״ע, וההפך"))

dims = Scene("dims", "רק לפי מימדים", [
    P("לפעמים אפשר להכריע בלי לחשב כלום, רק לפי המימדים.", hold=0.2),
    P("העתקה מהמרחב התלת-ממדי אל המישור: התמונה יושבת בתוך המישור, אז המימד שלה לכל היותר שתיים.", do=show("d-1")),
    P("לפי משפט המימדים, מימד הגרעין לפחות שלוש פחות שתיים, כלומר לפחות אחת.", do=show("d-2")),
    P("לכן אף העתקה כזו לא יכולה להיות חד חד ערכית.", do=show("d-c1")),
    P("ובכיוון ההפוך, מהמישור אל המרחב התלת-ממדי: מימד התמונה לכל היותר מימד התחום, שתיים.", do=show("d-3")),
    P("ושתיים קטן משלוש, אז התמונה לא יכולה למלא את הטווח. אף העתקה כזו אינה על.", do=show("d-c2")),
    P("ומה כשהמימדים שווים? אז חד חד ערכית ועל קורות יחד: הגרעין אפס בדיוק כשהתמונה מלאה.", do=show("d-c3"), hold=0.4),
], stage='<div class="ki-col" style="gap:26px">'
         '<div id="d-1" class="ki-mid h">$T:\\mathbb{R}^3\\to\\mathbb{R}^2:\\ \\ \\dim\\mathrm{Im}\\,T\\le2$</div>'
         '<div id="d-2" class="ki-mid h">$\\dim\\mathrm{Ker}\\,T=3-\\dim\\mathrm{Im}\\,T\\ge1$</div>'
         '<div id="d-3" class="ki-mid h">$T:\\mathbb{R}^2\\to\\mathbb{R}^3:\\ \\ \\dim\\mathrm{Im}\\,T\\le2<3$</div></div>',
   panel=st.card("d-c1", "rule", "🔑 $\\dim V>\\dim W$: אף פעם לא חח״ע")
         + st.card("d-c2", "rule", "🔑 $\\dim V<\\dim W$: אף פעם לא על")
         + st.card("d-c3", "ex", "$\\dim V=\\dim W$: חח״ע $\\iff$ על"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $T$ ממטריצות שתיים על שתיים אל פולינומים ממעלה שתיים. האם $T$ הפיכה?",
      say="שאלה ממבחן: טִי ממטריצות שתיים על שתיים אל פולינומים ממעלה שתיים. האם טִי הפיכה?"),
    P("הפיכה פירושו חד חד ערכית **וגם** על. מספיק שאחד מהם נכשל.", do=show("x-c0")),
    P("כבר לפי המימדים: ארבע בתחום, שלוש בטווח. ארבע גדול משלוש, אז $T$ לא חד חד ערכית.", do=show("x-c1"),
      say="כבר לפי המימדים: ארבע בתחום, שלוש בטווח. ארבע גדול משלוש, אז טִי לא חד חד ערכית."),
    P("ובכל זאת נחשב, כדי לראות את התמונה המלאה. שורה לכל מקדם של הפולינום, עמודה לכל $a,b,c,d$.", do=show("mx-s0"),
      say="ובכל זאת נחשב, כדי לראות את התמונה המלאה. שורה לכל מקדם של הפולינום, עמודה לכל אֵיי, בִּי, סִי, דִּי."),
    P("מוסיפים לשורה השנייה שלוש פעמים הראשונה, ומהשלישית מחסירים את הראשונה.", do=hide("mx-s0") + show("mx-s2")),
    P("מחלקים את השורה השנייה בשמונה, ומוסיפים אותה לשלישית. השלישית מתאפסת.", do=hide("mx-s2") + show("mx-s4")),
    P("שתי עמודות ציר: מימד התמונה שתיים, ומימד הגרעין ארבע פחות שתיים, גם שתיים.", do=show("mx-s4-pv-0-0", "mx-s4-pv-1-1", "x-1")),
    P("הגרעין שונה מאפס, אז לא חד חד ערכית. ושתיים קטן משלוש, אז גם לא על.", do=show("x-c2")),
    P("ולכן התשובה: $T$ אינה הפיכה.", do=show("x-ok"), say="ולכן התשובה: טִי אינה הפיכה."),
    P("המלכודת: לכתוב רק שהיא לא על, ולעצור. צריך לסיים במסקנה: לכן אינה הפיכה.", do=show("x-t"), hold=0.5),
], stage=f'<div class="ki-col" style="gap:26px">{MX}'
         '<div id="x-1" class="ki-mid h">$\\dim\\mathrm{Im}\\,T=2,\\ \\ \\dim\\mathrm{Ker}\\,T=4-2=2$</div></div>',
   panel=STEM
         + st.card("x-c0", "plain", "הפיכה = חח״ע <b>וגם</b> על")
         + st.card("x-c1", "rule", "🔑 $4>3$: לא חח״ע")
         + st.card("x-c2", "rule", "🔑 $\\dim\\mathrm{Im}\\,T=2<3$: לא על")
         + st.card("x-ok", "ex", "<b>לא</b> הפיכה")
         + st.card("x-t", "trap", "⚠️ לסיים במסקנה: אינה הפיכה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מימד הגרעין ועוד מימד התמונה שווה למימד התחום.", do=show("r-1")),
    P("חד חד ערכית: מימד הגרעין אפס. על: מימד התמונה שווה למימד הטווח.", do=show("r-2")),
    P("תחום גדול מהטווח: לא חד חד ערכית. תחום קטן מהטווח: לא על. נתראה ברמה הבאה.", do=show("r-3"), hold=0.6),
], stage='<div class="ki-col"><div class="ki-big">$\\dim\\mathrm{Ker}\\,T+\\dim\\mathrm{Im}\\,T=\\dim V$</div></div>',
   panel=st.card("r-1", "rule", "🔑 משפט המימדים")
         + st.card("r-2", "rule", "🔑 חח״ע: Ker. על: Im מול $\\dim W$")
         + st.card("r-3", "trap", "⚠️ הפיכה: גם וגם"))

VIDEO = Video("K05", "kernel_image", "משפט המימדים, חח״ע ועל", [title, idea, ex1, dims, exam, recap],
              bank={"21A-B-Q5d": None})
