# -*- coding: utf-8 -*-
"""V08 · בוס: שאלות מבחן במרוכבים — video script (build: tools/video/vid.py V08). Boss walkthrough, 3 questions.

Source: courses/vectors_complex/C08.js (boss level: the toolkit of factoring, substitution, quadratic formula,
polar roots, |.| of both sides). Exam anchors:
  1. 20A-A-Q1d (z^5 = 5+3i): the one complex-number exam part in the bank that no guided quiz or boss level uses.
     Its traps are the bank's own pitfalls (dividing only 2pi k by 5, not theta; the modulus root is the 10th root
     of 34, not the 5th).
  2. original "בסגנון מבחן": z^2 = 2i conj(z) (toolkit 5: |.| of both sides gives |z| = 0 or 2, then multiply by z:
     z^3 = 8i). Solutions 0, sqrt3+i, -sqrt3+i, -2i, each checked in the ORIGINAL equation.
  3. original "בסגנון מבחן": (z-1)^4 = -4 (toolkit 2: substitute w = z-1). Solutions 2+-i and +-i.
Avoided on purpose: all six boss items (25B-A-Q2d, 21A-B-Q2e, 20B-A-Q1d, 23A-B-Q2d, 23A-A-Q2d, 21B-B-Q2d) and every
quiz item of V01-V07's levels; the originals use other equations (not 4z = conj(z)^2, not w^3 = 8i after a shift
by (7-i)/(3+i)), and the roots-of-unity sum of 22A-A-Q2e is never mentioned.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_vectors_complex as w

I, pi = sp.I, sp.pi
cis = lambda t: sp.cos(t) + I * sp.sin(t)
s3 = sp.sqrt(3)
Z = sp.Symbol("z")

# ---------------------------------------------------------------- 1. exam 20A-A-Q1d: z^5 = 5+3i
Q = BANK["20A-A-Q1d"]
assert "z^5=3i+5" in Q["question"].replace(" ", "") and Q.get("correctId") is None
wv = 5 + 3 * I
assert sp.Abs(wv) == sp.sqrt(34) and sp.arg(wv) == sp.atan(sp.Rational(3, 5))
rr = sp.root(sp.sqrt(34), 5)
assert sp.simplify(rr - sp.root(34, 10)) == 0 and abs(float(rr) - 1.423) < 1e-3
th = sp.atan(sp.Rational(3, 5))
deg = [float((th + 2 * pi * k) / 5 * 180 / pi) for k in range(5)]
assert [round(d, 2) for d in deg] == [6.19, 78.19, 150.19, 222.19, 294.19]
for k in range(5):
    zk = rr * cis((th + 2 * pi * k) / 5)
    assert abs(complex(sp.N(zk**5)) - complex(5, 3)) < 1e-9
# the trap: (theta/1 + 2 pi k)/5 with theta NOT divided is not a root
bad = rr * cis(th + 2 * pi * 0 / 5)
assert abs(complex(sp.N(bad**5)) - complex(5, 3)) > 1
assert "\\sqrt[10]{34}" in Q["solution"]

# ---------------------------------------------------------------- 2. original: z^2 = 2i conj(z)
a, b = sp.symbols("a b", real=True)
r = sp.symbols("r", nonnegative=True)
assert sp.solve(r**2 - 2 * r, r) == [0, 2]                  # |z|^2 = 2|z|
assert sp.expand(2 * I * 4) == 8 * I                        # z^3 = 2i z conj(z) = 2i |z|^2 = 8i
roots2 = [sp.expand(2 * cis(pi / 6 + 2 * pi * k / 3)) for k in range(3)]
assert roots2 == [s3 + I, -s3 + I, -2 * I]
sols2 = [0] + roots2
for s in sols2:
    assert sp.expand(s**2 - 2 * I * sp.conjugate(s)) == 0
full = sp.solve([sp.re(sp.expand((a + b * I) ** 2 - 2 * I * (a - b * I))),
                 sp.im(sp.expand((a + b * I) ** 2 - 2 * I * (a - b * I)))], [a, b])
assert sorted(full, key=lambda t: (float(t[0]), float(t[1]))) == [(-s3, 1), (0, -2), (0, 0), (s3, 1)]
# the trap: dropping z = 0 (dividing by |z|)

# ---------------------------------------------------------------- 3. original: (z-1)^4 = -4
assert sp.Abs(-4) == 4 and sp.arg(-4) == pi
ws = [sp.expand(sp.sqrt(2) * cis(pi / 4 + k * pi / 2)) for k in range(4)]
assert ws == [1 + I, -1 + I, -1 - I, 1 - I]
zs = [sp.expand(x + 1) for x in ws]
assert zs == [2 + I, I, -I, 2 - I]
for s in zs:
    assert sp.expand((s - 1) ** 4) == -4
assert set(sp.solve((Z - 1) ** 4 + 4, Z)) == set(zs)
# the trap: answering with the w's (forgetting z = w + 1)
assert sp.expand(((1 + I) - 1) ** 4) != -4

# ---------------------------------------------------------------- stage pieces
EX1 = w.lines("e1", [r"r=|5+3i|=\sqrt{25+9}=\sqrt{34}",
                     r"\theta=\arctan\frac35",
                     r"z_k=\sqrt[5]{\sqrt{34}}\,\mathrm{cis}\frac{\theta+2\pi k}{5}",
                     r"\sqrt[5]{\sqrt{34}}=\sqrt[10]{34}\approx1.423",
                     r"k=0,1,2,3,4:\ \ 6.19^\circ,\ 78.19^\circ,\ 150.19^\circ,\dots"], size=36, gap=18)
EX2 = w.lines("e2", [r"|z|^2=2|z|\ \Rightarrow\ |z|=0\ \ \text{or}\ \ |z|=2",
                     r"z\ne0:\ \ z^3=2i\,z\overline{z}=2i|z|^2=8i",
                     r"8i=8\,\mathrm{cis}\frac\pi2,\quad z_k=2\,\mathrm{cis}\left(\frac\pi6+\frac{2\pi k}{3}\right)",
                     r"\sqrt3+i,\quad -\sqrt3+i,\quad -2i",
                     r"z\in\{0,\ \sqrt3+i,\ -\sqrt3+i,\ -2i\}"], size=34, gap=18)
EX3 = w.lines("e3", [r"w=z-1:\qquad w^4=-4=4\,\mathrm{cis}\,\pi",
                     r"w_k=\sqrt2\,\mathrm{cis}\left(\frac\pi4+\frac{\pi k}{2}\right)",
                     r"w\in\{1+i,\ -1+i,\ -1-i,\ 1-i\}",
                     r"z=w+1\in\{2+i,\ i,\ -i,\ 2-i\}"], size=38, gap=22)

STEM1 = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>פתרו את המשוואה'
         '<div dir="ltr" style="text-align:center;margin:6px 0">$z^5=3i+5$</div></div>')
STEM2 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>מצאו את כל הפתרונות של'
         '<div dir="ltr" style="text-align:center;margin:6px 0">$z^2=2i\\,\\overline{z}$</div></div>')
STEM3 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>מצאו את כל הפתרונות של'
         '<div dir="ltr" style="text-align:center;margin:6px 0">$(z-1)^4=-4$</div></div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון הבוס של הפרק: נפתור שלוש משוואות במרוכבים, בדיוק כמו במבחן."),
    P("שאלה אמיתית עם חזקה חמישית, משוואה עם צמוד, ומשוואה שפותרים בהצבה."),
    P("לפני כל שאלה נשאל: איזה כלי מתאים כאן?", hold=0.4),
], stage='<div class="kicker">V08 · וקטורים ומספרים מרוכבים</div><h1>בוס: שאלות מבחן במרוכבים</h1>'
         '<p>לפתור משוואות במספרים מרוכבים מבחינות קודמות: פירוק, הצבה, ערך מוחלט, שורש ריבועי ונוסחת השורשים.</p>',
   layout="title")

q1 = Scene("q1", "שאלה 1 · חזקה חמישית", [
    P("שאלה ממבחן: $z$ בחזקת חמש שווה חמש ועוד שלוש $i$. המשוואה היא $z^n=w$, אז הכלי: הצגה קוטבית.",
      say="שאלה ממבחן: זֶד בחזקת חמש שווה חמש ועוד שלוש אִי. המשוואה היא זֶד בחזקת אֶן שווה דַאבְּלְיוּ, אז הכלי: הצגה קוטבית."),
    P("המרחק: שורש של עשרים וחמש ועוד תשע, שורש שלושים וארבע.", do=show("e1-0")),
    P("הנקודה ברביע הראשון, ולכן כאן הזווית היא פשוט ארקטנגנס של שלוש חמישיות. היא לא זווית מוכרת, וזה בסדר.",
      do=show("e1-1")),
    P("חמישה פתרונות: שורש חמישי של המרחק, והזווית ועוד $2\\pi k$, הכול חלקי חמש.",
      say="חמישה פתרונות: שורש חמישי של המרחק, והזווית ועוד שתיים פאי קֵיי, הכול חלקי חמש.", do=show("e1-2", "a-t1")),
    P("והמרחק: שורש חמישי של שורש שלושים וארבע הוא שורש עשירי של שלושים וארבע. בערך אחת נקודה ארבע.",
      do=show("e1-3", "a-t2")),
    P("ולמה מחלקים גם את הזווית בחמש? כי לפי דה-מואבר, בחזקת חמש הזווית מוכפלת בחמש, וצריכה לחזור לזווית המקורית."),
    P("בערך במעלות: שש, ואז כל פעם ועוד שבעים ושתיים, כי שלוש מאות שישים חלקי חמש זה שבעים ושתיים.",
      do=show("e1-4", "a-ok"), hold=0.4),
], stage=f'<div class="vc-col">{EX1}</div>',
   panel=STEM1
         + st.card("a-t1", "trap", "⚠️ מחלקים בחמש גם את $\\theta$, לא רק את $2\\pi k$")
         + st.card("a-t2", "trap", "⚠️ $\\sqrt[5]{\\sqrt{34}}=\\sqrt[10]{34}$, לא $\\sqrt[5]{34}$")
         + st.card("a-ok", "rule", "🔑 חמישה פתרונות, במרווחים של $72^\\circ$"))

q2 = Scene("q2", "שאלה 2 · משוואה עם צמוד", [
    P("שאלה שנייה, בסגנון מבחן: $z$ בריבוע שווה שתיים $i$ כפול הצמוד של $z$. יש צמוד, אז מתחילים בערך מוחלט.",
      say="שאלה שנייה, בסגנון מבחן: זֶד בריבוע שווה שתיים אִי כפול הצמוד של זֶד. יש צמוד, אז מתחילים בערך מוחלט."),
    P("ערך מוחלט של שני האגפים: משמאל, הערך המוחלט בריבוע. מימין, פעמיים הערך המוחלט, כי לצמוד אותו ערך מוחלט.",
      do=show("b-1")),
    P("מכאן: הערך המוחלט הוא אפס, או שתיים. אפס נותן את הפתרון $z=0$. אסור לאבד אותו.",
      say="מכאן: הערך המוחלט הוא אפס, או שתיים. אפס נותן את הפתרון זֶד שווה אפס. אסור לאבד אותו.",
      do=show("e2-0", "b-t")),
    P("ואם הערך המוחלט שתיים: כופלים את המשוואה ב-$z$. מימין מופיע $z$ כפול הצמוד, כלומר ארבע.",
      say="ואם הערך המוחלט שתיים: כופלים את המשוואה בזֶד. מימין מופיע זֶד כפול הצמוד, כלומר ארבע.",
      do=show("e2-1")),
    P("קיבלנו $z$ בשלישית שווה שמונה $i$. בהצגה קוטבית: שמונה סיס חצי פאי.",
      say="קיבלנו זֶד בשלישית שווה שמונה אִי. בהצגה קוטבית: שמונה סיס חצי פאי.", do=show("e2-2")),
    P("שלושה שורשים ברדיוס שתיים: שורש שלוש ועוד $i$, מינוס שורש שלוש ועוד $i$, ומינוס שתיים $i$.",
      say="שלושה שורשים ברדיוס שתיים: שורש שלוש ועוד אִי, מינוס שורש שלוש ועוד אִי, ומינוס שתיים אִי.",
      do=show("e2-3")),
    P("הרדיוס הוא שורש שלישי של שמונה, שתיים. והזוויות: חצי פאי חלקי שלוש, שישית פאי, ועוד שליש סיבוב בכל צעד."),
    P("כפלנו ב-$z$, אז בודקים במשוואה המקורית. למשל מינוס שתיים $i$: בריבוע מינוס ארבע, ומימין שתיים $i$ כפול שתיים $i$, גם מינוס ארבע.",
      say="כפלנו בזֶד, אז בודקים במשוואה המקורית. למשל מינוס שתיים אִי: בריבוע מינוס ארבע, ומימין שתיים אִי כפול שתיים אִי, גם מינוס ארבע.",
      do=show("b-2")),
    P("סך הכול ארבעה פתרונות: אפס, ועוד שלושת השורשים.", do=show("e2-4"), hold=0.4),
], stage=f'<div class="vc-col">{EX2}</div>',
   panel=STEM2
         + st.card("b-1", "rule", "🔑 $|\\overline{z}|=|z|\\ \\Rightarrow\\ |z|^2=2|z|$")
         + st.card("b-t", "trap", "⚠️ $|z|=0$ הוא פתרון: $z=0$")
         + st.card("b-2", "ex", "$(-2i)^2=-4$<br>$2i\\cdot\\overline{(-2i)}=2i\\cdot2i=-4\\ \\checkmark$"))

q3 = Scene("q3", "שאלה 3 · הצבה", [
    P("שאלה שלישית: $z$ פחות אחת, בחזקת ארבע, שווה מינוס ארבע. ביטוי שחוזר? מציבים משתנה חדש.",
      say="שאלה שלישית: זֶד פחות אחת, בחזקת ארבע, שווה מינוס ארבע. ביטוי שחוזר? מציבים משתנה חדש.", do=show("c-1")),
    P("נסמן $w=z-1$. עכשיו המשוואה פשוטה: $w$ בחזקת ארבע שווה מינוס ארבע, כלומר ארבע סיס פאי.",
      say="נסמן דַאבְּלְיוּ שווה זֶד פחות אחת. עכשיו המשוואה פשוטה: דַאבְּלְיוּ בחזקת ארבע שווה מינוס ארבע, כלומר ארבע סיס פאי.",
      do=show("e3-0")),
    P("המרחק: שורש רביעי של ארבע, שורש שתיים. הזוויות: רבע פאי, ועוד חצי פאי בכל צעד.", do=show("e3-1")),
    P("אז $w$ הוא אחת ועוד $i$, מינוס אחת ועוד $i$, מינוס אחת פחות $i$, ואחת פחות $i$.",
      say="אז דַאבְּלְיוּ הוא אחת ועוד אִי, מינוס אחת ועוד אִי, מינוס אחת פחות אִי, ואחת פחות אִי.", do=show("e3-2")),
    P("אבל השאלה שאלה על $z$. המלכודת: לעצור כאן. חוזרים: $z=w+1$.",
      say="אבל השאלה שאלה על זֶד. המלכודת: לעצור כאן. חוזרים: זֶד שווה דַאבְּלְיוּ ועוד אחת.", do=show("c-t")),
    P("הפתרונות: שתיים ועוד $i$, $i$, מינוס $i$, ושתיים פחות $i$.",
      say="הפתרונות: שתיים ועוד אִי, אִי, מינוס אִי, ושתיים פחות אִי.", do=show("e3-3")),
    P("בדיקה ל-$i$: $i$ פחות אחת הוא מינוס אחת ועוד $i$, ובחזקת ארבע זה מינוס ארבע.",
      say="בדיקה לאִי: אִי פחות אחת הוא מינוס אחת ועוד אִי, ובחזקת ארבע זה מינוס ארבע.", do=show("c-ok"), hold=0.4),
], stage=f'<div class="vc-col">{EX3}</div>',
   panel=STEM3
         + st.card("c-1", "rule", "🔑 ביטוי חוזר: מציבים $w$")
         + st.card("c-t", "trap", "⚠️ חוזרים ל-$z=w+1$")
         + st.card("c-ok", "ex", "$(-1+i)^2=-2i,\\quad (-2i)^2=-4\\ \\checkmark$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום, ארגז הכלים: $z^n=w$, הצגה קוטבית, ולא שוכחים לחלק גם את הזווית.",
      say="לסיכום, ארגז הכלים: זֶד בחזקת אֶן שווה דַאבְּלְיוּ, הצגה קוטבית, ולא שוכחים לחלק גם את הזווית.",
      do=show("r-1")),
    P("יש צמוד? ערך מוחלט לשני האגפים, ולא מאבדים את הפתרון אפס.", do=show("r-2")),
    P("ביטוי חוזר? מציבים משתנה חדש, ובסוף חוזרים למשתנה המקורי.", do=show("r-3")),
    P("ובכל שאלה, בודקים פתרון אחד לפחות במשוואה המקורית. בהצלחה במבחן.", do=show("r-4"), hold=0.6),
], stage='<div class="vc-col"><div class="ps-tag">פירוק · הצבה · ערך מוחלט · שורש ריבועי · הצגה קוטבית</div></div>',
   panel=st.card("r-1", "rule", "🔑 $z^n=w$: $\\ \\sqrt[n]{R}\\,\\mathrm{cis}\\frac{\\varphi+2\\pi k}{n}$")
         + st.card("r-2", "rule", "🔑 $\\overline{z}$: ערך מוחלט של שני האגפים")
         + st.card("r-3", "rule", "🔑 ביטוי חוזר: $w$, ואז חזרה ל-$z$")
         + st.card("r-4", "trap", "⚠️ בודקים במשוואה המקורית"))

VIDEO = Video("V08", "vectors_complex", "בוס: שאלות מבחן במרוכבים", [title, q1, q2, q3, recap],
              bank={"20A-A-Q1d": None})
