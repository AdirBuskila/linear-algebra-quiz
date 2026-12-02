# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends). One per app: videos/app_config.py."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "אלגברה לינארית וייצוג נתונים"          # course.config.json titleHe (used in YouTube titles/descriptions)
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/linear-algebra-quiz/"
BANK = "questions.json"
SIM_PATHS = ["tools/verify/needhelp"]

# same order, names and icons as course.config.json "needHelp" (the order course-ui.js shows). The guided levels are
# C01.. in every course, so a video id is the course letter + the level number: B03 = basis_dim/C03.
COURSES = [
    ("vectors_complex", "וקטורים ומספרים מרוכבים", "🧭"),
    ("param_systems", "מערכות משוואות עם פרמטר", "🧩"),
    ("matrix_inverse", "מטריצות ומטריצה הפיכה", "🔢"),
    ("determinants", "דטרמיננטות", "🧮"),
    ("basis_dim", "תת-מרחבים, בסיס ומימד", "📐"),
    ("kernel_image", "העתקות לינאריות: גרעין ותמונה", "🔀"),
    ("diagonalization", "ליכסון", "♦️"),
]
LETTER = {"V": "vectors_complex", "M": "matrix_inverse", "T": "determinants", "P": "param_systems", "B": "basis_dim", "K": "kernel_image", "D": "diagonalization"}

BONUS_GOAL = {}                      # {"K06a": "goal sentence"} for bonus videos (their own upload description)

SRC = ROOT / "courses"
REF = re.compile(r'"?bankId"?:\s*"([^"]+)"')   # level files: { bankId: "24A-A-Q4a" } (boss levels and K04..K07)


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (level quizzes and the boss levels): never solved in a video"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and re.search(r"boss:\s*true", f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (P03) or the level id (C03)"""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = re.search(r'goal:\s*"([^"]*)"', f.read_text(encoding="utf-8")) if f.exists() else None
    return m.group(1) if m else ""
