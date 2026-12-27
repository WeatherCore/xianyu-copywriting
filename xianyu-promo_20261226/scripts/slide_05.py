from deck_common import *


def build():
    s = new_slide()

    with s.group("copy") as g:
        kicker(g, "MECHANISM 01  /  05")
        g.text(
            M,
            94,
            660,
            "先把五篇全文读完，再动笔",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            620,
            "不是给模型一段摘要，是给它完整的语感。",
            size=21,
            color=MUTED,
        )
        g.rule(M, 232, 610, 232, stroke=HAIR, width=1)
        g.text(
            M,
            262,
            545,
            "规则只能描述标准，\n范本才能让模型摸到标准。",
            size=32,
            weight="bold",
            color=INK,
            leading=1.36,
        )
        g.text(
            M,
            398,
            545,
            "5 篇全文  ·  约 1.5 万字  ·  整篇通读",
            size=18,
            font=MONO,
            color=MUTED,
            letter_spacing=0.8,
        )

        g.text(M, 480, 220, "5", size=120, font=DISPLAY, weight="bold", color=INK, leading=1.0)
        g.rect(M, 610, 92, 8, fill=YELLOW)
        g.text(
            M + 156,
            506,
            380,
            "篇真实成交风格案例，\n从标题到交付行，全部喂给模型。",
            size=18,
            color=INK,
            leading=1.55,
        )

    cases = [
        ("CASE 01", "Claude Code", "从0到1全攻略", -16, False),
        ("CASE 02", "Docker", "从0到1保姆级实战", 16, False),
        ("CASE 03", "MCP", "基础 + 进阶全套", -8, False),
        ("CASE 04", "LangChain", "1.0 框架入门实战", 8, False),
        ("CASE 05", "Maven", "韩顺平全套实战", 0, True),
    ]
    with s.group("paper-fan") as g:
        for i, (tag, name, cn, angle, front) in enumerate(cases):
            with g.subgroup(f"sheet-{i}", rotate=angle, pivot=(962, 600)) as sg:
                sg.rect(852, 180, 220, 400, fill=PAPER, stroke=INK, stroke_width=1.5)
                sg.rect(852, 180, 220, 48, fill=INK)
                sg.icon("tabler-outline/file-text", 1032, 190, size=28, fill=YELLOW)
                if front:
                    sg.text(
                        868,
                        193,
                        150,
                        tag,
                        size=17,
                        font=MONO,
                        color=YELLOW,
                        letter_spacing=1.0,
                    )
                    sg.text(
                        868,
                        246,
                        188,
                        name,
                        size=24,
                        font=SERIF,
                        weight="bold",
                        color=INK,
                    )
                    sg.text(
                        868,
                        280,
                        188,
                        cn,
                        size=17,
                        color=MUTED,
                    )
                for j in range(5):
                    yy = 326 + j * 30
                    sg.rect(868, yy, 6, 6, fill=YELLOW)
                    sg.rect(884, yy + 2, 150 - (j % 3) * 18, 2, fill=HAIR)
                    sg.rect(884, yy + 11, 112 + (j % 2) * 20, 2, fill=HAIR)
                sg.rule(868, 512, 1056, 512, stroke=HAIR, width=1, dash=(3, 3))
                if front:
                    sg.text(
                        868,
                        524,
                        188,
                        "全文  /  FULL TEXT",
                        size=17,
                        font=MONO,
                        color=INK,
                        letter_spacing=0.6,
                    )

    with s.group("case-legend") as g:
        g.text(
            740,
            616,
            470,
            "Claude Code  ·  Docker  ·  MCP  ·  LangChain  ·  Maven",
            size=16,
            font=MONO,
            color=MUTED,
            letter_spacing=0.2,
        )

    footer(s, 5)
    s.save(PROJECT / "svg_output" / "05_full_text.svg")


if __name__ == "__main__":
    build()
