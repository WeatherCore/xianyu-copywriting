from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "THE STANDARD  /  黄金基准")
        g.text(
            M,
            94,
            1060,
            "好文案不是感觉，是 5 篇真实案例的分布",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            158,
            920,
            "从五篇市场验证过的文案里，蒸馏出密度、语气与结构。",
            size=21,
            color=MUTED,
        )

    with s.group("big-stats") as g:
        g.text(M, 206, 470, "318", size=166, font=DISPLAY, weight="bold", color=INK, leading=1.0, letter_spacing=-2)
        g.rect(M, 386, 392, 12, fill=YELLOW)
        g.text(M, 420, 440, "条可扫描条目 / 5 篇真实案例", size=18, color=INK)

        g.text(M, 468, 300, "0", size=84, font=DISPLAY, weight="bold", color=GREEN, leading=1.0)
        g.icon("tabler-outline/check", M + 70, 490, size=34, fill=GREEN)
        g.text(
            M,
            580,
            460,
            "方法签名串 · XML 标签 · 直角引号",
            size=18,
            color=INK,
        )

    cases = [
        ("01", "Claude Code", "从0到1全攻略", "11 模块 / 63 条"),
        ("02", "Docker", "从0到1保姆级实战", "10 模块 / 64 条"),
        ("03", "MCP", "基础 + 进阶全套", "9 模块 / 60 条"),
        ("04", "LangChain", "1.0 框架入门实战", "11 模块 / 62 条"),
        ("05", "Maven", "韩顺平全套实战", "11 模块 / 47 条"),
    ]
    with s.group("case-ledger") as g:
        g.rule(560, 190, 560, 566, stroke=HAIR, width=1)
        y = 190
        for number, name, cn, stats in cases:
            g.text(596, y + 10, 34, number, size=14, font=MONO, color=MUTED)
            g.rect(632, y + 14, 8, 8, fill=YELLOW)
            g.text(654, y + 2, 360, name, size=27, font=SERIF, weight="bold", color=INK)
            g.text(654, y + 38, 360, cn, size=17, color=MUTED)
            g.text(
                W - M,
                y + 12,
                170,
                stats,
                size=17,
                font=MONO,
                color=INK,
                align="end",
            )
            g.rule(596, y + 68, W - M, y + 68, stroke=HAIR, width=1)
            y += 76

    with s.group("note") as g:
        g.text(
            M,
            620,
            1060,
            "阈值全部来自这五篇的实测分布，不是拍脑袋。",
            size=18,
            color=MUTED,
        )

    footer(s, 4)
    s.save(PROJECT / "svg_output" / "04_standard.svg")


if __name__ == "__main__":
    build()
