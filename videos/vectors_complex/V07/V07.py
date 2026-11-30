# -*- coding: utf-8 -*-
"""V07 · הצגה קוטבית, דה-מואבר ושורשים — video script (build: tools/video/vid.py V07).

Source: courses/vectors_complex/C07.js (lesson + goal). Exam anchor: an original "בסגנון מבחן" question (bank={}):
find all solutions of z^4 = -8-8sqrt3 i. The only fresh bank part on this topic, 20A-A-Q1d (z^5 = 5+3i), is the
boss video V08's anchor, and every other one is a quiz/boss item. The original has the level's trap built in: the
point -8-8sqrt3 i is in the third quadrant, so its angle is 4pi/3, not arctan(sqrt3) = pi/3. Roots 2cis(pi/3+k pi/2):
1+sqrt3 i, -sqrt3+i, -1-sqrt3 i, sqrt3-i (each checked: z^4 = w).
Avoided on purpose: every C07 quiz item (polar form of -1+i; (1+i)^8; the count for z^6=1-i; |z| for z^4=16i;
21A-A-Q2d z^4+8z=0 and the lesson's z^3=-8; 22A-A-Q2e, the roots of unity z^3=1 and their sum). Worked examples are
new: -2-2i = 2sqrt2 cis(5pi/4); (sqrt3+i)^5 = 32cis(5pi/6) = -16sqrt3+16i.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_vectors_complex as w

I, pi = sp.I, sp.pi
cis = lambda t: sp.cos(t) + I * sp.sin(t)
s3 = sp.sqrt(3)

# ---------------------------------------------------------------- polar form of -2-2i (third quadrant)
z0 = -2 - 2 * I
assert sp.Abs(z0) == 2 * sp.sqrt(2) and sp.atan(sp.Rational(-2, -2)) == pi / 4
assert sp.arg(z0) == -3 * pi / 4                            # = 5pi/4 - 2pi
assert sp.expand(2 * sp.sqrt(2) * cis(5 * pi / 4)) == z0
assert sp.expand(2 * sp.sqrt(2) * cis(pi / 4)) == 2 + 2 * I    # the arctan-only answer is the opposite point

# ---------------------------------------------------------------- De Moivre: (sqrt3 + i)^5
assert sp.Abs(s3 + I) == 2 and sp.arg(s3 + I) == pi / 6
p5 = sp.expand((s3 + I) ** 5)
assert p5 == -16 * s3 + 16 * I
assert sp.expand(32 * cis(5 * pi / 6)) == p5

# ---------------------------------------------------------------- exam-style original: z^4 = -8 - 8 sqrt3 i
wv = -8 - 8 * s3 * I
assert sp.Abs(wv) == 16 and sp.simplify(sp.arg(wv) + 2 * pi) == 4 * pi / 3
assert sp.atan(s3) == pi / 3                                 # the arctan trap: pi/3 is the first-quadrant angle
assert sp.expand(16 * cis(pi / 3)) == 8 + 8 * s3 * I         # ... which points to the opposite number
roots = [sp.expand(2 * cis(pi / 3 + k * pi / 2)) for k in range(4)]
assert roots == [1 + s3 * I, -s3 + I, -1 - s3 * I, s3 - I]
for r in roots:
    assert sp.expand(r**4) == wv and sp.Abs(r) == 2
assert len(set(roots)) == 4 and sp.solve(sp.Symbol("z") ** 4 - wv, sp.Symbol("z")).__len__() == 4
# angles step by 2pi/4 = pi/2 (90 degrees): a square
assert all(sp.simplify(roots[(k + 1) % 4] - I * roots[k]) == 0 for k in range(4))

# ---------------------------------------------------------------- stage pieces
PP = w.plane("pp", [
    ("arrow", "z", 0, (-2, -2), "a", "-2-2i"),
    ("circle", "c", 0, 2 * sp.sqrt(2), "m"),
    ("arrow", "bad", 0, (2, 2), "d", "2+2i"),
], lim=3, w=460, h=460, step=1)
PL = w.lines("pl", [r"r=\sqrt{4+4}=2\sqrt2",
                    r"\arctan\frac{-2}{-2}=\arctan1=\frac\pi4",
                    r"\theta=\pi+\frac\pi4=\frac{5\pi}{4}",
                    r"-2-2i=2\sqrt2\,\mathrm{cis}\frac{5\pi}{4}"], size=34, gap=20)
DM = w.lines("dm", [r"\sqrt3+i=2\,\mathrm{cis}\frac\pi6",
                    r"(\sqrt3+i)^5=2^5\,\mathrm{cis}\frac{5\pi}{6}",
                    r"=32\left(-\frac{\sqrt3}{2}+\frac12 i\right)",
                    r"=-16\sqrt3+16i"], size=46, gap=30)
PR = w.plane("pr", [
    ("circle", "c", 0, 2, "m"),
    ("poly", "sq", roots, "c"),
    ("pt", "r0", roots[0], "a", "1+√3i"),
    ("pt", "r1", roots[1], "a", "-√3+i"),
    ("pt", "r2", roots[2], "a", "-1-√3i"),
    ("pt", "r3", roots[3], "a", "√3-i"),
], lim=2.5, w=500, h=500, step=1, ticks=False)
EX = w.lines("xl", [r"|w|=\sqrt{64+192}=16",
                    r"\arg w=\pi+\frac\pi3=\frac{4\pi}{3}",
                    r"z_k=\sqrt[4]{16}\,\mathrm{cis}\frac{\frac{4\pi}{3}+2\pi k}{4}",
                    r"=2\,\mathrm{cis}\left(\frac\pi3+\frac{\pi k}{2}\right),\ k=0,1,2,3"], size=32, gap=16)

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>מצאו את כל הפתרונות של'
        '<div dir="ltr" style="text-align:center;margin:6px 0">$z^4=-8-8\\sqrt3\\,i$</div></div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב מספר מרוכב לפי מרחק וזווית: ההצגה הקוטבית."),
    P("נעלה בחזקה בנוסחת דה-מואבר, ונמצא את כל השורשים של משוואה."),
    P("ובסוף נפתור משוואה בסגנון מבחן עם ארבעה פתרונות.", hold=0.4),
], stage='<div class="kicker">V07 · וקטורים ומספרים מרוכבים</div><h1>הצגה קוטבית, דה-מואבר ושורשים</h1>'
         '<p>לעבור להצגה קוטבית, להעלות בחזקה בנוסחת דה-מואבר, ולמצוא את כל n השורשים של משוואה.</p>',
   layout="title")

polar = Scene("polar", "הצגה קוטבית", [
    P("כל מספר מרוכב שאינו אפס נקבע על ידי שני דברים: המרחק מהראשית, והזווית מהציר הממשי החיובי.",
      do=show("pp-z", "o-1")),
    P("נכתוב כך את מינוס שתיים פחות שתיים $i$. המרחק: שורש של ארבע ועוד ארבע, שתיים שורש שתיים.",
      say="נכתוב כך את מינוס שתיים פחות שתיים אִי. המרחק: שורש של ארבע ועוד ארבע, שתיים שורש שתיים.",
      do=show("pl-0", "pp-c")),
    P("והזווית? המחשבון ייתן ארקטנגנס של אחת: רבע פאי. אבל זו זווית ברביע הראשון.",
      do=show("pl-1")),
    P("והנקודה שלנו ברביע השלישי. רבע פאי מצביע בדיוק לכיוון ההפוך: לשתיים ועוד שתיים $i$.",
      say="והנקודה שלנו ברביע השלישי. רבע פאי מצביע בדיוק לכיוון ההפוך: לשתיים ועוד שתיים אִי.",
      do=show("pp-bad", "o-t")),
    P("לכן מוסיפים פאי: הזווית היא חמישה רבעי פאי.", do=show("pl-2")),
    P("למה פאי? כי הנקודה ההפוכה נמצאת בדיוק חצי סיבוב משם, ולטנגנס יש אותו ערך בשתיהן."),
    P("וההצגה: שתיים שורש שתיים, סיס חמישה רבעי פאי. סיס הוא קיצור של קוסינוס ועוד $i$ סינוס.",
      say="וההצגה: שתיים שורש שתיים, סיס חמישה רבעי פאי. סיס הוא קיצור של קוסינוס ועוד אִי סינוס.",
      do=show("pl-3"), hold=0.4),
], stage=f'<div class="vc-row">{PP}{PL}</div>',
   panel=st.card("o-1", "rule", "🔑 $z=r\\,\\mathrm{cis}\\,\\theta=r(\\cos\\theta+i\\sin\\theta)$")
         + st.card("o-t", "trap", "⚠️ רביע שני או שלישי: מוסיפים $\\pi$ ל-$\\arctan$"))

moivre = Scene("moivre", "דה-מואבר", [
    P("למה זה טוב? כי בכפל של מספרים בהצגה קוטבית, המרחקים מוכפלים והזוויות מתחברות.", do=show("d-1")),
    P("ולכן בחזקה: המרחק בחזקה, והזווית כפול המעריך. זו נוסחת דה-מואבר.", do=show("d-2")),
    P("נחשב שורש שלוש ועוד $i$ בחזקת חמש. המרחק: שתיים. הזווית: שישית פאי.",
      say="נחשב שורש שלוש ועוד אִי בחזקת חמש. המרחק: שתיים. הזווית: שישית פאי.", do=show("dm-0")),
    P("בחזקת חמש: שתיים בחזקת חמש זה שלושים ושתיים, והזווית: חמש פעמים שישית פאי, כלומר חמש שישיות פאי.",
      do=show("dm-1")),
    P("הקוסינוס שם הוא מינוס שורש שלוש חלקי שתיים, והסינוס חצי.", do=show("dm-2")),
    P("התוצאה: מינוס שש עשרה שורש שלוש, ועוד שש עשרה $i$. בלי לפתוח חמישה סוגריים.",
      say="התוצאה: מינוס שש עשרה שורש שלוש, ועוד שש עשרה אִי. בלי לפתוח חמישה סוגריים.",
      do=show("dm-3"), hold=0.4),
], stage=f'<div class="vc-col">{DM}</div>',
   panel=st.card("d-1", "rule", "🔑 $r_1\\mathrm{cis}\\,\\theta_1\\cdot r_2\\mathrm{cis}\\,\\theta_2=r_1r_2\\,\\mathrm{cis}(\\theta_1+\\theta_2)$")
         + st.card("d-2", "rule", "🔑 $(r\\,\\mathrm{cis}\\,\\theta)^n=r^n\\,\\mathrm{cis}(n\\theta)$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: $z$ בחזקת ארבע שווה מינוס שמונה, מינוס שמונה שורש שלוש $i$. מחפשים את כל הפתרונות.",
      say="שאלה בסגנון מבחן: זֶד בחזקת ארבע שווה מינוס שמונה, מינוס שמונה שורש שלוש אִי. מחפשים את כל הפתרונות."),
    P("קודם, אגף ימין בהצגה קוטבית. המרחק: שורש של שישים וארבע ועוד מאה תשעים ושתיים, שש עשרה.",
      do=show("xl-0")),
    P("הזווית: שני החלקים שליליים, אז רביע שלישי. פאי ועוד שליש פאי, ארבעה שלישים פאי.",
      do=show("xl-1", "x-t1"), ),
    P("למשוואה מסדר ארבע יש בדיוק ארבעה פתרונות. מוציאים שורש רביעי מהמרחק, ומחלקים את הזווית בארבע.",
      do=show("x-1")),
    P("אבל לזווית מוסיפים קודם שתיים פאי כפול $k$, עבור $k$ מאפס עד שלוש. בלי זה מקבלים פתרון אחד בלבד.",
      say="אבל לזווית מוסיפים קודם שתיים פאי כפול קֵיי, עבור קֵיי מאפס עד שלוש. בלי זה מקבלים פתרון אחד בלבד.",
      do=show("xl-2", "x-t2")),
    P("השורש הרביעי של שש עשרה הוא שתיים. והזוויות: שליש פאי, ועוד חצי פאי בכל צעד.", do=show("xl-3")),
    P("כולם על מעגל ברדיוס שתיים.", do=show("pr-c")),
    P("$k=0$: אחת ועוד שורש שלוש $i$. $k=1$: מינוס שורש שלוש ועוד $i$.",
      say="קֵיי שווה אפס: אחת ועוד שורש שלוש אִי. קֵיי שווה אחת: מינוס שורש שלוש ועוד אִי.",
      do=show("pr-r0", "pr-r1")),
    P("$k=2$: מינוס אחת פחות שורש שלוש $i$. $k=3$: שורש שלוש פחות $i$.",
      say="קֵיי שווה שתיים: מינוס אחת פחות שורש שלוש אִי. קֵיי שווה שלוש: שורש שלוש פחות אִי.",
      do=show("pr-r2", "pr-r3")),
    P("ארבע נקודות במרווחים של תשעים מעלות: קודקודי ריבוע שמרכזו בראשית.", do=show("pr-sq")),
    P("ובדיקה לאחד מהם: אחת ועוד שורש שלוש $i$ הוא שתיים סיס שליש פאי. בחזקת ארבע: שש עשרה סיס ארבעה שלישים פאי.",
      say="ובדיקה לאחד מהם: אחת ועוד שורש שלוש אִי הוא שתיים סיס שליש פאי. בחזקת ארבע: שש עשרה סיס ארבעה שלישים פאי.",
      do=show("x-ok"), hold=0.5),
], stage=f'<div class="vc-row">{PR}{EX}</div>',
   panel=STEM
         + st.card("x-t1", "trap", "⚠️ $\\arctan\\sqrt3=\\frac\\pi3$ הוא רביע ראשון")
         + st.card("x-1", "rule", "🔑 $z^n=R\\,\\mathrm{cis}\\,\\varphi$: $\\ z_k=\\sqrt[n]R\\,\\mathrm{cis}\\frac{\\varphi+2\\pi k}{n}$")
         + st.card("x-t2", "trap", "⚠️ בלי $2\\pi k$: רק פתרון אחד מתוך ארבעה")
         + st.card("x-ok", "rule", "🔑 $\\left(2\\,\\mathrm{cis}\\frac\\pi3\\right)^4=16\\,\\mathrm{cis}\\frac{4\\pi}3=w$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הצגה קוטבית היא מרחק וזווית. את הזווית בודקים לפי הרביע.", do=show("r-1")),
    P("בכפל הזוויות מתחברות, ובחזקה הזווית מוכפלת במעריך.", do=show("r-2")),
    P("למשוואה מסדר $n$ יש בדיוק $n$ פתרונות, על מעגל, בקודקודי מצולע משוכלל.",
      say="למשוואה מסדר אֶן יש בדיוק אֶן פתרונות, על מעגל, בקודקודי מצולע משוכלל.", do=show("r-3")),
    P("ואל תשכחו את $2\\pi k$. נתראה ברמה הבאה.", say="ואל תשכחו את שתיים פאי קֵיי. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="vc-col">{w.plane("rc", [("circle", "c", 0, 2, "m"), ("poly", "sq", roots, "c")] + [("pt", f"r{j}", roots[j], "a", "") for j in range(4)], lim=2.5, w=520, h=520, shown=("c", "sq", "r0", "r1", "r2", "r3"), ticks=False)}</div>',
   panel=st.card("r-1", "rule", "🔑 $r=|z|$, הזווית לפי הרביע")
         + st.card("r-2", "rule", "🔑 $(r\\,\\mathrm{cis}\\,\\theta)^n=r^n\\mathrm{cis}(n\\theta)$")
         + st.card("r-3", "rule", "🔑 $n$ פתרונות על מעגל")
         + st.card("r-4", "trap", "⚠️ $+2\\pi k$"))

VIDEO = Video("V07", "vectors_complex", "הצגה קוטבית, דה-מואבר ושורשים", [title, polar, moivre, exam, recap], bank={})
