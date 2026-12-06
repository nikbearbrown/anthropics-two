"""scenes.py — Write It Down: CLAUDE.md (Film 6 of the Claude at Work series).
14 Manim scenes, M01–M14. House conventions: 16:9, safe-area coords
(±6.3 x, ±3.4 y), distinct non-text shapes per beat, every on-screen text
is read aloud in its beat. Paper background set in EVERY construct.
Text and lines/arrows are kept well apart (film 5 lesson: rung lines and
return arrows struck through labels when they shared a y)."""
from manim import *
import numpy as np
config.pixel_width = 1920
config.pixel_height = 1080
INK = "#111111"
PAPER = "#F7F3EA"
ACCENT = "#B8472F"
BLUE = "#2F6BB8"
GREEN = "#2E8B57"
GREY = "#8A8578"
CARD = "#FFFFFF"
GOLD = "#E8B93C"


def title_card(title, sub=None):
    plate = RoundedRectangle(corner_radius=0.25, width=11.5, height=2.6,
                             fill_color=CARD, fill_opacity=1,
                             stroke_color=INK, stroke_width=3)
    t = Text(title, font_size=54, color=INK).move_to(plate.get_center() + UP * 0.35)
    g = VGroup(plate, t)
    if sub is not None:
        s = Text(sub, font_size=34, color=GREY).next_to(t, DOWN, buff=0.3)
        g.add(s)
    return g


def bullet(pos, color=ACCENT, r=0.12):
    return Dot(point=[pos[0], pos[1], 0], radius=r, color=color)


def check_mark(pos, scale=1.0, color=GREEN):
    return VGroup(
        Line(ORIGIN, RIGHT * 0.5 + DOWN * 0.3, color=color, stroke_width=10),
        Line(RIGHT * 0.5 + DOWN * 0.3, RIGHT * 1.3 + UP * 0.4, color=color, stroke_width=10),
    ).scale(scale).move_to(pos)


class M01_Bidea(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        hook_card = RoundedRectangle(corner_radius=0.25, width=11.0, height=2.0,
                                     fill_color=CARD, fill_opacity=1,
                                     stroke_color=ACCENT, stroke_width=4).move_to([0, 2.0, 0])
        hook = Text("the file that remembers", font_size=56, color=ACCENT).move_to(hook_card.get_center())
        self.play(FadeIn(hook_card), Write(hook))
        fcard = RoundedRectangle(corner_radius=0.2, width=6.4, height=1.8,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=4).move_to([0, -0.9, 0])
        ft = Text("CLAUDE.md", font_size=48, color=INK).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        self.wait(1.2)


class M02_Bdefs(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Three terms", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        terms = [
            ("CLAUDE.md", ["plain text"], ACCENT),
            ("auto memory", ["learns from", "corrections"], BLUE),
            ("path-scoped rule", ["load only for", "matching files"], GREEN),
        ]
        xs = [-4.0, 0.0, 4.0]
        for i, (term, gloss, color) in enumerate(terms):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.7, height=2.6,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, -0.4, 0])
            dot = bullet([x - 1.45, 0.45, 0], color=color)
            t = Text(term, font_size=26, color=INK).move_to([x + 0.1, 0.45, 0])
            self.play(FadeIn(card), FadeIn(dot), Write(t))
            for j, gl in enumerate(gloss):
                g = Text(gl, font_size=19, color=GREY).move_to([x, -0.5 - j * 0.4, 0])
                self.play(Write(g))
        self.wait(1.2)


