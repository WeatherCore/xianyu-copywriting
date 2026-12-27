from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "THE PIPELINE  /  工作流")
        g.text(
            M,
            94,
            1040,
            "从一份 PDF，到一条能上架的文案",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            1000,
            "6 个步骤，每一步都有可验证的输出。",
            size=21,
            color=MUTED,
        )

    steps = [
        ("file-text", "盘点", "单份 / 多份同系列"),
        ("eye", "读完", "已读页数 = 总页数"),
        ("search", "提取", "章节、名词、证据"),
        ("bolt", "生成", "冻结骨架 + 句式库"),
        ("list-check", "体检", "gate.py，出带即返工"),
        ("package", "交付", "写文件 + 对话贴全文"),
    ]
    centers = [160, 348, 536, 724, 912, 1100]
    with s.group("timeline") as g:
        g.rule(160, 330, 1100, 330, stroke=INK, width=2)
        for i, (icon, label, desc) in enumerate(steps):
            cx = centers[i]
            g.icon(f"tabler-outline/{icon}", cx - 17, 208, size=34, fill=INK)
            g.text(
                cx,
                250,
                170,
                f"{i + 1:02d}",
                size=44,
                font=DISPLAY,
                weight="bold",
                color=INK,
                align="center",
            )
            g.rect(cx - 7, 323, 14, 14, fill=YELLOW, stroke=INK, stroke_width=1.5)
            g.text(cx, 350, 170, label, size=22, weight="bold", color=INK, align="center")
            g.text(
                cx,
                386,
                170,
                desc,
                size=16,
                color=MUTED,
                align="center",
                leading=1.45,
            )

    with s.group("takeaway") as g:
        g.rect(72, 492, 1136, 74, fill=INK)
        g.text(
            96,
            508,
            1000,
            "输入是 PDF，输出是能直接上架的商品详情页。",
            size=28,
            weight="bold",
            color=YELLOW,
        )
        g.icon("tabler-outline/arrow-right", 1120, 514, size=32, fill=YELLOW)

    with s.group("note") as g:
        g.text(
            M,
            590,
            1040,
            "多份同系列 PDF 自动合并为一条商品，不额外询问。",
            size=18,
            color=MUTED,
        )

    footer(s, 10)
    s.save(PROJECT / "svg_output" / "10_workflow.svg")


if __name__ == "__main__":
    build()
