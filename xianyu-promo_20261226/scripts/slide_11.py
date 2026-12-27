from deck_common import *


def build():
    s = new_slide()

    with s.group("top") as g:
        kicker(g, "QUICK START  /  三步开始")
        g.text(
            M,
            94,
            1040,
            "三步，把它装进你的 Agent",
            size=44,
            weight="bold",
            color=INK,
            leading=1.15,
        )
        g.text(
            M,
            160,
            1000,
            "支持任何 Skill 机制的 AI Agent 宿主；DeepSeek Harness 已适配。",
            size=21,
            color=MUTED,
        )

    with s.group("steps") as g:
        g.text(M, 196, 70, "01", size=48, font=DISPLAY, weight="bold", color=INK, leading=1.0)
        g.text(150, 200, 480, "放入技能目录", size=24, weight="bold", color=INK)
        g.rect(150, 244, 500, 78, fill="#ECEEE6", stroke=HAIR, stroke_width=1)
        g.text(
            166,
            256,
            470,
            'Copy-Item -Recurse .\\xianyu-copywriting `\n  "$env:USERPROFILE\\.dsh\\skills\\"',
            size=16,
            font=MONO,
            color=INK,
            leading=1.65,
            preserve_space=True,
        )

        g.text(M, 340, 70, "02", size=48, font=DISPLAY, weight="bold", color=INK, leading=1.0)
        g.text(150, 344, 480, "说一句触发语", size=24, weight="bold", color=INK)
        g.text(
            150,
            388,
            500,
            "帮我挂闲鱼 / 写闲鱼文案 / 出摊文案",
            size=18,
            color=MUTED,
        )

        g.text(M, 452, 70, "03", size=48, font=DISPLAY, weight="bold", color=INK, leading=1.0)
        g.text(150, 456, 480, "丢进你的笔记 PDF", size=24, weight="bold", color=INK)
        g.text(
            150,
            500,
            500,
            "多份同系列直接一起丢，自动合并。",
            size=18,
            color=MUTED,
        )

        g.text(
            M,
            584,
            620,
            "Markdown Prompt  ·  Few-Shot 蒸馏  ·  机器自检门禁",
            size=16,
            font=MONO,
            color=MUTED,
            letter_spacing=0.4,
        )

    with s.group("output-card") as g:
        g.rect(772, 192, 448, 420, fill=YELLOW)
        g.rect(760, 180, 448, 420, fill=PAPER, stroke=INK, stroke_width=1.5)
        g.rect(760, 180, 448, 48, fill=INK)
        g.text(
            780,
            194,
            300,
            "OUTPUT  /  交付",
            size=16,
            font=MONO,
            color=YELLOW,
            letter_spacing=1.4,
        )
        g.text(
            1188,
            194,
            150,
            "示例输出",
            size=15,
            font=MONO,
            color=YELLOW,
            align="end",
        )
        g.text(
            780,
            250,
            400,
            "Docker-闲鱼文案.md",
            size=20,
            font=MONO,
            color=INK,
        )
        g.icon("tabler-outline/check", 780, 300, size=30, fill=GREEN)
        g.text(820, 300, 300, "自检摘要", size=18, weight="bold", color=INK)
        g.text(
            780,
            344,
            400,
            "骨架完整｜9模块｜关键词18｜\n3,120字｜已读42/42页",
            size=16,
            font=MONO,
            color=INK,
            leading=1.65,
        )
        g.rule(780, 432, 1188, 432, stroke=HAIR, width=1, dash=(4, 4))
        g.text(
            780,
            448,
            400,
            "文案全文写入工作空间；\n对话里同时贴全文，方便当场改。",
            size=16,
            color=MUTED,
            leading=1.55,
        )
        g.rect(780, 528, 126, 36, fill=INK)
        g.text(
            843,
            537,
            126,
            "MIT License",
            size=16,
            font=MONO,
            color=YELLOW,
            align="center",
        )

    with s.group("repo", href="https://github.com/WeatherCore/xianyu-copywriting") as g:
        g.icon("simple-icons/github", 760, 624, size=28, fill=INK)
        g.text(
            798,
            630,
            460,
            "github.com/WeatherCore/xianyu-copywriting",
            size=16,
            font=MONO,
            color=INK,
            letter_spacing=0.2,
        )

    footer(s, 11)
    s.save(PROJECT / "svg_output" / "11_quickstart.svg")


if __name__ == "__main__":
    build()