class M03_B01(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        sess = RoundedRectangle(corner_radius=0.2, width=8.4, height=2.0,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=GREY, stroke_width=4).move_to([0, 1.5, 0])
        st = Text("fresh context", font_size=44, color=GREY).move_to(sess.get_center())
        self.play(FadeIn(sess), Write(st))
        # arrow runs in the clear gap between the two cards (top card
        # bottom edge y=0.5, file card top edge y=-0.4)
        arrow = Arrow([0, 0.4, 0], [0, -0.3, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(arrow))
        fcard = RoundedRectangle(corner_radius=0.2, width=6.4, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=ACCENT, stroke_width=4).move_to([0, -1.2, 0])
        ft = Text("CLAUDE.md", font_size=44, color=INK).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        cap = Text("Claude reads them at the start of every session", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-5.9, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M04_B02(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            ("same mistake a second time", None),
            ("review catches something", None),
            ("same correction", "last session"),
            ("new teammate", "same context"),
        ]
        for i, (r1, r2) in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=ACCENT)
            t1 = Text(r1, font_size=30, color=INK).move_to([-4.9, y, 0])
            t1.shift(RIGHT * (t1.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t1))
            if r2 is not None:
                t2 = Text(r2, font_size=30, color=GREY).move_to([-4.9 + t1.width + 0.4, y, 0])
                t2.shift(RIGHT * (t2.width / 2 - 0.2))
                self.play(Write(t2))
        cap = Text("press the hash key", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.4, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M05_B03(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "build commands",
            "conventions",
            "project layout",
            "always-do rules",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=BLUE)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("move it to a skill", font_size=34, color=INK).move_to([-0.6, -2.4, 0])
        cdot = bullet([-3.9, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        chip = Circle(radius=0.65, color=GREEN, stroke_width=4,
                      fill_color=CARD, fill_opacity=1).move_to([5.0, -2.4, 0])
        it = Text("/init", font_size=30, color=GREEN).move_to(chip.get_center())
        self.play(FadeIn(chip), Write(it))
        self.wait(1.2)


class M06_B04(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Three places", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        cards = [
            ("project", "CLAUDE.md", ["shared with", "the team"], ACCENT),
            ("user", "home folder", ["every project"], BLUE),
            ("local", "CLAUDE.local.md", ["kept out of", "source control"], GREEN),
        ]
        xs = [-4.0, 0.0, 4.0]
        for i, (title, fname, gloss, color) in enumerate(cards):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.7, height=3.0,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, -0.5, 0])
            dot = bullet([x - 1.45, 0.55, 0], color=color)
            t = Text(title, font_size=28, color=INK).move_to([x + 0.1, 0.55, 0])
            self.play(FadeIn(card), FadeIn(dot), Write(t))
            f = Text(fname, font_size=20, color=INK).move_to([x, -0.15, 0])
            self.play(Write(f))
            for j, gl in enumerate(gloss):
                g = Text(gl, font_size=19, color=GREY).move_to([x, -0.85 - j * 0.4, 0])
                self.play(Write(g))
        self.wait(1.2)


class M07_B05(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        bar1 = RoundedRectangle(corner_radius=0.15, width=5.0, height=1.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([-3.3, 1.4, 0])
        b1t = Text("working directory", font_size=26, color=INK).move_to(bar1.get_center())
        self.play(FadeIn(bar1), Write(b1t))
        plus = Text("+", font_size=40, color=ACCENT).move_to([-3.3, 0.6, 0])
        self.play(Write(plus))
        bar2 = RoundedRectangle(corner_radius=0.15, width=5.0, height=1.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([-3.3, -0.2, 0])
        b2t = Text("directories above", font_size=26, color=INK).move_to(bar2.get_center())
        self.play(FadeIn(bar2), Write(b2t))
        sub = RoundedRectangle(corner_radius=0.2, width=5.0, height=2.8,
                               fill_color=CARD, fill_opacity=1,
                               stroke_color=GREEN, stroke_width=4).move_to([3.3, 0.6, 0])
        st = Text("subdirectory", font_size=30, color=INK).move_to([3.3, 1.3, 0])
        sg = Text("loads when Claude works", font_size=22, color=GREY).move_to([3.3, 0.4, 0])
        self.play(FadeIn(sub), Write(st), Write(sg))
        cap = Text("nothing overrides", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.3, -2.4, 0], color=GREEN)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M08_B06(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        card = RoundedRectangle(corner_radius=0.25, width=7.0, height=3.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([0, 0.8, 0])
        big = Text("200", font_size=64, color=ACCENT).move_to([0, 1.6, 0])
        self.play(FadeIn(card), Write(big))
        g1 = Text("lines per file", font_size=30, color=INK).move_to([0, 0.5, 0])
        self.play(Write(g1))
        cap = Text("reduce adherence", font_size=34, color=INK).move_to([0, -1.8, 0])
        cdot = bullet([-3.2, -1.8, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        sub1 = Text("keep it concise", font_size=30, color=GREY).move_to([0, -2.5, 0])
        self.play(Write(sub1))
        sub2 = Text("never put secrets in it", font_size=30, color=GREY).move_to([0, -3.1, 0])
        self.play(Write(sub2))
        self.wait(1.2)


class M09_B07(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        div = Line([0.5, 2.5, 0], [0.5, -1.2, 0], color=GREY, stroke_width=4)
        self.play(Create(div))
        pairs = [
            ("two-space indentation", "format code properly"),
            ("run npm test", "test your changes"),
            ("src/api/handlers", "keep files organized"),
        ]
        for i, (concrete, vague) in enumerate(pairs):
            y = 1.9 - i * 1.2
            d = bullet([-5.9, y, 0], color=ACCENT)
            ct = Text(concrete, font_size=26, color=INK).move_to([-5.2, y, 0])
            ct.shift(RIGHT * (ct.width / 2 - 0.2))
            vt = Text(vague, font_size=26, color=GREY).move_to([1.2, y, 0])
            vt.shift(RIGHT * (vt.width / 2 - 0.2))
            self.play(FadeIn(d), Write(ct), Write(vt))
        cap = Text("concrete beats vague", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.6, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M10_B08(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.4, height=2.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([-3.2, 1.2, 0])
        lt = Text("do it this way", font_size=30, color=INK).move_to(left.get_center())
        self.play(FadeIn(left), Write(lt))
        vs = Text("vs", font_size=32, color=GREY).move_to([0, 1.2, 0])
        self.play(Write(vs))
        right = RoundedRectangle(corner_radius=0.2, width=5.4, height=2.2,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=BLUE, stroke_width=4).move_to([3.2, 1.2, 0])
        rt = Text("do it that way", font_size=30, color=INK).move_to(right.get_center())
        self.play(FadeIn(right), Write(rt))
        cap = Text("Claude may pick one arbitrarily", font_size=30, color=INK).move_to([0, -1.6, 0])
        cdot = bullet([-4.6, -1.6, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        sub = Text("review your CLAUDE.md files", font_size=28, color=GREY).move_to([0, -2.4, 0])
        self.play(Write(sub))
        self.wait(1.2)


class M11_B09(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.0,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([-3.2, 0.9, 0])
        lh = Text("context", font_size=34, color=INK).move_to([-3.2, 1.7, 0])
        lg = Text("isn't enforced", font_size=28, color=GREY).move_to([-3.2, 0.9, 0])
        self.play(FadeIn(left), Write(lh), Write(lg))
        right = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.0,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([3.2, 0.9, 0])
        rh = Text("PreToolUse hook", font_size=28, color=INK).move_to([3.2, 1.7, 0])
        r1 = Text("to block an action", font_size=26, color=GREY).move_to([3.2, 0.9, 0])
        self.play(FadeIn(right), Write(rh), Write(r1))
        cap = Text("still Claude's call", font_size=34, color=INK).move_to([0, -2.2, 0])
        cdot = bullet([-3.2, -2.2, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M12_B10(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        cards = [
            ("user", ["role and working", "preferences"], ACCENT),
            ("feedback", ["your corrections"], BLUE),
            ("project", ["work and decisions"], GREEN),
            ("reference", ["where to find", "information"], INK),
        ]
        xs = [-4.7, -1.6, 1.6, 4.7]
        for i, (term, gloss, color) in enumerate(cards):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.0, height=2.8,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, 0.7, 0])
            t = Text(term, font_size=24, color=INK).move_to([x, 1.5, 0])
            self.play(FadeIn(card), Write(t))
            for j, gl in enumerate(gloss):
                g = Text(gl, font_size=18, color=GREY).move_to([x, 0.6 - j * 0.35, 0])
                self.play(Write(g))
        cap = Text("on this machine only", font_size=32, color=INK).move_to([0, -1.7, 0])
        cdot = bullet([-3.4, -1.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        sub = Text("MEMORY.md loads at the start", font_size=30, color=GREY).move_to([0, -2.5, 0])
        self.play(Write(sub))
        self.wait(1.2)


class M13_B11(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Ten films", font_size=48, color=INK).to_edge(UP, buff=0.7)
        self.play(Write(head))
        dots = []
        for i in range(10):
            x = -5.4 + i * 1.2
            color = ACCENT if i == 5 else GREY
            d = Dot(point=[x, 0.6, 0], radius=0.3, color=color)
            dots.append(d)
            self.play(FadeIn(d))
        six = Text("6", font_size=30, color=CARD).move_to(dots[5].get_center())
        self.play(Write(six))
        pay = Text("the command that runs it", font_size=32, color=INK).move_to([0, -1.0, 0])
        pdot = bullet([-4.3, -1.0, 0], color=ACCENT)
        self.play(FadeIn(pdot), Write(pay))
        nxt = Text("Next:", font_size=34, color=ACCENT).move_to([-4.2, -1.9, 0])
        nxt2 = Text("A Year of Claude Code", font_size=34, color=INK).move_to([-1.2, -1.9, 0])
        nxt2.shift(RIGHT * (nxt2.width / 2 - 0.2))
        ndot = bullet([-5.0, -1.9, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(nxt), Write(nxt2))
        self.wait(1.2)


class M14_BvdtHtfOut(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # --- recap: four lines ---
        plate = RoundedRectangle(corner_radius=0.25, width=12.2, height=6.2,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=3).move_to(ORIGIN)
        self.play(FadeIn(plate))
        recap_lines = [
            "every session starts fresh",
            "write it concrete",
            "keep it short, keep it consistent",
            "context, not enforcement",
        ]
        recap_mobs = []
        for i, ln in enumerate(recap_lines):
            y = 1.9 - i * 1.15
            d = bullet([-5.5, y, 0])
            t = Text(ln, font_size=28, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            recap_mobs.extend([d, t])
            self.play(FadeIn(d), Write(t))
        # --- your turn ---
        self.play(*[FadeOut(m) for m in recap_mobs], FadeOut(plate))
        yt_card = RoundedRectangle(corner_radius=0.25, width=11.6, height=4.6,
                                   fill_color=CARD, fill_opacity=1,
                                   stroke_color=ACCENT, stroke_width=4).move_to(ORIGIN)
        yt_head = Text("Your turn.", font_size=48, color=ACCENT).move_to([0, 1.5, 0])
        self.play(FadeIn(yt_card), Write(yt_head))
        step_mobs = []
        cm1 = check_mark([-5.0, 0.5, 0], scale=0.8)
        s1 = Text("Open CLAUDE.md.", font_size=30, color=INK).move_to([-4.2, 0.5, 0])
        s1.shift(RIGHT * (s1.width / 2 - 0.2))
        step_mobs.extend([cm1, s1])
        self.play(Create(cm1[0]), Create(cm1[1]), Write(s1))
        cm2 = check_mark([-5.0, -0.3, 0], scale=0.8)
        s2 = Text("the command that runs your check.", font_size=28, color=INK).move_to([-4.2, -0.3, 0])
        s2.shift(RIGHT * (s2.width / 2 - 0.2))
        step_mobs.extend([cm2, s2])
        self.play(Create(cm2[0]), Create(cm2[1]), Write(s2))
        cm3 = check_mark([-5.0, -1.1, 0], scale=0.8)
        s3 = Text("Delete one line Claude could find.", font_size=28, color=INK).move_to([-4.2, -1.1, 0])
        s3.shift(RIGHT * (s3.width / 2 - 0.2))
        step_mobs.extend([cm3, s3])
        self.play(Create(cm3[0]), Create(cm3[1]), Write(s3))
        # --- outro ---
        self.play(*[FadeOut(m) for m in step_mobs], FadeOut(yt_card), FadeOut(yt_head))
        out = title_card("Write It Down: CLAUDE.md", "@NikBearBrown")
        self.play(FadeIn(out[0]), Write(out[1]), Write(out[2]))
        nxt = Text("Next:", font_size=36, color=GREY).move_to([-4.2, -2.6, 0])
        nxt2 = Text("A Year of Claude Code", font_size=36, color=GREY).move_to([-1.2, -2.6, 0])
        nxt2.shift(RIGHT * (nxt2.width / 2 - 0.2))
        ndot = bullet([-5.0, -2.6, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(nxt), Write(nxt2))
        self.wait(1.2)
