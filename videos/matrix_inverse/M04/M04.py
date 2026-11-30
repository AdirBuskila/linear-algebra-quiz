# -*- coding: utf-8 -*-
"""M04 · הפיכות מתוך משוואה — video script (build: tools/video/vid.py M04).

Source: courses/matrix_inverse/C04.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}):
A^2-4A+3I=0. (a) prove A invertible and write A^{-1} with A: A^{-1} = (1/3)(4I-A); (b) write A^{-2} as xA+yI:
A^{-2} = (1/9)(13I-4A).
No bank anchor on purpose: every polynomial-equation part of the bank is a C04/C08 quiz item (23A-B-Q1a, 23B-B-Q1c,
24A-A-Q1a, 22A-A-Q1b, 21A-A-Q1a/b) or a twin of one (21B-B-Q1b = 23B-B-Q1c with B; 22B-A-Q1a/b = 21A-A-Q1a/b with 5I),
and 24A-A-Q1b needs "A invertible", which is the quiz item 24A-A-Q1a.
Avoided on purpose: the quiz equations A^2+2A-3I, A^2=A (A != I), A^3-A+I, A^3-5A-4I, A^2+A+I, (A-I)^2 and the
contradiction argument of C04-Q2 (never run here). Worked examples are new: A^2+4A-2I=0 -> A^{-1}=(1/2)(A+4I);
A^3-2A+4I=0 -> A^{-1}=(1/4)(2I-A^2) (sign trap); A^2=3A satisfied by 0 and by 3I (no conclusion).
Every identity is checked on a concrete matrix satisfying the equation (companion matrices, diag(1,3)).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_diagonalization as dg

S = sp.Matrix
R = sp.Rational
I2, I3 = sp.eye(2), sp.eye(3)
x = sp.symbols("x")


def companion(coeffs):
    """monic x^n + c_{n-1}x^{n-1} + ... + c_0, coeffs = [c_0, ..., c_{n-1}]"""
    n = len(coeffs)
    C = sp.zeros(n)
    for i in range(1, n):
        C[i, i - 1] = 1
    for i in range(n):
        C[i, n - 1] = -coeffs[i]
    return C


# ---------------------------------------------------------------- example 1: A^2 + 4A - 2I = 0
C1 = companion([-2, 4])
assert C1**2 + 4 * C1 - 2 * I2 == sp.zeros(2)
assert C1 * (C1 + 4 * I2) == 2 * I2 and C1.inv() == (C1 + 4 * I2) / 2

# ---------------------------------------------------------------- example 2: A^3 - 2A + 4I = 0
C2 = companion([4, -2, 0])
assert C2**3 - 2 * C2 + 4 * I3 == sp.zeros(3)
assert C2 * (C2**2 - 2 * I3) == -4 * I3
assert C2.inv() == (2 * I3 - C2**2) / 4 and C2.inv() != (C2**2 - 2 * I3) / 4      # the sign trap

# ---------------------------------------------------------------- free term zero: A^2 = 3A
Z, T3 = sp.zeros(2), 3 * I2
assert Z**2 == 3 * Z and T3**2 == 3 * T3 and Z.rank() == 0 and T3.det() != 0

# ---------------------------------------------------------------- exam (original): A^2 - 4A + 3I = 0
for A in (sp.diag(1, 3), companion([3, -4]), S([[2, 1], [1, 2]])):
    assert A**2 - 4 * A + 3 * I2 == sp.zeros(2)
    assert A * (A - 4 * I2) == -3 * I2
    Ai = (4 * I2 - A) / 3
    assert A * Ai == I2 and Ai * A == I2
    assert (4 * I2 - A)**2 == 16 * I2 - 8 * A + A**2 == 13 * I2 - 4 * A
    assert Ai**2 == (13 * I2 - 4 * A) / 9 == (A**2).inv()
    assert Ai != (A - 4 * I2) / 3                                         # forgetting the minus
assert sp.expand((4 - x)**2 - (16 - 8 * x + x**2)) == 0


def lines(pfx, texs, size=46):
    return ('<div class="dg-col" style="gap:22px">'
            + "".join(f'<div id="{pfx}-{k}" class="dg-big h" style="font-size:{size}px">${t}$</div>' for k, t in enumerate(texs))
            + "</div>")


L1 = lines("l1", ["A^2+4A-2I=0", "A^2+4A=2I", "A(A+4I)=2I", "A\\cdot\\frac12(A+4I)=I", "A^{-1}=\\frac12(A+4I)"])
L2 = lines("l2", ["A^3-2A+4I=0", "A^3-2A=-4I", "A(A^2-2I)=-4I", "A\\cdot\\left(-\\frac14\\right)(A^2-2I)=I",
                  "A^{-1}=\\frac14(2I-A^2)"])
L3 = ('<div class="dg-col" style="gap:22px">'
      '<div id="l3-0" class="dg-big h">$A^2=3A$</div>'
      '<div id="l3-1" class="dg-row h" style="gap:30px;font-size:46px"><span class="dg-sym">$A=0$ ✓</span>'
      '<span class="dg-tag bad">לא הפיכה</span></div>'
      '<div id="l3-2" class="dg-row h" style="gap:30px;font-size:46px"><span class="dg-sym">$A=3I$ ✓</span>'
      '<span class="dg-tag">הפיכה</span></div></div>')
LX = lines("lx", ["A^2-4A=-3I", "A(A-4I)=-3I", "A\\cdot\\frac13(4I-A)=I", "A^{-1}=\\frac13(4I-A)",
                  "A^{-2}=\\frac19(4I-A)^2=\\frac19(16I-8A+A^2)", "A^2=4A-3I", "A^{-2}=\\frac19(13I-4A)"], size=40)

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$A$ ריבועית ומקיימת $A^2-4A+3I=0$. '
        '(א) הוכיחו ש-$A$ הפיכה ובטאו את $A^{-1}$ באמצעות $A$. (ב) בטאו את $A^{-2}$ בצורה $xA+yI$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נוכיח שמטריצה הפיכה, בלי לדעת בכלל מה האיברים שלה."),
    P("כל מה שנתון הוא משוואה פולינומית, ומתוכה נמצא גם את ההפכית."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם סעיף על אֵיי בחזקת מינוס שתיים.", hold=0.4),
], stage='<div class="kicker">M04 · מטריצות ומטריצה הפיכה</div><h1>הפיכות מתוך משוואה</h1>'
         '<p>להגיע לצורה $A\\cdot M=I$, ואז $A^{-1}=M$.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("המטרה: להגיע לצורה אֵיי כפול משהו שווה מטריצת היחידה. אז המשהו הזה הוא ההפכית.", do=show("i-1")),
    P("ניקח מטריצה שמקיימת: אֵיי בריבוע ועוד ארבע אֵיי פחות שתיים אַיי, שווה אפס.", do=show("l1-0")),
    P("שלב ראשון: מעבירים את האיבר עם אַיי לאגף השני. מינוס שתיים אַיי הופך לשתיים אַיי.", do=show("l1-1")),
    P("שלב שני: מוציאים את אֵיי כגורם משותף. ארבע אֵיי הוא אֵיי כפול ארבע אַיי, ולא אֵיי כפול ארבע.",
      do=show("l1-2", "i-t")),
    P("שלב שלישי: מחלקים בשתיים, כלומר כופלים בחצי. קיבלנו אֵיי כפול משהו שווה אַיי.", do=show("l1-3")),
    P("ולכן אֵיי הפיכה, וההפכית היא חצי, כפול אֵיי ועוד ארבע אַיי.", do=show("l1-4")),
    P("ולמה מספיק צד אחד? כי פולינום באֵיי מתחלף עם אֵיי. וממילא בריבועיות מספיק צד אחד.",
      do=show("i-2"), hold=0.4),
], stage=L1,
   panel=st.card("i-1", "rule", "🔑 $A\\cdot M=I\\ \\Rightarrow\\ A^{-1}=M$")
         + st.card("i-t", "trap", "⚠️ $A^2+4A=A(A+4I)$, ולא $A(A+4)$")
         + st.card("i-2", "plain", "$A(A+4I)=(A+4I)A$"))

ex2 = Scene("ex2", "דוגמה עם סימן", [
    P("דוגמה שנייה, עם חזקה שלישית: אֵיי בשלישית פחות שתיים אֵיי ועוד ארבע אַיי, שווה אפס.", do=show("l2-0")),
    P("מעבירים את ארבע אַיי: באגף ימין יוצא מינוס ארבע אַיי. כאן קל לטעות בסימן.", do=show("l2-1")),
    P("מוציאים את אֵיי: אֵיי כפול, אֵיי בריבוע פחות שתיים אַיי, שווה מינוס ארבע אַיי.", do=show("l2-2")),
    P("מחלקים במינוס ארבע. כלומר כופלים במינוס רבע.", do=show("l2-3")),
    P("ומכניסים את המינוס לסוגריים: ההפכית היא רבע, כפול שתיים אַיי פחות אֵיי בריבוע.", do=show("l2-4", "e-1")),
    P("מי ששוכח את המינוס מקבל רבע, כפול אֵיי בריבוע פחות שתיים אַיי. זו בדיוק מינוס ההפכית.",
      do=show("e-t"), hold=0.4),
], stage=L2,
   panel=st.card("e-1", "ex", "בדיקה על מטריצה שמקיימת את המשוואה: $AA^{-1}=I$ ✓")
         + st.card("e-t", "trap", "⚠️ הסימן של האיבר החופשי עובר עם ההעברה"))

zero = Scene("zero", "כשאין איבר חופשי", [
    P("השיטה עובדת כשהמקדם של אַיי שונה מאפס. ומה אם הוא אפס?"),
    P("למשל, אֵיי בריבוע שווה שלוש אֵיי. אין כאן איבר עם אַיי בכלל.", do=show("l3-0")),
    P("מטריצת האפס מקיימת את המשוואה, והיא לא הפיכה.", do=show("l3-1")),
    P("ושלוש פעמים היחידה גם מקיימת אותה: תשע אַיי שווה תשע אַיי. והיא כן הפיכה.", do=show("l3-2")),
    P("אז המשוואה לבדה לא מכריעה. צריך עוד נתון, ובזה תטפלו בתרגול.", do=show("z-1"), hold=0.4),
], stage=L3,
   panel=st.card("z-1", "rule", "🔑 בלי איבר חופשי: ההפיכות לא מובטחת"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: אֵיי בריבוע פחות ארבע אֵיי ועוד שלוש אַיי שווה אפס. ההפכית, ואחר כך אֵיי בחזקת מינוס שתיים."),
    P("סעיף א: מעבירים את שלוש אַיי. באגף ימין מינוס שלוש אַיי.", do=show("lx-0")),
    P("מוציאים את אֵיי כגורם: אֵיי כפול, אֵיי פחות ארבע אַיי, שווה מינוס שלוש אַיי.", do=show("lx-1")),
    P("מחלקים במינוס שלוש, ומכניסים את המינוס לסוגריים: שליש, כפול ארבע אַיי פחות אֵיי.", do=show("lx-2", "x-t1")),
    P("לכן אֵיי הפיכה, וזו ההפכית.", do=show("lx-3")),
    P("סעיף ב: אֵיי בחזקת מינוס שתיים היא ההפכית בריבוע. כלומר תשיעית, כפול הסוגריים בריבוע.", do=show("lx-4")),
    P("פותחים סוגריים: שש עשרה אַיי, פחות שמונה אֵיי, ועוד אֵיי בריבוע. כאן מותר לכתוב פעמיים, כי אֵיי ואַיי מתחלפות.",
      do=show("x-t2")),
    P("אבל התשובה צריכה להיות בלי אֵיי בריבוע. מהנתון: אֵיי בריבוע שווה ארבע אֵיי פחות שלוש אַיי.", do=show("lx-5")),
    P("מציבים: שש עשרה פחות שלוש זה שלוש עשרה אַיי, ומינוס שמונה ועוד ארבע זה מינוס ארבע אֵיי.", do=show("lx-6")),
    P("כלומר אֵיי בחזקת מינוס שתיים שווה תשיעית, כפול שלוש עשרה אַיי פחות ארבע אֵיי.", do=show("x-ok")),
    P("בדיקה: המטריצה האלכסונית עם אחת ושלוש מקיימת את המשוואה, והנוסחה נותנת לה אחת ותשיעית. נכון.",
      do=show("x-chk"), hold=0.5),
], stage=LX,
   panel=STEM
         + st.card("x-t1", "trap", "⚠️ $-\\frac13(A-4I)=\\frac13(4I-A)$")
         + st.card("x-t2", "plain", "$(4I-A)^2=16I-8A+A^2$")
         + st.card("x-ok", "rule", "🔑 $A^{-2}=\\frac19(13I-4A)$")
         + st.card("x-chk", "ex", "בדיקה: עבור $A=\\mathrm{diag}(1,3)$ יוצא $A^{-2}=\\mathrm{diag}(1,\\frac19)$ ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מעבירים את האיבר עם אַיי לאגף אחד.", do=show("r-1")),
    P("מוציאים את אֵיי כגורם, וזוכרים שמספר הופך למספר כפול אַיי.", do=show("r-2")),
    P("מחלקים בסקלר, עם הסימן שלו. מה שנשאר בסוגריים הוא ההפכית.", do=show("r-3")),
    P("ואם אין איבר חופשי, ההפיכות לא מובטחת. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="dg-big" style="font-size:50px">$A\\cdot\\frac13(4I-A)=I$</div>',
   panel=st.card("r-1", "rule", "🔑 מבודדים את $I$")
         + st.card("r-2", "rule", "🔑 $A(\\dots)=cI$")
         + st.card("r-3", "rule", "🔑 $A^{-1}=\\frac1c(\\dots)$")
         + st.card("r-4", "trap", "⚠️ $c=0$: אין מסקנה"))

VIDEO = Video("M04", "matrix_inverse", "הפיכות מתוך משוואה", [title, idea, ex2, zero, exam, recap], bank={})
