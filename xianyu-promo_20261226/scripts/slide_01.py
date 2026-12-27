from deck_common import *


def build():
    s = new_slide(role="cover", bg=YELLOW)

    tile = s.pattern("smGrid", fg=INK, bg="none", fg_opacity=0.055)
    with s.group("grid") as g:
        g.rect(0, 0, W, H, fill=(tile, 1.0))

    with s.group("top") as g:
        kicker(g, "AI SKILL  /  2026")
        g.text(
            W - M,
            50,
            460,
            "xianyu-copywriting",
            size=22,
            font=SERIF,
            style="italic",
            color=INK,
            align="end",
        )

    with s.group("headline") as g:
        g.text(M, 126, 690, "把学习笔记", size=92, weight="bold", color=INK, leading=1.05)
        g.text(M, 224, 690, "写成会成交的", size=92, weight="bold", color=INK, leading=1.05)
        g.rect(M - 8, 328, 472, 120, fill=INK)
        g.text(M + 12, 338, 440, "商品文案", size=92, weight="bold", color=YELLOW, leading=1.05)

    with s.group("sub") as g:
        g.text(
            M,
            494,
            620,
            "从自产 PDF 到闲鱼商品详情页，\n一条文案撑起一个完整商品。",
            size=22,
            color=INK,
            leading=1.55,
        )
        g.text(
            M,
            572,
            620,
            "5 篇真实案例  ·  318 条黄金条目  ·  1 道机器门禁",
            size=18,
            font=MONO,
            color=INK,
            letter_spacing=0.6,
        )

    with s.group("divider") as g:
        g.rule(760, 88, 760, 632, stroke=INK, width=1.5)
        g.rect(754, 86, 12, 12, fill=INK)

    with s.group("listing") as g:
        g.rect(830, 120, 360, 470, fill=INK)
        g.rect(818, 108, 360, 470, fill=PAPER, stroke=INK, stroke_width=1.5)
        g.rect(818, 108, 360, 56, fill=INK)
        g.text(
            838,
            123,
            300,
            "XIANYU  /  LISTING",
            size=16,
            font=MONO,
            color=YELLOW,
            letter_spacing=1.4,
        )
        g.icon("tabler-outline/fish", 1120, 119, size=30, fill=YELLOW)

        title = "《Docker 从0到1\n保姆级全套实战笔记》"
        title_h = s.measure_text(title, 318, size=22, weight="bold", leading=1.35)["height"]
        g.text(838, 184, 318, title, size=22, weight="bold", color=INK, leading=1.35)

        subtitle = "容器虚拟化 / 镜像分层 / 数据卷"
        sub_h = s.measure_text(subtitle, 318, size=17, leading=1.4)["height"]
        g.text(838, 184 + title_h + 10, 318, subtitle, size=17, color=MUTED, leading=1.4)

        lines_top = 184 + title_h + 10 + sub_h + 28
        for i in range(6):
            y = lines_top + i * 34
            g.rect(838, y, 8, 8, fill=YELLOW)
            g.rect(858, y + 3, 228 - (i % 3) * 22, 2, fill=HAIR)
            g.rect(858, y + 12, 166 + (i % 2) * 30, 2, fill=HAIR)

        g.rule(838, 548, 1158, 548, stroke=INK, width=1, dash=(4, 4))
        g.text(
            838,
            560,
            318,
            "拍下后发完整版 PDF，秒发。",
            size=17,
            color=INK,
        )

        with g.subgroup("stamp", rotate=-6, pivot=(1048, 613)) as sg:
            sg.rect(960, 590, 176, 46, fill="none", stroke=GREEN, stroke_width=2)
            sg.text(
                1048,
                599,
                176,
                "GATE PASS",
                size=20,
                font=MONO,
                color=GREEN,
                weight="bold",
                align="center",
            )

    s.save(PROJECT / "svg_output" / "01_cover.svg")


if __name__ == "__main__":
    build()
