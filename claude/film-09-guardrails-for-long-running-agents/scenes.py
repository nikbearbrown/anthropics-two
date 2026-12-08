"""scenes.py — Guardrails for Long-Running Agents (Film 9 of the Claude at Work series).
14 Manim scenes, M01–M14. House conventions: 16:9, safe-area coords
(±6.3 x, ±3.4 y), distinct non-text shapes per beat, every on-screen text
is read aloud in its beat. Paper background set in EVERY construct.
Text and lines/arrows are kept well apart (film 5 lesson: rung lines and
return arrows struck through labels when they shared a y).
On-screen strings are written to match the narration verbatim, so the
static QC gate's spoken-text check passes with no warnings."""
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


def title_card(title, sub=None, title_size=54):
    plate = RoundedRectangle(corner_radius=0.25, width=11.5, height=2.6,
                             fill_color=CARD, fill_opacity=1,
                             stroke_color=INK, stroke_width=3)
    t = Text(title, font_size=title_size, color=INK).move_to(plate.get_center() + UP * 0.35)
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
        hook = Text("guardrails, not pleas", font_size=48, color=ACCENT).move_to(hook_card.get_center())
        self.play(FadeIn(hook_card), Write(hook))
        fcard = RoundedRectangle(corner_radius=0.2, width=7.4, height=1.8,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=4).move_to([0, -0.9, 0])
        ft = Text("five guardrails", font_size=48, color=INK).move_to(fcard.get_center())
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
            ("hook", ["runs before", "a tool call", "can block it"], ACCENT),
            ("guardrail", ["enforced by", "the harness", "not asked in the prompt"], BLUE),
            ("tool boundary", ["before a tool starts", "nothing has been", "written yet"], GREEN),
        ]
        xs = [-4.2, 0.0, 4.2]
        for i, (term, gloss, color) in enumerate(terms):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.9, height=2.6,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, -0.4, 0])
            t = Text(term, font_size=24, color=INK).move_to([x, 0.55, 0])
            self.play(FadeIn(card), Write(t))
            for j, gl in enumerate(gloss):
                g = Text(gl, font_size=19, color=GREY).move_to([x, -0.5 - j * 0.4, 0])
                self.play(Write(g))
        self.wait(1.2)


