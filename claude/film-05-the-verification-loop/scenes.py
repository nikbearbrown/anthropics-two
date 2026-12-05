"""scenes.py — The Verification Loop: Check, Don't Trust (Film 5 of the Claude at Work series).
14 Manim scenes, M01–M14. House conventions: 16:9, safe-area coords
(±6.3 x, ±3.4 y), distinct non-text shapes per beat, every on-screen text
is read aloud in its beat. Paper background set in EVERY construct."""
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


def lock_mark(pos, scale=1.0, color=INK):
    body = RoundedRectangle(corner_radius=0.08, width=0.55, height=0.45,
                            fill_color=color, fill_opacity=1,
                            stroke_color=color, stroke_width=2)
    shackle = Arc(radius=0.22, start_angle=0, angle=PI, color=color, stroke_width=6)
    g = VGroup(shackle, body)
    shackle.next_to(body, UP, buff=-0.05)
    return g.scale(scale).move_to(pos)


class M01_Bidea(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        hook_card = RoundedRectangle(corner_radius=0.25, width=11.0, height=2.0,
                                     fill_color=CARD, fill_opacity=1,
                                     stroke_color=ACCENT, stroke_width=4).move_to([0, 2.0, 0])
        hook = Text("checked, not trusted", font_size=56, color=ACCENT).move_to(hook_card.get_center())
        self.play(FadeIn(hook_card), Write(hook))
        code = RoundedRectangle(corner_radius=0.2, width=4.6, height=1.8,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([-3.4, -0.6, 0])
        ct = Text("code", font_size=36, color=INK).move_to(code.get_center())
        self.play(FadeIn(code), Write(ct))
        arrow = Arrow([-1.1, -0.6, 0], [1.1, -0.6, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(arrow))
        chk = RoundedRectangle(corner_radius=0.2, width=4.6, height=1.8,
                               fill_color=CARD, fill_opacity=1,
                               stroke_color=GREEN, stroke_width=4).move_to([3.4, -0.6, 0])
        pt = Text("PASS", font_size=40, color=GREEN).move_to(chk.get_center())
        self.play(FadeIn(chk), Write(pt))
        self.wait(1.2)


class M02_Bdefs(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Three terms", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        terms = [
            ("check", ["comes back", "pass or fail"], ACCENT),
            ("the loop", ["change, run", "read, fix", "run again"], BLUE),
            ("the evidence", ["the command", "and its output"], GREEN),
        ]
        xs = [-4.0, 0.0, 4.0]
        for i, (term, gloss, color) in enumerate(terms):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.7, height=2.6,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, -0.4, 0])
            dot = bullet([x - 1.45, 0.45, 0], color=color)
            t = Text(term, font_size=28, color=INK).move_to([x + 0.1, 0.45, 0])
            self.play(FadeIn(card), FadeIn(dot), Write(t))
            for j, gl in enumerate(gloss):
                g = Text(gl, font_size=19, color=GREY).move_to([x, -0.5 - j * 0.4, 0])
                self.play(Write(g))
        self.wait(1.2)


class M03_B01(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        code = RoundedRectangle(corner_radius=0.2, width=8.4, height=2.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([0, 1.2, 0])
        ct = Text("looks done", font_size=44, color=INK).move_to(code.get_center())
        self.play(FadeIn(code), Write(ct))
        q = Text("?", font_size=90, color=ACCENT).move_to([5.2, 1.2, 0])
        self.play(Write(q))
        cap = Text("Claude stops when the work looks done", font_size=32, color=INK).move_to([0, -1.6, 0])
        cdot = bullet([-5.6, -1.6, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        sub = Text("It might not be.", font_size=30, color=GREY).move_to([0, -2.4, 0])
        self.play(Write(sub))
        self.wait(1.2)


class M04_B02(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        card = RoundedRectangle(corner_radius=0.2, width=9.6, height=1.8,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([0, 1.6, 0])
        ct = Text("you become the test suite", font_size=38, color=INK).move_to(card.get_center())
        self.play(FadeIn(card), Write(ct))
        for i in range(4):
            bar = RoundedRectangle(corner_radius=0.1, width=2.0, height=0.5,
                                   fill_color="#E4E1D8", fill_opacity=1,
                                   stroke_color=GREY, stroke_width=2).move_to([-4.2 + i * 2.8, -0.4, 0])
            self.play(FadeIn(bar))
        cap = Text("every mistake sits there", font_size=34, color=INK).move_to([0, -2.0, 0])
        cdot = bullet([-3.6, -2.0, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M05_B03(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        nodes = ["change", "run", "read", "fix", "run"]
        xs = [-5.0, -2.5, 0.0, 2.5, 5.0]
        centers = []
        for i, (lab, x) in enumerate(zip(nodes, xs)):
            c = Circle(radius=0.85, color=ACCENT if i == 0 else BLUE,
                       stroke_width=4, fill_color=CARD, fill_opacity=1).move_to([x, 0.8, 0])
            t = Text(lab, font_size=26, color=INK).move_to(c.get_center())
            centers.append(c.get_center())
            self.play(FadeIn(c), Write(t))
            if i > 0:
                a = Arrow(centers[i - 1] + RIGHT * 0.9, centers[i] + LEFT * 0.9,
                          color=GREY, stroke_width=6)
                self.play(GrowArrow(a))
        # return arrow: shallow arc (TAU/4, short chord) so it dips only
        # to ~y=-1.8 and stays clear of the caption at y=-2.4 — the
        # first version's TAU/3 arc struck through the caption text
        back = CurvedArrow(centers[-1] + DOWN * 0.9 + LEFT * 0.9, centers[0] + DOWN * 0.9 + RIGHT * 0.9,
                           angle=-TAU / 4, color=GREEN, stroke_width=6)
        self.play(Create(back))
        cap = Text("Claude closes the loop itself", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-4.2, -2.4, 0], color=GREEN)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M06_B04(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            ("test file", None),
            ("exit code", None),
            ("linter", None),
            ("a script", "that diffs"),
            ("screenshot", None),
        ]
        for i, (r1, r2) in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.2, y, 0], color=BLUE)
            t1 = Text(r1, font_size=30, color=INK).move_to([-4.5, y, 0])
            t1.shift(RIGHT * (t1.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t1))
            if r2 is not None:
                t2 = Text(r2, font_size=30, color=INK).move_to([-4.5 + t1.width + 0.4, y, 0])
                t2.shift(RIGHT * (t2.width / 2 - 0.2))
                self.play(Write(t2))
        cap = Text("the command that runs it", font_size=34, color=INK).move_to([0, -2.5, 0])
        cdot = bullet([-3.9, -2.5, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M07_B05(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.4,
                                fill_color="#E4E1D8", fill_opacity=1,
                                stroke_color=GREY, stroke_width=3).move_to([-3.2, 0.7, 0])
        lh = Text("the claim", font_size=32, color=GREY).move_to([-3.2, 1.7, 0])
        lg = Text("all tests pass", font_size=28, color=GREY).move_to([-3.2, 0.9, 0])
        self.play(FadeIn(left), Write(lh), Write(lg))
        right = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.4,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([3.2, 0.7, 0])
        rh = Text("the evidence", font_size=32, color=INK).move_to([3.2, 1.7, 0])
        r1 = Text("the command", font_size=28, color=INK).move_to([3.2, 1.0, 0])
        r2 = Text("and its output", font_size=28, color=INK).move_to([3.2, 0.4, 0])
        self.play(FadeIn(right), Write(rh), Write(r1), Write(r2))
        cap = Text("ask for evidence", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-2.9, -2.4, 0], color=GREEN)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M08_B06(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rungs = [
            ("prompt", "Claude decides", ACCENT),
            ("goal", "a separate model checks", BLUE),
            ("Stop hook", "the harness enforces", GREEN),
            ("code review", "a fresh subagent", INK),
        ]
        for i, (r, gloss, color) in enumerate(rungs):
            y = 2.3 - i * 1.15
            rail_l = Line([-5.6, 2.6, 0], [-5.6, -2.4, 0], color=GREY, stroke_width=4)
            rail_r = Line([5.6, 2.6, 0], [5.6, -2.4, 0], color=GREY, stroke_width=4)
            if i == 0:
                self.play(Create(rail_l), Create(rail_r))
            # rung line at y; label above it and gloss below it, so the
            # line never strikes through the text (caught on frame QC)
            bar = Line([-5.6, y, 0], [5.6, y, 0], color=color, stroke_width=6)
            t = Text(r, font_size=30, color=INK).move_to([-4.6, y + 0.34, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            g = Text(gloss, font_size=26, color=GREY).move_to([1.6, y - 0.34, 0])
            g.shift(RIGHT * (g.width / 2 - 0.2))
            self.play(Create(bar), Write(t), Write(g))
        cap = Text("four rungs", font_size=34, color=INK).move_to([0, -2.9, 0])
        cdot = bullet([-1.6, -2.9, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M09_B07(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        card = RoundedRectangle(corner_radius=0.2, width=6.4, height=2.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([-2.2, 1.2, 0])
        ct = Text("Stop hook", font_size=40, color=INK).move_to(card.get_center())
        self.play(FadeIn(card), Write(ct))
        chip = Circle(radius=0.9, color=ACCENT, stroke_width=4,
                      fill_color=CARD, fill_opacity=1).move_to([3.6, 1.2, 0])
        two = Text("2", font_size=56, color=ACCENT).move_to(chip.get_center())
        self.play(FadeIn(chip), Write(two))
        lab = Text("exit code", font_size=28, color=GREY).move_to([3.6, 0.0, 0])
        self.play(Write(lab))
        back = CurvedArrow([1.4, -0.6, 0], [-4.6, -0.6, 0], angle=-TAU / 4,
                           color=GREEN, stroke_width=6)
        self.play(Create(back))
        cap = Text("eight blocked stops in a row", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-4.3, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M10_B08(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.4,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=BLUE, stroke_width=4).move_to([-3.2, 0.7, 0])
        lt = Text("fresh subagent", font_size=30, color=INK).move_to([-3.2, 1.7, 0])
        l1 = Text("isn't swayed by", font_size=26, color=GREY).move_to([-3.2, 0.9, 0])
        l2 = Text("the reasoning", font_size=26, color=GREY).move_to([-3.2, 0.3, 0])
        self.play(FadeIn(left), Write(lt), Write(l1), Write(l2))
        right = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.4,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([3.2, 0.7, 0])
        rt = Text("the rules", font_size=30, color=INK).move_to([3.2, 1.7, 0])
        r1 = Text("come from", font_size=26, color=GREY).move_to([3.2, 0.9, 0])
        r2 = Text("the base branch", font_size=26, color=GREY).move_to([3.2, 0.3, 0])
        self.play(FadeIn(right), Write(rt), Write(r1), Write(r2))
        cap = Text("never from the pull request's changes", font_size=30, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-5.5, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M11_B09(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        card = RoundedRectangle(corner_radius=0.25, width=9.0, height=4.4,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([0, 0.3, 0])
        big = Text("90%", font_size=56, color=ACCENT).move_to([0, 1.5, 0])
        self.play(FadeIn(card), Write(big))
        g1 = Text("written and reviewed by Claude", font_size=28, color=INK).move_to([0, 0.4, 0])
        self.play(Write(g1))
        cap = Text("verify skill", font_size=34, color=INK).move_to([0, -2.2, 0])
        cdot = bullet([-2.2, -2.2, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        sub = Text("end to end", font_size=30, color=GREY).move_to([0, -2.9, 0])
        self.play(Write(sub))
        self.wait(1.2)


class M12_B10(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        cards = [
            ("end-to-end", "hard to fool", ACCENT),
            ("property", "thousands of inputs", BLUE),
            ("differential", "same inputs", GREEN),
        ]
        xs = [-4.2, 0.0, 4.2]
        for i, (term, gloss, color) in enumerate(cards):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.9, height=2.8,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, 0.4, 0])
            t = Text(term, font_size=28, color=INK).move_to([x, 1.0, 0])
            g = Text(gloss, font_size=20, color=GREY).move_to([x, 0.2, 0])
            self.play(FadeIn(card), Write(t), Write(g))
        cap = Text("three tests are worth investing in", font_size=32, color=INK).move_to([0, -2.2, 0])
        cdot = bullet([-5.2, -2.2, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M13_B11(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Ten films", font_size=48, color=INK).to_edge(UP, buff=0.7)
        self.play(Write(head))
        dots = []
        for i in range(10):
            x = -5.4 + i * 1.2
            color = ACCENT if i == 4 else GREY
            d = Dot(point=[x, 0.6, 0], radius=0.3, color=color)
            dots.append(d)
            self.play(FadeIn(d))
        five = Text("5", font_size=30, color=CARD).move_to(dots[4].get_center())
        self.play(Write(five))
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
            "looks done is not done",
            "a check comes back pass or fail",
            "evidence, not the claim",
            "the loop decides how much you can hand off",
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
        s1a = Text("Pick one repo.", font_size=30, color=INK).move_to([-4.2, 0.5, 0])
        s1a.shift(RIGHT * (s1a.width / 2 - 0.2))
        s1b = Text("Put the test command in CLAUDE.md.", font_size=30, color=INK).move_to([-4.2, -0.1, 0])
        s1b.shift(RIGHT * (s1b.width / 2 - 0.2))
        step_mobs.extend([cm1, s1a, s1b])
        self.play(Create(cm1[0]), Create(cm1[1]), Write(s1a), Write(s1b))
        cm2 = check_mark([-5.0, -1.1, 0], scale=0.8)
        s2a = Text("Ask Claude to run it", font_size=28, color=INK).move_to([-4.2, -1.1, 0])
        s2a.shift(RIGHT * (s2a.width / 2 - 0.2))
        s2b = Text("and show you the output.", font_size=28, color=INK).move_to([-4.2, -1.7, 0])
        s2b.shift(RIGHT * (s2b.width / 2 - 0.2))
        step_mobs.extend([cm2, s2a, s2b])
        self.play(Create(cm2[0]), Create(cm2[1]), Write(s2a), Write(s2b))
        # --- outro ---
        self.play(*[FadeOut(m) for m in step_mobs], FadeOut(yt_card), FadeOut(yt_head))
        out = title_card("The Verification Loop", "@NikBearBrown")
        self.play(FadeIn(out[0]), Write(out[1]), Write(out[2]))
        nxt = Text("Next:", font_size=36, color=GREY).move_to([-4.2, -2.6, 0])
        nxt2 = Text("A Year of Claude Code", font_size=36, color=GREY).move_to([-1.2, -2.6, 0])
        nxt2.shift(RIGHT * (nxt2.width / 2 - 0.2))
        ndot = bullet([-5.0, -2.6, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(nxt), Write(nxt2))
        self.wait(1.2)
