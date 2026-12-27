from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "MECHANISM 04  /  05")
        g.text(
            M,
            94,
            1040,
            "最后一道关，不靠感觉",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            1000,
            "gate.py 对照五案例实测分布，出带即返工。",
            size=21,
            color=MUTED,
        )

    with s.group("terminal") as g:
        g.rect(72, 196, 650, 330, fill=CODE_BG)
        g.rect(72, 196, 650, 5, fill=YELLOW)
        g.text(
            92,
            214,
            560,
            "gate.py  /  MACHINE CHECK",
            size=14,
            font=MONO,
            color=YELLOW,
            letter_spacing=1.4,
        )
        g.text(
            92,
            258,
            600,
            "$ python scripts/gate.py 1.txt",
            size=16,
            font=MONO,
            color=YELLOW,
        )
        g.text(
            92,
            298,
            600,
            "骨架  ✓ 8 段完整   关键词 17\n"
            "噪音  方法签名 0   XML 0   「」 0\n"
            "手感  单条均 29.8   英文 28.6%   箭头 5\n"
            "体量  全文 2937 字   模块 11   子弹 63",
            size=17,
            font=MONO,
            color="#E8EBE3",
            leading=1.65,
        )
        g.rule(92, 430, 702, 430, stroke="#3A3D36", width=1)
        g.icon("tabler-outline/check", 92, 452, size=30, fill="#7BD88F")
        g.text(
            134,
            450,
            500,
            "硬信号全部正常",
            size=22,
            weight="bold",
            color="#7BD88F",
        )
        g.text(
            92,
            496,
            600,
            "退出码 0 = 通过  /  1 = 返工",
            size=15,
            font=MONO,
            color="#A8ADA3",
        )

    with s.group("zeros") as g:
        rows = [
            ("方法签名串", "不在正文写方法调用"),
            ("XML 标签", "不罗列 XML 结构"),
            ("直角引号", "不拿「」当标点"),
        ]
        y = 208
        for label, desc in rows:
            g.text(790, y, 120, "0", size=84, font=DISPLAY, weight="bold", color=GREEN, leading=1.0)
            g.text(880, y + 6, 320, label, size=22, weight="bold", color=INK)
            g.text(880, y + 38, 320, desc, size=17, color=MUTED)
            g.rule(880, y + 72, W - M, y + 72, stroke=HAIR, width=1)
            y += 88

        g.text(790, 500, 420, "硬信号出带 = 返工", size=22, weight="bold", color=RED)
        g.text(790, 536, 420, "体量项只提醒，不强卡。", size=17, color=MUTED)

    footer(s, 8)
    s.save(PROJECT / "svg_output" / "08_gate.svg")


if __name__ == "__main__":
    build()
