from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "MECHANISM 05  /  05", color=RED)
        g.text(
            M,
            94,
            1040,
            "先划红线，再谈转化",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            1000,
            "合规不是免责声明，是文案的一部分。",
            size=21,
            color=MUTED,
        )

    with s.group("stamp") as g:
        g.rect(80, 230, 460, 180, fill="none", stroke=RED, stroke_width=4)
        g.rect(94, 244, 432, 152, fill="none", stroke=RED, stroke_width=1.5)
        g.text(
            310,
            288,
            460,
            "重要声明！！！",
            size=46,
            weight="bold",
            color=RED,
            align="center",
        )
        g.text(
            310,
            356,
            460,
            "COMPLIANCE  /  合规红线",
            size=14,
            font=MONO,
            color=RED,
            align="center",
            letter_spacing=1.5,
        )

    with s.group("left-note") as g:
        g.text(
            80,
            450,
            480,
            "只服务于自产学习资料的合规变现。",
            size=22,
            color=INK,
        )
        g.text(
            80,
            500,
            480,
            "拒绝盗版、拒绝代写、拒绝编造。",
            size=18,
            color=MUTED,
        )

    with s.group("red-lines") as g:
        rows = [
            ("盗版转卖", "他人付费网课、题库、电子书扫描件"),
            ("代写代做", "代写作业、代做项目"),
            ("虚假背书", "查无依据的状元整理、985 学霸"),
        ]
        y = 210
        for label, desc in rows:
            g.icon("tabler-outline/ban", 640, y + 2, size=38, fill=RED)
            g.text(692, y, 500, label, size=24, weight="bold", color=INK)
            g.text(692, y + 36, 500, desc, size=18, color=MUTED, leading=1.45)
            g.rule(640, y + 82, W - M, y + 82, stroke=HAIR, width=1)
            y += 96

    with s.group("category-note") as g:
        g.text(
            640,
            514,
            568,
            "声明段按品类定制：Docker 禁搭建非法服务，\nNmap 禁未授权扫描，LangChain 禁违规 AI 应用。",
            size=17,
            color=INK,
            leading=1.55,
        )

    footer(s, 9)
    s.save(PROJECT / "svg_output" / "09_compliance.svg")


if __name__ == "__main__":
    build()
