from pathlib import Path
import sys

SKILL_DIR = Path(r"C:\Users\lenovo\.dsh\skills\PPT-master")
if str(SKILL_DIR / "scripts") not in sys.path:
    sys.path.insert(0, str(SKILL_DIR / "scripts"))

from svg_slide import Grid, Rect, Slide  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]

W, H = 1280, 720
M = 72
TOTAL = 12

BG = "#F7F7F2"
PAPER = "#FFFFFF"
INK = "#111111"
MUTED = "#5F635C"
HAIR = "#D8DAD1"
YELLOW = "#FFD43B"
YELLOW_PALE = "#FFF2C2"
YELLOW_DEEP = "#E7A900"
RED = "#C63C27"
RED_BRIGHT = "#E04A2F"
GREEN = "#1F6B4F"
SAGE = "#E8EBE3"
CODE_BG = "#111111"

FONT = "Microsoft YaHei"
DISPLAY = "Arial"
SERIF = "Cambria"
MONO = "Consolas"


def new_slide(role="content", bg=BG, lang="zh-CN"):
    return Slide(
        W,
        H,
        project_path=PROJECT,
        role=role,
        lang=lang,
        bg=bg,
        font=FONT,
    )


def kicker(g, text, y=56, color=INK, x=M):
    g.rect(x, y + 3, 10, 10, fill=YELLOW)
    g.text(
        x + 20,
        y,
        760,
        text,
        size=14,
        font=MONO,
        color=color,
        letter_spacing=1.6,
    )


def footer(s, page, dark=False):
    rule_color = INK if dark else HAIR
    text_color = INK if dark else MUTED
    s.rule(M, 664, W - M, 664, stroke=rule_color, width=1)
    with s.group(f"footer-{page}") as g:
        g.text(
            M,
            675,
            620,
            "xianyu-copywriting  /  AI Skill",
            size=13,
            font=MONO,
            color=text_color,
            letter_spacing=1.0,
        )
        g.text(
            W - M - 100,
            675,
            100,
            f"{page:02d} / {TOTAL:02d}",
            size=13,
            font=MONO,
            color=text_color,
            align="end",
            letter_spacing=1.0,
        )
