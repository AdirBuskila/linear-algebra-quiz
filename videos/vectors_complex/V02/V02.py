# -*- coding: utf-8 -*-
"""V02 · מכפלה סקלרית, זווית וניצבות — video script (build: tools/video/vid.py V02).

Source: courses/vectors_complex/C02.js (lesson + goal). Exam anchor: 25A-B-Q1a (find k<0 such that the planes
S1: -k^2x-y+(k+1)z=2 and S2: x+ky+(2k-3)z=1 are perpendicular): an open part that no guided quiz uses. Its traps are
the bank's own pitfalls (parallel instead of perpendicular, the sign when expanding (k+1)(2k-3), forgetting k<0).
Avoided on purpose: every C02 quiz item ((2,-1,3).(1,4,2); (k,2,-1) perp (3,k,4); the angle of (1,1,0),(0,1,1);
the sign question; the planes of 20A-A-Q1b) and the lesson's (1,2,2).(2,-1,0) and (1,0),(1,1). Worked examples are
new: (3,-1,2).(1,4,-1) = -3 and (3,-1,2).(3,-1,2) = 14; the angle of (2,0) and (-1,sqrt3) = 120 degrees;
(k,k,1) perp (k,-3,2) <=> k in {1,2}.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_vectors_complex as w

V = sp.Matrix
k = sp.symbols("k")

# ---------------------------------------------------------------- example 1: the dot product
u, v = V([3, -1, 2]), V([1, 4, -1])
assert u.dot(v) == -3 and 3 - 4 - 2 == -3
assert u.dot(u) == 14 == u.norm() ** 2

# ---------------------------------------------------------------- example 2: an angle (obtuse)
a, b = V([2, 0]), V([-1, sp.sqrt(3)])
assert a.dot(b) == -2 and a.norm() == 2 and b.norm() == 2
cos = a.dot(b) / (a.norm() * b.norm())
assert cos == sp.Rational(-1, 2) and sp.acos(cos) == 2 * sp.pi / 3

# ---------------------------------------------------------------- example 3: perpendicular with a parameter
e3 = sp.expand(V([k, k, 1]).dot(V([k, -3, 2])))
assert e3 == k**2 - 3 * k + 2 and sp.factor(e3) == (k - 1) * (k - 2)
assert sp.solve(e3, k) == [1, 2]
for kv in (1, 2):
    assert V([kv, kv, 1]).dot(V([kv, -3, 2])) == 0

# ---------------------------------------------------------------- exam 25A-B-Q1a
Q = BANK["25A-B-Q1a"]
assert Q["contextId"] == "25A-B-c1" and Q.get("correctId") is None and "k<0" in Q["question"]
N1, N2 = V([-k**2, -1, k + 1]), V([1, k, 2 * k - 3])
d = sp.expand(N1.dot(N2))
assert sp.expand((k + 1) * (2 * k - 3)) == 2 * k**2 - k - 3          # the expansion the trap is about
assert d == k**2 - 2 * k - 3 and sp.factor(d) == (k - 3) * (k + 1)
roots = sp.solve(d, k)
assert roots == [-1, 3] and [r for r in roots if r < 0] == [-1]
assert N1.subs(k, -1) == V([-1, -1, 0]) and N2.subs(k, -1) == V([1, -1, -5]) and N1.subs(k, -1).dot(N2.subs(k, -1)) == 0
assert "k=-1" in Q["solution"].replace(" ", "")
# the parallel trap: N1 = mu N2 has no solution at all (so "parallel" is a different question)
mu = sp.symbols("mu")
assert sp.solve(list(N1 - mu * N2), [k, mu], dict=True) == []

# ---------------------------------------------------------------- stage pieces
D1 = w.lines("d1", [r"\vec u=(3,-1,2),\quad \vec v=(1,4,-1)",
                    r"\vec u\cdot\vec v=3\cdot1+(-1)\cdot4+2\cdot(-1)",
                    r"=3-4-2=-3",
                    r"\vec u\cdot\vec u=9+1+4=14=\|\vec u\|^2"], size=44, gap=30)
PL = w.plane("pa", [
    ("arrow", "a", 0, (2, 0), "a", "a"),
    ("arrow", "b", 0, (-1, sp.sqrt(3)), "b", "b"),
], lim=3, w=440, h=440, axis_labels=("x", "y"))
AN = w.lines("an", [r"\vec a\cdot\vec b=-2+0=-2", r"\|\vec a\|=2,\quad \|\vec b\|=2",
                    r"\cos\theta=\frac{-2}{2\cdot2}=-\frac12", r"\theta=120^\circ"], size=38, gap=22)
PK = w.lines("pk", [r"(k,k,1)\cdot(k,-3,2)=0", r"k^2-3k+2=0", r"(k-1)(k-2)=0", r"k=1\quad\text{or}\quad k=2"],
             size=46, gap=30)
EX = w.lines("xl", [r"\vec N_1=(-k^2,-1,k+1),\quad \vec N_2=(1,k,2k-3)",
                    r"\vec N_1\cdot\vec N_2=-k^2-k+(k+1)(2k-3)",
                    r"(k+1)(2k-3)=2k^2-k-3",
                    r"-k^2-k+2k^2-k-3=k^2-2k-3=0",
                    r"(k-3)(k+1)=0\ \Rightarrow\ k=3\ \text{or}\ k=-1",
                    r"k<0\ \Rightarrow\ k=-1"], size=38, gap=24)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונים שני מישורים, $k\\in\\mathbb{{R}}$:'
        '<div dir="ltr" style="text-align:center;margin:8px 0">$S_1:\\ -k^2x-y+(k+1)z=2$<br>$S_2:\\ x+ky+(2k-3)z=1$</div>'
        'מצאו $k<0$ עבורו $S_1$ ו-$S_2$ מאונכים זה לזה.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את המכפלה הסקלרית: פעולה שלוקחת שני וקטורים ומחזירה מספר."),
    P("נשתמש בה כדי למצוא זווית בין וקטורים, וכדי לבדוק ניצבות."),
    P("ובסוף נפתור שאלה ממבחן: מתי שני מישורים ניצבים זה לזה.", hold=0.4),
], stage='<div class="kicker">V02 · וקטורים ומספרים מרוכבים</div><h1>מכפלה סקלרית, זווית וניצבות</h1>'
         '<p>לחשב מכפלה סקלרית, למצוא זווית בין וקטורים, ולזהות ניצבות גם בין מישורים דרך הנורמלים.</p>',
   layout="title")

dot = Scene("dot", "מכפלה סקלרית", [
    P("נתונים שני וקטורים במרחב: $\\vec u=(3,-1,2)$, ו-$\\vec v=(1,4,-1)$.",
      say="נתונים שני וקטורים במרחב: יוּ, שלוש מינוס אחת שתיים, ווִי, אחת ארבע מינוס אחת.", do=show("d1-0")),
    P("המכפלה הסקלרית: כופלים רכיב ברכיב, ומחברים את כל המכפלות.", do=show("t-1")),
    P("שלוש כפול אחת, ועוד מינוס אחת כפול ארבע, ועוד שתיים כפול מינוס אחת.", do=show("d1-1")),
    P("כלומר שלוש פחות ארבע פחות שתיים: מינוס שלוש. התוצאה היא **מספר**, לא וקטור.", do=show("d1-2", "t-2")),
    P("ומכפלה של וקטור בעצמו נותנת את סכום הריבועים: ארבע עשרה. זה בדיוק האורך בריבוע.",
      do=show("d1-3", "t-3"), hold=0.4),
], stage=f'<div class="vc-col">{D1}</div>',
   panel=st.card("t-1", "rule", "🔑 $\\vec u\\cdot\\vec v=u_1v_1+u_2v_2+u_3v_3$")
         + st.card("t-2", "trap", "⚠️ התוצאה מספר, לא וקטור")
         + st.card("t-3", "rule", "🔑 $\\vec u\\cdot\\vec u=\\|\\vec u\\|^2$"))

angle = Scene("angle", "זווית", [
    P("המכפלה הסקלרית קשורה לזווית: היא שווה למכפלת האורכים, כפול קוסינוס הזווית ביניהם.", do=show("g-1")),
    P("נבדוק במישור: $\\vec a=(2,0)$, ו-$\\vec b$ עם רכיבים מינוס אחת ושורש שלוש.",
      say="נבדוק במישור: אֵיי, שתיים ואפס, ובִּי עם רכיבים מינוס אחת ושורש שלוש.", do=show("pa-a", "pa-b")),
    P("המכפלה: שתיים כפול מינוס אחת, ועוד אפס. מינוס שתיים.", do=show("an-0")),
    P("האורכים: שתיים, ושורש של אחת ועוד שלוש, כלומר גם שתיים.", do=show("an-1")),
    P("לכן הקוסינוס הוא מינוס שתיים חלקי ארבע: מינוס חצי. והזווית מאה ועשרים מעלות.",
      do=show("an-2", "an-3")),
    P("שימו לב לסימן: מכפלה שלילית נותנת זווית קהה, כמו בציור. חיובית נותנת זווית חדה.", do=show("g-2")),
    P("ומכפלה אפס? הקוסינוס אפס, והזווית תשעים מעלות. אז הווקטורים **ניצבים**.", do=show("g-3"), hold=0.4),
], stage=f'<div class="vc-row">{PL}{AN}</div>',
   panel=st.card("g-1", "rule", "🔑 $\\cos\\theta=\\dfrac{\\vec a\\cdot\\vec b}{\\|\\vec a\\|\\,\\|\\vec b\\|}$")
         + st.card("g-2", "trap", "⚠️ סימן המכפלה: חיובי חדה, שלילי קהה")
         + st.card("g-3", "rule", "🔑 ניצבים בדיוק כאשר $\\vec a\\cdot\\vec b=0$"))

perp = Scene("perp", "ניצבות עם פרמטר", [
    P("כשיש פרמטר, ניצבות היא משוואה. מתי הווקטורים $(k,k,1)$ ו-$(k,-3,2)$ ניצבים?",
      say="כשיש פרמטר, ניצבות היא משוואה. מתי הווקטורים קֵיי קֵיי אחת, וקֵיי מינוס שלוש שתיים, ניצבים?",
      do=show("pk-0")),
    P("מכפלה סקלרית: $k^2-3k+2$. ומשווים לאפס.",
      say="מכפלה סקלרית: קֵיי בריבוע, פחות שלוש קֵיי, ועוד שתיים. ומשווים לאפס.", do=show("pk-1")),
    P("מפרקים: $k-1$ כפול $k-2$.", say="מפרקים: קֵיי פחות אחת, כפול קֵיי פחות שתיים.", do=show("pk-2")),
    P("שני ערכים: $k=1$, או $k=2$. ובשניהם המכפלה באמת מתאפסת.",
      say="שני ערכים: קֵיי שווה אחת, או קֵיי שווה שתיים. ובשניהם המכפלה באמת מתאפסת.", do=show("pk-3", "k-1")),
    P("ובמישורים: למישור יש **נורמל**, וקטור המקדמים של $x$, $y$ ו-$z$. הוא ניצב למישור.",
      say="ובמישורים: למישור יש נורמל, וקטור המקדמים של אִקְס, וַואי וזֶד. הוא ניצב למישור.", do=show("k-2")),
    P("שני מישורים ניצבים זה לזה בדיוק כשהנורמלים שלהם ניצבים.", do=show("k-3"), hold=0.4),
], stage=f'<div class="vc-col">{PK}</div>',
   panel=st.card("k-1", "ex", "$k=1$: $(1,1,1)\\cdot(1,-3,2)=0$")
         + st.card("k-2", "rule", "🔑 $ax+by+cz=d\\ \\Rightarrow\\ \\vec n=(a,b,c)$")
         + st.card("k-3", "rule", "🔑 מישורים ניצבים בדיוק כאשר $\\vec n_1\\cdot\\vec n_2=0$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: שני מישורים עם פרמטר $k$. מחפשים $k$ שלילי שעבורו הם מאונכים.",
      say="שאלה ממבחן: שני מישורים עם פרמטר קֵיי. מחפשים קֵיי שלילי שעבורו הם מאונכים."),
    P("קוראים את הנורמלים מהמקדמים. בראשון: מינוס $k$ בריבוע, מינוס אחת, ו-$k$ ועוד אחת.",
      say="קוראים את הנורמלים מהמקדמים. בראשון: מינוס קֵיי בריבוע, מינוס אחת, וקֵיי ועוד אחת.", do=show("xl-0")),
    P("מאונכים פירושו מכפלה סקלרית אפס. המלכודת הראשונה: לא לדרוש נורמלים מקבילים.",
      do=show("x-t1")),
    P("מכפלה: מינוס $k$ בריבוע, ועוד מינוס $k$, ועוד $k$ ועוד אחת, כפול שתיים $k$ פחות שלוש.",
      say="מכפלה: מינוס קֵיי בריבוע, ועוד מינוס קֵיי, ועוד קֵיי ועוד אחת, כפול שתיים קֵיי פחות שלוש.",
      do=show("xl-1")),
    P("פותחים בזהירות: שתיים $k$ בריבוע, מינוס שלוש $k$ ועוד שתיים $k$, כלומר מינוס $k$, ומינוס שלוש.",
      say="פותחים בזהירות: שתיים קֵיי בריבוע, מינוס שלוש קֵיי ועוד שתיים קֵיי, כלומר מינוס קֵיי, ומינוס שלוש.",
      do=show("xl-2", "x-t2")),
    P("מכנסים: $k$ בריבוע, פחות שתיים $k$, פחות שלוש. ומשווים לאפס.",
      say="מכנסים: קֵיי בריבוע, פחות שתיים קֵיי, פחות שלוש. ומשווים לאפס.", do=show("xl-3")),
    P("הפירוק: $k-3$ כפול $k+1$. שני פתרונות: שלוש, ומינוס אחת.",
      say="הפירוק: קֵיי פחות שלוש, כפול קֵיי ועוד אחת. שני פתרונות: שלוש, ומינוס אחת.", do=show("xl-4")),
    P("והמלכודת השלישית: השאלה ביקשה $k$ שלילי. לכן רק $k=-1$.",
      say="והמלכודת השלישית: השאלה ביקשה קֵיי שלילי. לכן רק קֵיי שווה מינוס אחת.", do=show("xl-5", "x-t3")),
    P("בדיקה: הנורמלים הם מינוס אחת, מינוס אחת, אפס, ואחת, מינוס אחת, מינוס חמש. המכפלה: מינוס אחת ועוד אחת, אפס.",
      do=show("x-ok"), hold=0.5),
], stage=f'<div class="vc-col">{EX}</div>',
   panel=STEM
         + st.card("x-t1", "trap", "⚠️ מאונכים: מכפלה סקלרית אפס, לא נורמלים מקבילים")
         + st.card("x-t2", "trap", "⚠️ הסימנים בפתיחת $(k+1)(2k-3)$")
         + st.card("x-t3", "trap", "⚠️ התנאי $k<0$ פוסל את $k=3$")
         + st.card("x-ok", "rule", "🔑 $(-1,-1,0)\\cdot(1,-1,-5)=0$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מכפלה סקלרית היא סכום מכפלות הרכיבים, והתוצאה מספר.", do=show("r-1")),
    P("הקוסינוס של הזווית הוא המכפלה חלקי מכפלת האורכים, והסימן אומר אם הזווית חדה או קהה.", do=show("r-2")),
    P("ניצבות היא משוואה אחת: מכפלה סקלרית שווה אפס.", do=show("r-3")),
    P("ומישורים ניצבים כשהנורמלים שלהם ניצבים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="vc-col">{w.plane("rc", [("arrow", "a", 0, (2, 0), "a", "a"), ("arrow", "b", 0, (-1, sp.sqrt(3)), "b", "b")], lim=3, w=520, h=520, shown=("a", "b"), axis_labels=("x", "y"))}</div>',
   panel=st.card("r-1", "rule", "🔑 $\\vec u\\cdot\\vec v=\\sum u_iv_i$")
         + st.card("r-2", "rule", "🔑 $\\cos\\theta=\\dfrac{\\vec u\\cdot\\vec v}{\\|\\vec u\\|\\,\\|\\vec v\\|}$")
         + st.card("r-3", "rule", "🔑 ניצבים: מכפלה סקלרית אפס")
         + st.card("r-4", "rule", "🔑 מישורים: דרך הנורמלים"))

VIDEO = Video("V02", "vectors_complex", "מכפלה סקלרית, זווית וניצבות", [title, dot, angle, perp, exam, recap],
              bank={"25A-B-Q1a": None})
