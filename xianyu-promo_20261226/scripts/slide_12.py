from deck_common import *


REPO_URL = "https://github.com/WeatherCore/xianyu-copywriting"


def build():
    s = new_slide(role="closing", bg=YELLOW)

    tile = s.pattern("smGrid", fg=INK, bg="none", fg_opacity=0.055)
    with s.group("grid") as g:
        g.rect(0, 0, W, H, fill=(tile, 1.0))

    with s.group("top") as g:
        kicker(g, "OPEN SOURCE  /  MIT")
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
        g.text(
            M,
            136,
            800,
            "把你会的东西，\n写成别人愿意买的样子。",
            size=64,
            weight="bold",
            color=INK,
            leading=1.22,
        )

    with s.group("subline") as g:
        g.text(
            M,
            320,
            760,
            "xianyu-copywriting\n把自产学习笔记变成闲鱼商品文案的 AI Skill",
            size=22,
            color=INK,
            leading=1.55,
        )

    with s.group("cta", href=REPO_URL) as g:
        g.rect(72, 430, 420, 72, fill=INK)
        g.icon("simple-icons/github", 96, 450, size=32, fill=YELLOW)
        g.text(
            140,
            448,
            330,
            "去 GitHub 点个 Star",
            size=22,
            weight="bold",
            color=YELLOW,
        )

    with s.group("repo", href=REPO_URL) as g:
        g.text(
            M,
            530,
            560,
            "github.com/WeatherCore/xianyu-copywriting",
            size=17,
            font=MONO,
            color=INK,
            letter_spacing=0.2,
        )

    with s.group("license") as g:
        g.text(
            M,
            574,
            560,
            "MIT License  ·  可自由 Fork / 改 / 用",
            size=17,
            color=INK,
        )

    with s.group("fish-mark") as g:
        g.icon("tabler-outline/fish", 880, 210, size=260, fill=INK)
        g.rect(1020, 500, 140, 40, fill=INK)
        g.text(
            1090,
            510,
            140,
            "OPEN SOURCE",
            size=14,
            font=MONO,
            color=YELLOW,
            align="center",
            letter_spacing=0.8,
        )

    footer(s, 12, dark=True)
    s.save(PROJECT / "svg_output" / "12_closing.svg")


if __name__ == "__main__":
    build()
