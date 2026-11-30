# -*- coding: utf-8 -*-
"""K04 · התמונה — video script (build: tools/video/vid.py K04).

Source: courses/kernel_image/C04.js (lesson + goal). Exam anchor: 23B-B-Q5a (dim/basis of Im T and Ker T for
T: R2[x] -> R^4, T(1)=(1,1,1,1), T(x)=(1,2,1,1), T(x^2)=(11,12,11,11)), an open part (bank key None) that no
guided quiz uses; traps = the bank's pitfalls (echelon columns as the Im basis; not translating the kernel vector
back to a polynomial). Its sibling 23B-B-Q5e (a C07 quiz item, transition matrix of other bases) is not touched.
Avoided on purpose: every C04 quiz item (the matrix (1 2 0 3; 2 4 1 7; 3 6 1 10), T: R^3 -> M2x2 (x+y, y+z; x-z, x+y),
T(x,y,z)=(x+2y+z, 2x+y-z, x-y-2z), the "why the original columns" MCQ, bankId 22A-A-Q5a and its context) and the
lesson matrix (1 2 1 0; 0 1 1 1; 1 3 2 1).
Worked example is new: A=(1 2 1; 2 4 3; 1 2 0): col2 = 2 col1, pivots 1,3 -> Im basis (1,2,1), (1,3,0); the echelon
column (1,0,0) is not in Im T.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_kernel_image as w

# ---------------------------------------------------------------- example
A = sp.Matrix([[1, 2, 1], [2, 4, 3], [1, 2, 0]])
E = w.Elim(A.tolist(), 2).add(1, -2, 0).add(2, -1, 0).add(2, 1, 1)     # nvars=2: Elim's bar is unused here
assert E.M == sp.Matrix([[1, 2, 1], [0, 0, 1], [0, 0, 0]])
assert w.pivot_cols(A) == [0, 2] and A.rank() == 2
assert A[:, 1] == 2 * A[:, 0]
IM = [A[:, 0], A[:, 2]]
assert [list(v) for v in IM] == [[1, 2, 1], [1, 3, 0]]
# the echelon pivot column (1,0,0) is not in Im T = Sp{(1,2,1),(1,3,0)}
al, be = sp.symbols("alpha beta")
assert sp.solve(list(al * IM[0] + be * IM[1] - sp.Matrix([1, 0, 0])), [al, be]) == []
assert al * 1 + be * 0 == al            # third row: alpha = 0, then beta = 1 from the first, and the second gives 3 != 0
assert 0 * 2 + 1 * 3 == 3
assert sp.Matrix.hstack(*IM).rank() == 2
MS = w.states("ma", E, size=50, pivots_last=[(0, 0), (1, 2)], gap=48)

# ---------------------------------------------------------------- exam 23B-B-Q5a
Q = BANK["23B-B-Q5a"]
assert Q["contextId"] == "23B-B-c5" and Q.get("correctId") is None
AX = sp.Matrix([[1, 1, 11], [1, 2, 12], [1, 1, 11], [1, 1, 11]])
EX = w.Elim(AX.tolist(), 2).add(1, -1, 0).add(2, -1, 0).add(3, -1, 0)
assert EX.M == sp.Matrix([[1, 1, 11], [0, 1, 1], [0, 0, 0], [0, 0, 0]])
assert w.pivot_cols(AX) == [0, 1] and AX.rank() == 2
assert AX[:, 2] == 10 * AX[:, 0] + AX[:, 1]                           # T(x^2) = 10 T(1) + T(x)
KX = w.null_basis(AX)
assert [list(v) for v in KX] == [[-10, -1, 1]] and w.poly(KX[0]) == "-10-x+x^2"
assert sp.Matrix([1, 0, 0, 0]) == EX.M[:, 0] and AX[:, 0] != EX.M[:, 0]
# the echelon column (1,0,0,0) is not in Im T (all image vectors have equal 1st, 3rd and 4th entries)
assert all(v[0] == v[2] == v[3] for v in (AX[:, 0], AX[:, 1]))
MX = w.states("mx", EX, size=42, pivots_last=[(0, 0), (1, 1)], gap=40)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>$T:\\mathbb{{R}}_2[x]\\to\\mathbb{{R}}^4$ לינארית,'
        '<div dir="ltr" style="text-align:center;margin:2px 0;font-size:28px">$T(1)=(1,1,1,1),\\ T(x)=(1,2,1,1),$<br>$T(x^2)=(11,12,11,11)$</div>'
        'מצאו מימד ובסיס של $\\mathrm{Im}\\,T$ ושל $\\mathrm{Ker}\\,T$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את התמונה של העתקה לינארית."),
    P("נמצא לה בסיס ומימד מתוך עמודות הציר, ונראה למה לוקחים אותן דווקא מהמטריצה המקורית."),
    P("ובסוף נפתור שאלה אמיתית ממבחן: גם תמונה וגם גרעין.", hold=0.4),
], stage='<div class="kicker">K04 · העתקות לינאריות: גרעין ותמונה</div><h1>התמונה</h1>'
         '<p>למצוא בסיס ומימד לתמונה של העתקה מתוך עמודות הציר של המטריצה המקורית.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("התמונה של $T$ היא כל הערכים ש-$T$ מקבלת.", do=show("i-1"), say="התמונה של טִי היא כל הערכים שטִי מקבלת."),
    P("כל וקטור בתחום הוא צירוף של איברי הבסיס. ולכן כל ערך של $T$ הוא צירוף של $T$ על איברי הבסיס.",
      say="כל וקטור בתחום הוא צירוף של איברי הבסיס. ולכן כל ערך של טִי הוא צירוף של טִי על איברי הבסיס."),
    P("ואלה בדיוק העמודות של המטריצה הסטנדרטית. אז התמונה נפרשת על ידי העמודות.", do=show("i-2", "i-c1")),
    P("אבל העמודות יכולות להיות תלויות. צריך לבחור מהן בסיס.", hold=0.2),
    P("המתכון: מדרגים, ומסמנים איפה עמודות הציר.", do=show("i-c2")),
    P("הבסיס הוא העמודות במקומות האלה, אבל מתוך המטריצה **המקורית**.", do=show("i-c3")),
    P("ומימד התמונה הוא מספר עמודות הציר, כלומר הדרגה של המטריצה.", do=show("i-3"), hold=0.4),
], stage='<div class="ki-col">'
         '<div id="i-1" class="ki-big h">$\\mathrm{Im}\\,T=\\{T(v):\\ v\\in V\\}$</div>'
         '<div id="i-2" class="ki-big h">$\\mathrm{Im}\\,T=\\mathrm{Sp}\\{A_1,\\dots,A_n\\}$</div>'
         '<div id="i-3" class="ki-big h">$\\dim\\mathrm{Im}\\,T=\\mathrm{rank}\\,A$</div></div>',
   panel=st.card("i-c1", "plain", "$A_1,\\dots,A_n$: העמודות של $A$")
         + st.card("i-c2", "rule", "🔑 מדרגים: <b>איפה</b> הצירים")
         + st.card("i-c3", "rule", "🔑 לוקחים את העמודות <b>מהמקורית</b>"))

ex1 = Scene("ex1", "דוגמה", [
    P("הנה מטריצה סטנדרטית של העתקה מהמרחב התלת-ממדי לעצמו.", do=show("ma-s0")),
    P("כבר רואים משהו: העמודה השנייה היא פעמיים הראשונה. היא לא תוסיף כלום לפרישה.",
      do=show("ma-s0-col-0", "ma-s0-col-1")),
    P("מדרגים: מהשורה השנייה מחסירים פעמיים את הראשונה.", do=hide("ma-s0", "ma-s0-col-0", "ma-s0-col-1") + show("ma-s1")),
    P("מהשלישית מחסירים את הראשונה.", do=hide("ma-s1") + show("ma-s2")),
    P("ומוסיפים לשלישית את השנייה. השורה השלישית מתאפסת.", do=hide("ma-s2") + show("ma-s3")),
    P("האיברים המובילים בעמודה הראשונה ובשלישית. אלה עמודות הציר.", do=show("ma-s3-pv-0-0", "ma-s3-pv-1-2")),
    P("עכשיו חוזרים למטריצה המקורית, ולוקחים ממנה את העמודה הראשונה והשלישית.", do=show("a-1")),
    P("הבסיס: אחת, שתיים, אחת, ואחת, שלוש, אפס. מימד התמונה שתיים.", do=show("a-ok")),
    P("ומה אם היינו לוקחים את העמודות של המדורגת? אחת, אפס, אפס, ואחת, אחת, אפס.", do=show("a-2")),
    P("נבדוק אם אחת, אפס, אפס בכלל בתמונה. מהרכיב השלישי: המקדם של אחת, שתיים, אחת חייב להיות אפס.", do=show("a-3")),
    P("אז נשאר רק אחת, שלוש, אפס, והרכיב השני יוצא שלוש, לא אפס. הווקטור לא בתמונה!", do=show("a-t"), hold=0.4),
    P("הסיבה: פעולות שורה שומרות על **מקומות** הצירים, אבל משנות את העמודות עצמן.", do=show("a-r"), hold=0.3),
], stage=f'<div class="ki-col" style="gap:30px">{MS}'
         '<div id="a-1" class="ki-mid h">$\\mathrm{Im}\\,T=\\mathrm{Sp}\\{(1,2,1),\\ (1,3,0)\\}$</div>'
         '<div id="a-3" class="ki-mid h">$\\alpha(1,2,1)+\\beta(1,3,0)=(1,0,0)\\ \\Rightarrow\\ \\alpha=0,\\ \\beta=1,\\ 3\\neq0$</div></div>',
   panel=st.card("a-ok", "rule", "🔑 בסיס: $(1,2,1),\\ (1,3,0)$. $\\dim\\mathrm{Im}\\,T=2$")
         + st.card("a-2", "plain", "עמודות המדורגת: $(1,0,0),\\ (1,1,0)$")
         + st.card("a-t", "trap", "⚠️ $(1,0,0)\\notin\\mathrm{Im}\\,T$")
         + st.card("a-r", "rule", "🔑 מהמדורגת: המקומות. מהמקורית: הווקטורים"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $T$ מפולינומים ממעלה שתיים אל ארבעה ממדים, ונתון $T$ על הבסיס הסטנדרטי.",
      say="שאלה ממבחן: טִי מפולינומים ממעלה שתיים אל ארבעה ממדים, ונתון טִי על הבסיס הסטנדרטי."),
    P("מבקשים מימד ובסיס לתמונה ולגרעין. קודם כותבים את שלוש התמונות כעמודות.", do=show("mx-s0")),
    P("מדרגים: מכל אחת משלוש השורות התחתונות מחסירים את הראשונה.", do=hide("mx-s0") + show("mx-s1")),
    P("אחרי שלוש הפעולות נשארות שתי שורות שאינן אפס.", do=hide("mx-s1") + show("mx-s3")),
    P("עמודות הציר: הראשונה והשנייה.", do=show("mx-s3-pv-0-0", "mx-s3-pv-1-1")),
    P("לכן בסיס התמונה הוא העמודות האלה מהמקורית: אחת אחת אחת אחת, ואחת שתיים אחת אחת. המימד שתיים.", do=show("x-ok1")),
    P("ומה עם העמודה השלישית? היא עשר פעמים הראשונה ועוד השנייה. לכן אינה נחוצה.", do=show("x-1")),
    P("עכשיו הגרעין: משתנה חופשי אחד, השלישי. נציב בו $s$.", do=show("x-2"),
      say="עכשיו הגרעין: משתנה חופשי אחד, השלישי. נציב בו אֶס."),
    P("מהשורה השנייה: השני הוא מינוס $s$. ומהראשונה: הראשון הוא מינוס עשר $s$.", do=show("x-3"),
      say="מהשורה השנייה: השני הוא מינוס אֶס. ומהראשונה: הראשון הוא מינוס עשר אֶס."),
    P("ומתרגמים לפולינום: מינוס עשר, פחות $x$, ועוד $x$ בריבוע. מימד הגרעין אחת.", do=show("x-ok2"),
      say="ומתרגמים לפולינום: מינוס עשר, פחות אִקְס, ועוד אִקְס בריבוע. מימד הגרעין אחת."),
    P("המלכודת: לקחת את עמודות המדורגת. אחת אפס אפס אפס לא בתמונה, כי בכל וקטור בה הרכיב הראשון שווה לשלישי.",
      do=show("x-t1")),
    P("ומלכודת שנייה: להשאיר את הגרעין כווקטור מספרים. התחום הוא פולינומים.", do=show("x-t2"), hold=0.5),
], stage=f'<div class="ki-col" style="gap:20px">{MX}'
         '<div id="x-1" class="ki-mid h">$(11,12,11,11)=10\\,(1,1,1,1)+(1,2,1,1)$</div>'
         '<div id="x-2" class="ki-mid h" style="font-size:34px">$x_3=s,\\ \\ x_2=-s,\\ \\ x_1=-x_2-11s=-10s$</div>'
         '<div id="x-3" class="ki-mid h" style="font-size:34px">$(x_1,x_2,x_3)=s\\,(-10,-1,1)$</div></div>',
   panel=STEM
         + st.card("x-ok1", "rule", "🔑 $\\mathrm{Im}\\,T=\\mathrm{Sp}\\{(1,1,1,1),(1,2,1,1)\\}$, מימד $2$")
         + st.card("x-ok2", "rule", "🔑 $\\mathrm{Ker}\\,T=\\mathrm{Sp}\\{-10-x+x^2\\}$, מימד $1$")
         + st.card("x-t1", "trap", "⚠️ $(1,0,0,0)\\notin\\mathrm{Im}\\,T$")
         + st.card("x-t2", "trap", "⚠️ הגרעין: פולינום, לא $(-10,-1,1)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: התמונה נפרשת על ידי העמודות של המטריצה הסטנדרטית.", do=show("r-1")),
    P("מדרגים כדי לדעת איפה הצירים, ולוקחים את העמודות האלה מהמקורית.", do=show("r-2")),
    P("מימד התמונה הוא הדרגה. ובטווח של פולינומים או מטריצות, מתרגמים חזרה. נתראה ברמה הבאה.", do=show("r-3"), hold=0.6),
], stage='<div class="ki-col"><div class="ki-big">$\\dim\\mathrm{Im}\\,T=\\mathrm{rank}\\,A$</div></div>',
   panel=st.card("r-1", "rule", "🔑 התמונה = פרישת העמודות")
         + st.card("r-2", "trap", "⚠️ מקומות מהמדורגת, עמודות מהמקורית")
         + st.card("r-3", "rule", "🔑 מימד = מספר עמודות הציר"))

VIDEO = Video("K04", "kernel_image", "התמונה", [title, idea, ex1, exam, recap],
              bank={"23B-B-Q5a": None})