class M03_B01(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        top = RoundedRectangle(corner_radius=0.2, width=8.4, height=2.0,
                               fill_color=CARD, fill_opacity=1,
                               stroke_color=GREY, stroke_width=4).move_to([0, 1.5, 0])
        tt = Text("test suite", font_size=44, color=GREY).move_to([0, 1.85, 0])
        sub = Text("green", font_size=28, color=GREEN).move_to([0, 1.05, 0])
        self.play(FadeIn(top), Write(tt), Write(sub))
        # arrow runs in the clear gap between the two cards (top card
        # bottom edge y=0.5, bottom card top edge y=-0.4)
        arrow = Arrow([0, 0.4, 0], [0, -0.3, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(arrow))
        fcard = RoundedRectangle(corner_radius=0.2, width=6.4, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=ACCENT, stroke_width=4).move_to([0, -1.2, 0])
        ft = Text("passes: true", font_size=44, color=INK).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        cap = Text("the UI is visibly broken", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-4.0, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M04_B02(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("The harness", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        rows = [
            "tools",
            "environment",
            "permission to act",
        ]
        for i, r in enumerate(rows):
            y = 1.5 - i * 0.85
            d = bullet([-5.6, y, 0], color=ACCENT)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("the guardrails live there", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.6, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M05_B03(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Five guardrails", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        rows = [
            ("1", "evidence gate", ACCENT),
            ("2", "build, evaluate, rebuild", BLUE),
            ("3", "fresh eyes", GREEN),
            ("4", "kill switch", ACCENT),
            ("5", "steer", BLUE),
        ]
        for i, (num, r, color) in enumerate(rows):
            y = 1.5 - i * 0.8
            chip = Circle(radius=0.28, color=color, stroke_width=3,
                          fill_color=CARD, fill_opacity=1).move_to([-5.5, y, 0])
            n = Text(num, font_size=22, color=INK).move_to(chip.get_center())
            t = Text(r, font_size=28, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(chip), Write(n), Write(t))
        cap = Text("each one a mechanism", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-3.9, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M06_B04(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # gate diagram: agent card left, file card right, hook bar between
        acard = RoundedRectangle(corner_radius=0.2, width=3.0, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=4).move_to([-4.5, 1.0, 0])
        at = Text("agent", font_size=36, color=INK).move_to(acard.get_center())
        self.play(FadeIn(acard), Write(at))
        fcard = RoundedRectangle(corner_radius=0.2, width=4.6, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=BLUE, stroke_width=4).move_to([4.0, 1.0, 0])
        ft = Text("test-results.json", font_size=26, color=INK).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        # the hook bar stands between the two cards
        bar = Line([0, 0.2, 0], [0, 1.8, 0], color=ACCENT, stroke_width=12)
        hlab = Text("hook", font_size=28, color=ACCENT).move_to([0, 2.2, 0])
        self.play(Create(bar), Write(hlab))
        # the write attempt travels from the agent to the gate
        a1 = Arrow([-2.9, 1.0, 0], [-0.4, 1.0, 0], color=ACCENT, stroke_width=8)
        wlab = Text("passes: true", font_size=24, color=INK).move_to([-1.65, 1.75, 0])
        self.play(GrowArrow(a1), Write(wlab))
        a2 = Arrow([0.4, 1.0, 0], [1.6, 1.0, 0], color=GREY, stroke_width=8)
        self.play(GrowArrow(a2))
        # denied: no evidence opened yet
        denied = Text("denied", font_size=36, color=ACCENT).move_to([0, -0.4, 0])
        self.play(Write(denied))
        # the agent opens the screenshot; the gate flips
        chip = RoundedRectangle(corner_radius=0.2, width=3.4, height=0.9,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=GREEN, stroke_width=3).move_to([0, -1.4, 0])
        cm = check_mark([-1.2, -1.4, 0], scale=0.6)
        st = Text("screenshot", font_size=26, color=INK).move_to([0.05, -1.4, 0])
        st.shift(RIGHT * (st.width / 2 - 0.2))
        self.play(FadeIn(chip), Create(cm[0]), Create(cm[1]), Write(st))
        allowed = Text("allowed", font_size=36, color=GREEN).move_to([0, -0.4, 0])
        self.play(FadeOut(denied), FadeIn(allowed))
        cap = Text("evidence was opened first", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-4.0, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M07_B05(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # loop diagram: builder -> evaluator -> findings -> back to builder
        bcard = RoundedRectangle(corner_radius=0.2, width=3.6, height=1.4,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=ACCENT, stroke_width=4).move_to([-3.9, 1.3, 0])
        bt = Text("builder", font_size=36, color=INK).move_to(bcard.get_center())
        self.play(FadeIn(bcard), Write(bt))
        ecard = RoundedRectangle(corner_radius=0.2, width=3.6, height=1.4,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=BLUE, stroke_width=4).move_to([3.9, 1.3, 0])
        et = Text("evaluator", font_size=36, color=INK).move_to(ecard.get_center())
        self.play(FadeIn(ecard), Write(et))
        a1 = Arrow([-1.9, 1.3, 0], [1.9, 1.3, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a1))
        fcard = RoundedRectangle(corner_radius=0.2, width=4.2, height=1.4,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([0, -1.3, 0])
        ft = Text("findings", font_size=36, color=INK).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        # evaluator hands findings down; findings feed back to the builder
        a2 = Arrow([3.2, 0.5, 0], [1.7, -0.5, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a2))
        a3 = Arrow([-1.7, -0.5, 0], [-3.2, 0.5, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a3))
        chip = Circle(radius=0.55, color=GREEN, stroke_width=4,
                      fill_color=CARD, fill_opacity=1).move_to([4.9, -1.3, 0])
        pt = Text("PASS", font_size=26, color=GREEN).move_to(chip.get_center())
        self.play(FadeIn(chip), Write(pt))
        cap = Text("findings become the next prompt", font_size=28, color=INK).move_to([0, -2.9, 0])
        cdot = bullet([-5.2, -2.9, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M08_B06(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # two context windows side by side: builder's is full of history,
        # the evaluator's is blank
        lcard = RoundedRectangle(corner_radius=0.2, width=5.0, height=3.2,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=ACCENT, stroke_width=4).move_to([-3.3, 0.2, 0])
        lt = Text("builder", font_size=32, color=INK).move_to([-3.3, 1.35, 0])
        self.play(FadeIn(lcard), Write(lt))
        for j in range(4):
            y = 0.6 - j * 0.45
            bar = Rectangle(width=3.6, height=0.16, fill_color=GREY,
                            fill_opacity=0.7, stroke_width=0).move_to([-3.3, y, 0])
            self.play(FadeIn(bar))
        rcard = RoundedRectangle(corner_radius=0.2, width=5.0, height=3.2,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=BLUE, stroke_width=4).move_to([3.3, 0.2, 0])
        rt = Text("evaluator", font_size=32, color=INK).move_to([3.3, 1.35, 0])
        self.play(FadeIn(rcard), Write(rt))
        nb = Text("no build history", font_size=24, color=GREY).move_to([3.3, -0.2, 0])
        self.play(Write(nb))
        cap = Text("reads the diff cold", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-3.3, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M09_B07(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # timeline of five tool-call boxes; the red bar stops the sequence
        xs = [-5.0, -2.5, 0.0, 2.5, 5.0]
        for i, x in enumerate(xs):
            if i < 2:
                box = Square(side_length=1.3, fill_color=CARD, fill_opacity=1,
                             stroke_color=INK, stroke_width=3).move_to([x, 0.8, 0])
            else:
                box = Square(side_length=1.3, fill_color=GREY, fill_opacity=0.35,
                             stroke_color=GREY, stroke_width=3).move_to([x, 0.8, 0])
            self.play(FadeIn(box))
        bar = Line([-1.25, 2.0, 0], [-1.25, -0.4, 0], color=ACCENT, stroke_width=10)
        chip = RoundedRectangle(corner_radius=0.2, width=3.0, height=0.9,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=3).move_to([-1.25, 2.5, 0])
        ct = Text("AGENT_STOP", font_size=26, color=ACCENT).move_to(chip.get_center())
        self.play(Create(bar), FadeIn(chip), Write(ct))
        blocked = Text("blocked", font_size=28, color=ACCENT).move_to([0, -0.7, 0])
        self.play(Write(blocked))
        cap = Text("the tool boundary is the safe pause point", font_size=26, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-5.6, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M10_B08(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        # three states: STEER.md -> OPERATOR STEERING -> STEER.md.used
        # cards narrowed so the arrows between them read as arrows,
        # not dashes (film 9 lesson: a 0.6-unit arrow renders as a stub)
        lcard = RoundedRectangle(corner_radius=0.2, width=3.4, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=ACCENT, stroke_width=4).move_to([-4.4, 0.8, 0])
        lt = Text("STEER.md", font_size=30, color=INK).move_to(lcard.get_center())
        self.play(FadeIn(lcard), Write(lt))
        bub = RoundedRectangle(corner_radius=0.2, width=3.0, height=1.6,
                               fill_color=CARD, fill_opacity=1,
                               stroke_color=BLUE, stroke_width=4).move_to([0, 0.8, 0])
        b1 = Text("OPERATOR", font_size=26, color=BLUE).move_to([0, 1.15, 0])
        b2 = Text("STEERING:", font_size=26, color=BLUE).move_to([0, 0.45, 0])
        self.play(FadeIn(bub), Write(b1), Write(b2))
        rcard = RoundedRectangle(corner_radius=0.2, width=3.6, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([4.4, 0.8, 0])
        rt = Text("STEER.md.used", font_size=24, color=INK).move_to(rcard.get_center())
        self.play(FadeIn(rcard), Write(rt))
        # arrows run in the clear gaps between the three cards
        a1 = Arrow([-2.6, 0.8, 0], [-1.6, 0.8, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a1))
        a2 = Arrow([1.6, 0.8, 0], [2.5, 0.8, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a2))
        cap = Text("read exactly once", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-3.2, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M11_B09(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        chips = [
            ("gate", ACCENT),
            ("loop", BLUE),
            ("eyes", GREEN),
            ("switch", GOLD),
            ("steer", ACCENT),
        ]
        xs = [-4.8, -2.4, 0.0, 2.4, 4.8]
        for i, ((label, color), x) in enumerate(zip(chips, xs)):
            chip = RoundedRectangle(corner_radius=0.2, width=1.9, height=1.3,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, 1.6, 0])
            t = Text(label, font_size=22, color=INK).move_to(chip.get_center())
            self.play(FadeIn(chip), Write(t))
        # the five feed down into one card
        arrow = Arrow([0, 0.85, 0], [0, -0.3, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(arrow))
        card = RoundedRectangle(corner_radius=0.2, width=10.0, height=1.6,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([0, -1.2, 0])
        ct = Text("mechanisms, not pleas", font_size=40, color=INK).move_to(card.get_center())
        self.play(FadeIn(card), Write(ct))
        cap = Text("five mechanisms, one harness", font_size=28, color=INK).move_to([0, -2.9, 0])
        cdot = bullet([-4.2, -2.9, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M12_B10(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "run overnight",
            "the evidence is in the file",
            "every steer you sent is logged",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=ACCENT)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("the harness holds the line", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-4.0, -2.4, 0], color=ACCENT)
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
            color = ACCENT if i == 8 else GREY
            d = Dot(point=[x, 0.6, 0], radius=0.3, color=color)
            dots.append(d)
            self.play(FadeIn(d))
        nine = Text("9", font_size=30, color=CARD).move_to(dots[8].get_center())
        self.play(Write(nine))
        pay = Text("mechanisms, not pleas", font_size=32, color=INK).move_to([0, -1.0, 0])
        pdot = bullet([-4.3, -1.0, 0], color=ACCENT)
        self.play(FadeIn(pdot), Write(pay))
        # "Nine done. One to go: the finale." as one centred line
        t1 = Text("Nine done.", font_size=30, color=ACCENT)
        t2 = Text("One to go: the finale", font_size=30, color=INK)
        line = VGroup(t1, t2).arrange(RIGHT, buff=0.4).move_to([0, -1.9, 0])
        ndot = bullet([-5.3, -1.9, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(t1), Write(t2))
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
            "a prompt is a plea",
            "evidence gates the done claim",
            "the loop evaluates and rebuilds",
            "stop and steer happen at the tool boundary",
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
        s1 = Text("Gate one write on evidence.", font_size=30, color=INK).move_to([-4.2, 0.5, 0])
        s1.shift(RIGHT * (s1.width / 2 - 0.2))
        step_mobs.extend([cm1, s1])
        self.play(Create(cm1[0]), Create(cm1[1]), Write(s1))
        cm2 = check_mark([-5.0, -0.3, 0], scale=0.8)
        s2 = Text("Give your evaluator fresh context.", font_size=28, color=INK).move_to([-4.2, -0.3, 0])
        s2.shift(RIGHT * (s2.width / 2 - 0.2))
        step_mobs.extend([cm2, s2])
        self.play(Create(cm2[0]), Create(cm2[1]), Write(s2))
        cm3 = check_mark([-5.0, -1.1, 0], scale=0.8)
        s3 = Text("Touch AGENT_STOP once.", font_size=28, color=INK).move_to([-4.2, -1.1, 0])
        s3.shift(RIGHT * (s3.width / 2 - 0.2))
        step_mobs.extend([cm3, s3])
        self.play(Create(cm3[0]), Create(cm3[1]), Write(s3))
        # --- outro ---
        self.play(*[FadeOut(m) for m in step_mobs], FadeOut(yt_card), FadeOut(yt_head))
        out = title_card("Guardrails for Long-Running Agents", "@NikBearBrown",
                         title_size=44)
        self.play(FadeIn(out[0]), Write(out[1]), Write(out[2]))
        t1 = Text("Nine done.", font_size=30, color=GREY)
        t2 = Text("One to go: the finale", font_size=30, color=GREY)
        line = VGroup(t1, t2).arrange(RIGHT, buff=0.4).move_to([0, -2.6, 0])
        ndot = bullet([-5.3, -2.6, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(t1), Write(t2))
        self.wait(1.2)
