from deck_common import *


def receipt_path(x, y, w, h, tooth=12, depth=8):
    points = [f"M{x} {y}", f"L{x + w} {y}", f"L{x + w} {y + h}"]
    xx = x + w
    while xx > x:
        xx = max(x, xx - tooth)
        points.append(f"L{xx} {y + h + depth}")
        xx = max(x, xx - tooth)
        points.append(f"L{xx} {y + h}")
    points.extend([f"L{x} {y}", "Z"])
    return " ".join(points)


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "MECHANISM 02  /  05")
        g.text(
            M,
            94,
            1040,
            "骨架冻结，只允许内容变化",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            1000,
            "8 个段落，顺序与句式全部锁定。禁止增删、禁止调序。",
            size=21,
            color=MUTED,
        )

    with s.group("big-eight") as g:
        g.text(M, 208, 240, "8", size=200, font=DISPLAY, weight="bold", color=INK, leading=1.0)
        g.icon("tabler-outline/lock", 194, 236, size=46, fill=INK)
        g.rect(M, 470, 110, 10, fill=YELLOW)
        g.text(M, 492, 320, "个锁定段落", size=24, weight="bold", color=INK)
        g.text(
            M,
            548,
            340,
            "段落顺序、句式严格按模板，\n只有内容填充变化。",
            size=20,
            color=MUTED,
            leading=1.55,
        )

    with s.group("receipt") as g:
        g.rect(482, 212, 738, 430, fill=YELLOW)
        g.path(receipt_path(470, 200, 738, 430), fill=PAPER, stroke=INK, stroke_width=1.5)
        g.rect(470, 200, 738, 44, fill=INK)
        g.text(
            492,
            214,
            600,
            "THE FROZEN SKELETON",
            size=14,
            font=MONO,
            color=YELLOW,
            letter_spacing=1.5,
        )
        g.icon("tabler-outline/lock", 1158, 208, size=26, fill=YELLOW)

        rows = [
            ("主标题", "《主题 + 全套 + 定位词》"),
            ("副标题", "5–8 个技术词，以可复现承诺收尾"),
            ("首段", "身份 + 来源 + 覆盖 + 承诺"),
            ("模块清单", "按章节切分，每模块 4–7 条"),
            ("重要声明", "按品类定制合规红线"),
            ("适合群体", "4–5 条画像 + 痛点"),
            ("关键词", "15–20 个，三类混合"),
            ("交付行", "秒发、无延迟"),
        ]
        y = 248
        for i, (label, desc) in enumerate(rows):
            g.text(492, y + 9, 34, f"{i + 1:02d}", size=15, font=MONO, color=MUTED)
            g.rect(532, y + 15, 8, 8, fill=YELLOW)
            g.text(552, y + 1, 180, label, size=20, weight="bold", color=INK)
            g.text(740, y + 4, 430, desc, size=17, color=MUTED)
            g.rule(492, y + 40, 1188, y + 40, stroke=HAIR, width=1, dash=(3, 3))
            y += 45

        g.text(
            1180,
            610,
            170,
            "8 / 8 LOCKED",
            size=14,
            font=MONO,
            color=MUTED,
            align="end",
            letter_spacing=0.8,
        )

    footer(s, 6)
    s.save(PROJECT / "svg_output" / "06_skeleton.svg")


if __name__ == "__main__":
    build()
