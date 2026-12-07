"""scenes.py — Agents That Remember (and Dream) (Film 8 of the Claude at Work series).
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
        hook = Text("agents remember", font_size=56, color=ACCENT).move_to(hook_card.get_center())
        self.play(FadeIn(hook_card), Write(hook))
        fcard = RoundedRectangle(corner_radius=0.2, width=6.4, height=1.8,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=4).move_to([0, -0.9, 0])
        ft = Text("and dream", font_size=48, color=INK).move_to(fcard.get_center())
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
            ("memory store", ["read and write", "across sessions"], ACCENT),
            ("dreaming", ["looks back", "improves the memory"], BLUE),
            ("handoff", ["reads first", "picks up where the", "last one stopped"], GREEN),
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
        sess = RoundedRectangle(corner_radius=0.2, width=8.4, height=2.0,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=GREY, stroke_width=4).move_to([0, 1.5, 0])
        st = Text("session one", font_size=44, color=GREY).move_to(sess.get_center())
        self.play(FadeIn(sess), Write(st))
        # arrow runs in the clear gap between the two cards (top card
        # bottom edge y=0.5, file card top edge y=-0.4)
        arrow = Arrow([0, 0.4, 0], [0, -0.3, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(arrow))
        fcard = RoundedRectangle(corner_radius=0.2, width=6.4, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREY, stroke_width=4).move_to([0, -1.2, 0])
        ft = Text("session two", font_size=44, color=GREY).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        cap = Text("starts cold", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-2.6, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M04_B02(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "write their findings",
            "write their learnings",
            "look back into those files",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=ACCENT)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("lets it cook", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.0, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M05_B03(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "learn from task to task",
            "learn from agent to agent",
            "focus on the product",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=BLUE)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("first-pass errors", font_size=34, color=INK).move_to([-0.6, -2.4, 0])
        cdot = bullet([-3.9, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        chip = Circle(radius=0.65, color=GREEN, stroke_width=4,
                      fill_color=CARD, fill_opacity=1).move_to([5.0, -2.4, 0])
        it = Text("97%", font_size=30, color=GREEN).move_to(chip.get_center())
        self.play(FadeIn(chip), Write(it))
        self.wait(1.2)


class M06_B04(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Across agents", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        cards = [
            ("read-only", "organization-wide", ["memory"], BLUE),
            ("read-write", "granular stores", ["same agents"], GREEN),
            ("audit trail", "version control", ["attribution"], ACCENT),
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
        top = RoundedRectangle(corner_radius=0.2, width=8.4, height=2.0,
                               fill_color=CARD, fill_opacity=1,
                               stroke_color=ACCENT, stroke_width=4).move_to([0, 1.5, 0])
        tt = Text("PROGRESS.md", font_size=40, color=INK).move_to([0, 1.85, 0])
        sub = Text("Done, In Progress, Next, Notes", font_size=22, color=GREY).move_to([0, 1.05, 0])
        self.play(FadeIn(top), Write(tt), Write(sub))
        # arrow runs in the clear gap between the two cards (top card
        # bottom edge y=0.5, file card top edge y=-0.4)
        arrow = Arrow([0, 0.4, 0], [0, -0.3, 0], color=GREEN, stroke_width=8)
        self.play(GrowArrow(arrow))
        fcard = RoundedRectangle(corner_radius=0.2, width=6.4, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([0, -1.2, 0])
        ft = Text("session two", font_size=44, color=INK).move_to(fcard.get_center())
        self.play(FadeIn(fcard), Write(ft))
        cap = Text("resumes where session one stopped", font_size=28, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-4.9, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M08_B06(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "same mistakes repeat",
            "same inefficiency repeats",
            "duplication and fragmentation",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=ACCENT)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("locally optimal, not globally optimal", font_size=28, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-5.3, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M09_B07(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "batch process",
            "out of band",
            "completely decoupled",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=BLUE)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("six-times increase", font_size=34, color=INK).move_to([-0.6, -2.4, 0])
        cdot = bullet([-3.9, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        chip = Circle(radius=0.65, color=GREEN, stroke_width=4,
                      fill_color=CARD, fill_opacity=1).move_to([5.0, -2.4, 0])
        it = Text("6x", font_size=30, color=GREEN).move_to(chip.get_center())
        self.play(FadeIn(chip), Write(it))
        self.wait(1.2)


class M10_B08(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "one sub-agent per session",
            "fact-check, enrich, deduplicate",
            "new output memory store",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=GREEN)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("the input store is never touched", font_size=28, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-4.9, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M11_B09(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        layers = [
            ("session", "ephemeral", GREY, 2.1),
            ("memory store", "connects sessions", BLUE, 0.3),
            ("dreaming", "improves the store", ACCENT, -1.5),
        ]
        for title, gloss, color, y in layers:
            bar = RoundedRectangle(corner_radius=0.2, width=11.0, height=1.2,
                                   fill_color=CARD, fill_opacity=1,
                                   stroke_color=color, stroke_width=4).move_to([0, y, 0])
            t = Text(title, font_size=30, color=INK).move_to([-2.6, y, 0])
            g = Text(gloss, font_size=24, color=GREY).move_to([2.6, y, 0])
            self.play(FadeIn(bar), Write(t), Write(g))
        # arrows run in the clear gaps between the bars
        a1 = Arrow([0, 1.4, 0], [0, 1.0, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a1))
        a2 = Arrow([0, -0.4, 0], [0, -0.8, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(a2))
        self.wait(1.2)


class M12_B10(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rows = [
            "memory remembers",
            "dreaming improves",
            "rubric decides",
        ]
        for i, r in enumerate(rows):
            y = 2.2 - i * 0.85
            d = bullet([-5.6, y, 0], color=ACCENT)
            t = Text(r, font_size=30, color=INK).move_to([-4.9, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(FadeIn(d), Write(t))
        cap = Text("what good looks like", font_size=34, color=INK).move_to([0, -2.4, 0])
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
            color = ACCENT if i == 7 else GREY
            d = Dot(point=[x, 0.6, 0], radius=0.3, color=color)
            dots.append(d)
            self.play(FadeIn(d))
        eight = Text("8", font_size=30, color=CARD).move_to(dots[7].get_center())
        self.play(Write(eight))
        pay = Text("memory, dreaming, handoff", font_size=32, color=INK).move_to([0, -1.0, 0])
        pdot = bullet([-4.3, -1.0, 0], color=ACCENT)
        self.play(FadeIn(pdot), Write(pay))
        nxt = Text("Next:", font_size=30, color=ACCENT).move_to([-4.2, -1.9, 0])
        nxt2 = Text("Guardrails for Long-Running Agents", font_size=30, color=INK).move_to([-1.2, -1.9, 0])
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
            "sessions are isolated",
            "memory is files",
            "dreaming looks back",
            "the handoff is what survives",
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
        s1 = Text("Attach a memory store.", font_size=30, color=INK).move_to([-4.2, 0.5, 0])
        s1.shift(RIGHT * (s1.width / 2 - 0.2))
        step_mobs.extend([cm1, s1])
        self.play(Create(cm1[0]), Create(cm1[1]), Write(s1))
        cm2 = check_mark([-5.0, -0.3, 0], scale=0.8)
        s2 = Text("Write notes as you work.", font_size=28, color=INK).move_to([-4.2, -0.3, 0])
        s2.shift(RIGHT * (s2.width / 2 - 0.2))
        step_mobs.extend([cm2, s2])
        self.play(Create(cm2[0]), Create(cm2[1]), Write(s2))
        cm3 = check_mark([-5.0, -1.1, 0], scale=0.8)
        s3 = Text("Run a dream nightly.", font_size=28, color=INK).move_to([-4.2, -1.1, 0])
        s3.shift(RIGHT * (s3.width / 2 - 0.2))
        step_mobs.extend([cm3, s3])
        self.play(Create(cm3[0]), Create(cm3[1]), Write(s3))
        # --- outro ---
        self.play(*[FadeOut(m) for m in step_mobs], FadeOut(yt_card), FadeOut(yt_head))
        out = title_card("Agents That Remember (and Dream)", "@NikBearBrown",
                         title_size=44)
        self.play(FadeIn(out[0]), Write(out[1]), Write(out[2]))
        nxt = Text("Next:", font_size=30, color=GREY).move_to([-4.2, -2.6, 0])
        nxt2 = Text("Guardrails for Long-Running Agents", font_size=30, color=GREY).move_to([-1.2, -2.6, 0])
        nxt2.shift(RIGHT * (nxt2.width / 2 - 0.2))
        ndot = bullet([-5.0, -2.6, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(nxt), Write(nxt2))
        self.wait(1.2)
