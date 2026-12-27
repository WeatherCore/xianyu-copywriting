from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "MECHANISM 03  /  05")
        g.text(
            M,
            94,
            1040,
            "每个卖点，都要能回到 PDF 里",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            1000,
            "事实反推 + 完整阅读，堵住编造与漏读。",
            size=21,
            color=MUTED,
        )

    with s.group("zero-skip") as g:
        g.icon("tabler-outline/file-text", M, 184, size=38, fill=GREEN)
        g.text(M, 220, 300, "0", size=160, font=DISPLAY, weight="bold", color=GREEN, leading=1.0)
        g.text(M, 430, 400, "页静默跳过", size=24, weight="bold", color=INK)
        g.rect(M, 474, 110, 8, fill=YELLOW)
        g.text(M, 500, 430, "已读页数 = 总页数", size=28, weight="bold", color=INK)
        g.icon("tabler-outline/check", 372, 498, size=34, fill=GREEN)
        g.text(M, 560, 430, "交付前对账，不靠印象。", size=16, color=MUTED)

    with s.group("fact-rules") as g:
        rows = [
            ("数字实测", "页数、字数、章节数，从 PDF 反推。"),
            ("证据抽验", "写“全程带截图”之前，先抽验截图。"),
            ("背书零编造", "查无依据的“状元 / 985”不写。"),
        ]
        y = 216
        for i, (label, desc) in enumerate(rows):
            g.rect(650, y + 8, 12, 12, fill=YELLOW)
            g.text(680, y, 470, label, size=24, weight="bold", color=INK)
            g.text(680, y + 34, 510, desc, size=18, color=MUTED, leading=1.45)
            g.rule(650, y + 78, W - M, y + 78, stroke=HAIR, width=1)
            y += 90

    with s.group("fallback") as g:
        g.rect(650, 510, 558, 110, fill=SAGE)
        g.icon("tabler-outline/eye", 670, 532, size=30, fill=INK)
        g.text(
            712,
            522,
            476,
            "扫描版 → 逐页视觉阅读\n个别页读不出 → 明示第 X–Y 页\n绝不静默跳过",
            size=17,
            color=INK,
            leading=1.5,
        )

    footer(s, 7)
    s.save(PROJECT / "svg_output" / "07_facts.svg")


if __name__ == "__main__":
    build()
