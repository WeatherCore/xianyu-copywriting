from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "THE SHIFT  /  为什么需要它")
        g.text(M, 94, 760, "文案不是作文。", size=62, weight="bold", color=INK, leading=1.08)
        g.text(
            M,
            176,
            760,
            "它是一条完整的商品详情页。",
            size=38,
            weight="bold",
            color=INK,
            leading=1.2,
        )
        g.text(
            M,
            250,
            620,
            "闲鱼买家不会读你的学习过程。他们只想知道：这份笔记讲什么、值不值、能不能直接上手。",
            size=21,
            color=MUTED,
            leading=1.6,
        )

    rows = [
        ("01", "读得全", "已读页数 = 总页数；\n读不动就转视觉阅读。"),
        ("02", "写得像", "五篇全文做范本，\n冻结骨架锁住结构。"),
        ("03", "卖得动", "编号模块、关键词矩阵、\n完整交付行。"),
    ]
    with s.group("promises") as g:
        y = 150
        for number, label, desc in rows:
            g.text(
                W - M - 420,
                y,
                100,
                number,
                size=64,
                font=DISPLAY,
                weight="bold",
                color=INK,
                leading=1.0,
            )
            g.rect(W - M - 420, y + 72, 64, 6, fill=YELLOW)
            g.text(
                W - M - 320,
                y + 4,
                300,
                label,
                size=28,
                weight="bold",
                color=INK,
                leading=1.2,
            )
            g.text(
                W - M - 320,
                y + 48,
                300,
                desc,
                size=18,
                color=MUTED,
                leading=1.5,
            )
            g.rule(W - M - 420, y + 122, W - M, y + 122, stroke=HAIR, width=1)
            y += 150

    with s.group("pull-quote") as g:
        g.rect(M, 500, 5, 58, fill=YELLOW)
        g.text(
            M + 26,
            498,
            560,
            "不生成万能模板文案，\n只复刻经过市场验证的黄金案例。",
            size=25,
            weight="bold",
            color=INK,
            leading=1.42,
        )
        g.text(
            M + 26,
            620,
            560,
            "— README  /  xianyu-copywriting",
            size=13,
            font=MONO,
            color=MUTED,
            letter_spacing=0.8,
        )

    footer(s, 2)
    s.save(PROJECT / "svg_output" / "02_the_shift.svg")


if __name__ == "__main__":
    build()
