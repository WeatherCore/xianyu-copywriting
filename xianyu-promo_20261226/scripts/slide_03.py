from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "THE FAILURE  /  真实翻车样本", color=RED)
        g.text(
            M,
            94,
            1040,
            "AI 写闲鱼文案，最怕写成 API 大纲",
            size=46,
            weight="bold",
            color=INK,
            leading=1.12,
        )
        g.text(
            M,
            160,
            980,
            "一份 377 页 Spring 笔记，8,801 字，87 条子弹。作者本人判废。",
            size=21,
            color=MUTED,
        )

    with s.group("numbers") as g:
        g.text(M, 214, 560, "8,801", size=120, font=DISPLAY, weight="bold", color=RED, leading=1.0, letter_spacing=-2)
        g.text(M, 372, 560, "字 / 失败文案全文", size=18, color=INK)

        metrics = [
            ("85.4 字", "单条均长", "黄金案例 29.8–37.1"),
            ("82 / 87", "条超过 45 字", "94% 的子弹超标"),
            ("58.3%", "英文占比", "黄金案例 20.1–38.4%"),
        ]
        y = 408
        for value, label, ref in metrics:
            g.text(M, y, 170, value, size=29, weight="bold", color=RED, leading=1.1)
            g.text(M + 178, y + 2, 230, label, size=18, weight="bold", color=INK)
            g.text(M + 178, y + 27, 320, ref, size=17, color=MUTED)
            g.rule(M, y + 55, 548, y + 55, stroke=HAIR, width=1)
            y += 62

    with s.group("quote") as g:
        g.icon("tabler-outline/quote", 694, 206, size=54, fill=RED)
        g.text(
            694,
            278,
            500,
            "“写得很乱，突出不了笔记的含金量，\n完全不同于黄金案例。”",
            size=27,
            weight="bold",
            color=INK,
            leading=1.45,
        )
        g.text(
            694,
            424,
            474,
            "— 作者本人对 v1 的判词",
            size=14,
            font=MONO,
            color=MUTED,
            letter_spacing=0.6,
        )

    with s.group("verdict-stamp") as g:
        with g.subgroup("stamp-rot", rotate=-7, pivot=(1040, 518)) as sg:
            sg.rect(936, 486, 208, 64, fill="none", stroke=RED, stroke_width=3)
            sg.text(
                1040,
                498,
                208,
                "作者判废",
                size=25,
                weight="bold",
                color=RED,
                align="center",
            )

    with s.group("bottom-line") as g:
        g.rule(M, 598, W - M, 598, stroke=RED, width=1.5)
        g.text(
            M,
            612,
            780,
            "不是模型不会写，是规则没告诉它什么算好。",
            size=24,
            weight="bold",
            color=INK,
            leading=1.2,
        )
        g.text(
            W - M,
            614,
            280,
            "来源：anti-patterns.md",
            size=14,
            font=MONO,
            color=MUTED,
            align="end",
        )

    footer(s, 3)
    s.save(PROJECT / "svg_output" / "03_failure.svg")


if __name__ == "__main__":
    build()
