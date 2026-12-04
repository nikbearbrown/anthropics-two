"""scenes.py — Tag Claude In: Right Where You Already Work (Film 4 of the Claude at Work series).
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


def labeled_box(label, pos, w=3.4, h=1.6, box_color=INK, label_size=36):
    box = Rectangle(width=w, height=h, stroke_color=box_color, stroke_width=4,
                    fill_color=CARD, fill_opacity=1).move_to(pos)
    lab = Text(label, font_size=label_size, color=INK).move_to(box.get_center())
    return VGroup(box, lab)


def clock_face(pos, r=1.1, color=ACCENT):
    face = Circle(radius=r, color=color, stroke_width=6).move_to(pos)
    hour = Line(pos, pos + np.array([r * 0.45, r * 0.25, 0]), color=color, stroke_width=8)
    minute = Line(pos, pos + np.array([r * 0.1, r * 0.75, 0]), color=color, stroke_width=6)
    return VGroup(face, hour, minute)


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
        hook = Text("tag Claude in", font_size=56, color=ACCENT).move_to(hook_card.get_center())
        self.play(FadeIn(hook_card), Write(hook))
        thread = RoundedRectangle(corner_radius=0.2, width=11.0, height=2.8,
                                  fill_color=CARD, fill_opacity=1,
                                  stroke_color=INK, stroke_width=3).move_to([0, -1.4, 0])
        chan = Text("team channel", font_size=26, color=GREY).move_to([-4.9, -0.35, 0])
        chan.shift(RIGHT * (chan.width / 2 - 0.2))
        self.play(FadeIn(thread), Write(chan))
        bar1 = RoundedRectangle(corner_radius=0.2, width=7.0, height=0.45,
                                fill_color="#E4E1D8", fill_opacity=1,
                                stroke_color=GREY, stroke_width=2).move_to([-1.5, -1.0, 0])
        self.play(FadeIn(bar1))
        chip = RoundedRectangle(corner_radius=0.3, width=2.0, height=0.7,
                                fill_color=ACCENT, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=2).move_to([3.6, -1.6, 0])
        chip_t = Text("@Claude", font_size=26, color=CARD).move_to(chip.get_center())
        self.play(FadeIn(chip), Write(chip_t))
        bar2 = RoundedRectangle(corner_radius=0.2, width=7.0, height=0.45,
                                fill_color="#E4E1D8", fill_opacity=1,
                                stroke_color=GREY, stroke_width=2).move_to([-1.5, -1.6, 0])
        self.play(FadeIn(bar2))
        bar3 = RoundedRectangle(corner_radius=0.2, width=7.0, height=0.45,
                                fill_color="#E4E1D8", fill_opacity=1,
                                stroke_color=GREY, stroke_width=2).move_to([-1.5, -2.2, 0])
        self.play(FadeIn(bar3))
        self.wait(1.2)


class M02_Bdefs(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Three terms", font_size=48, color=INK).to_edge(UP, buff=0.7)
        head_rule = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
        head_rule.next_to(head, DOWN, buff=0.25)
        self.play(Write(head), Create(head_rule))
        terms = [
            ("tag", ["mention Claude,", "it joins the thread"], ACCENT),
            ("scope", ["what a channel", "can see"], BLUE),
            ("boundary", ["what it cannot see,", "even when asked"], GREEN),
        ]
        xs = [-4.0, 0.0, 4.0]
        for i, (term, gloss, color) in enumerate(terms):
            x = xs[i]
            card = RoundedRectangle(corner_radius=0.2, width=3.7, height=2.6,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, -0.4, 0])
            dot = bullet([x - 1.45, 0.45, 0], color=color)
            t = Text(term, font_size=28, color=INK).move_to([x + 0.1, 0.45, 0])
            g1 = Text(gloss[0], font_size=19, color=GREY).move_to([x, -0.5, 0])
            g2 = Text(gloss[1], font_size=19, color=GREY).move_to([x, -0.9, 0])
            self.play(FadeIn(card), FadeIn(dot), Write(t), Write(g1), Write(g2))
        self.wait(1.2)


class M03_B01(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        team = RoundedRectangle(corner_radius=0.2, width=8.4, height=1.6,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([0, 1.9, 0])
        tt = Text("a week out from shipping", font_size=36, color=INK).move_to(team.get_center())
        self.play(FadeIn(team), Write(tt))
        msg = RoundedRectangle(corner_radius=0.2, width=11.4, height=1.9,
                               fill_color=CARD, fill_opacity=1,
                               stroke_color=BLUE, stroke_width=3).move_to([0, -0.1, 0])
        m1 = Text("Drew — sales says scheduled exports", font_size=28, color=INK).move_to([0, 0.35, 0])
        m2 = Text("is what the big deals are waiting on", font_size=28, color=INK).move_to([0, -0.55, 0])
        self.play(FadeIn(msg), Write(m1), Write(m2))
        cap = Text("he doesn't own it", font_size=34, color=INK).move_to([0, -2.5, 0])
        cdot = bullet([-3.1, -2.5, 0], color=BLUE)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M04_B02(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        who = Text("Nadia", font_size=30, color=INK).move_to([-4.6, 2.2, 0])
        chip = RoundedRectangle(corner_radius=0.3, width=2.0, height=0.8,
                                fill_color=ACCENT, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=2).move_to([-2.6, 2.2, 0])
        chip_t = Text("@Claude", font_size=28, color=CARD).move_to(chip.get_center())
        self.play(Write(who), FadeIn(chip), Write(chip_t))
        rows = [
            "keeps up with the thread",
            "opens the PR",
            "lands the change",
        ]
        for i, ln in enumerate(rows):
            y = 1.1 - i * 1.0
            cm = check_mark([-4.4, y, 0], scale=0.65)
            t = Text(ln, font_size=30, color=INK).move_to([-3.7, y, 0])
            t.shift(RIGHT * (t.width / 2 - 0.2))
            self.play(Create(cm[0]), Create(cm[1]), Write(t))
        cap = Text("multiplayer", font_size=34, color=ACCENT).move_to([0, -2.5, 0])
        cdot = bullet([-2.4, -2.5, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M05_B03(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.8, height=1.6,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=INK, stroke_width=4).move_to([-3.2, 1.6, 0])
        lt = Text("knows the feature", font_size=28, color=INK).move_to(left.get_center())
        self.play(FadeIn(left), Write(lt))
        right = RoundedRectangle(corner_radius=0.2, width=5.8, height=1.6,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=4).move_to([3.2, 1.6, 0])
        r1 = Text("knows where in", font_size=28, color=INK).move_to([3.2, 1.85, 0])
        r2 = Text("the codebase", font_size=28, color=INK).move_to([3.2, 1.3, 0])
        self.play(FadeIn(right), Write(r1), Write(r2))
        mem = Text("memory", font_size=28, color=GREY).move_to([0, -0.1, 0])
        self.play(Write(mem))
        track = RoundedRectangle(corner_radius=0.15, width=10.0, height=0.7,
                                 fill_color="#E4E1D8", fill_opacity=1,
                                 stroke_color=INK, stroke_width=3).move_to([0, -0.9, 0])
        self.play(FadeIn(track))
        for i in range(3):
            seg = RoundedRectangle(corner_radius=0.1, width=3.1, height=0.5,
                                   fill_color=GREEN, fill_opacity=1,
                                   stroke_color=GREEN, stroke_width=2).move_to([-3.3 + i * 3.3, -0.9, 0])
            self.play(FadeIn(seg))
        cap = Text("scoped to each channel", font_size=34, color=INK).move_to([0, -2.6, 0])
        cdot = bullet([-3.4, -2.6, 0], color=GREEN)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M06_B04(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=4.6, height=2.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=BLUE, stroke_width=4).move_to([-3.4, 0.6, 0])
        lt = Text("engineering", font_size=32, color=INK).move_to(left.get_center())
        self.play(FadeIn(left), Write(lt))
        right = RoundedRectangle(corner_radius=0.2, width=4.6, height=2.2,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=ACCENT, stroke_width=4).move_to([3.4, 0.6, 0])
        rt = Text("launch marketing", font_size=32, color=INK).move_to(right.get_center())
        self.play(FadeIn(right), Write(rt))
        arrow = Arrow([-1.1, 0.6, 0], [1.1, 0.6, 0], color=ACCENT, stroke_width=8)
        self.play(GrowArrow(arrow))
        lab1 = Text("the push affects", font_size=24, color=ACCENT).move_to([0, 2.5, 0])
        lab2 = Text("marketing", font_size=24, color=ACCENT).move_to([0, 2.05, 0])
        self.play(Write(lab1), Write(lab2))
        cap = Text("no cross-team lag", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-2.9, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M07_B05(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        drive = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.2,
                                 fill_color="#E4E1D8", fill_opacity=1,
                                 stroke_color=GREY, stroke_width=3).move_to([-3.2, 0.8, 0])
        d1 = Text("Priya didn't", font_size=30, color=GREY).move_to([-3.2, 1.3, 0])
        d2 = Text("open Drive", font_size=30, color=GREY).move_to([-3.2, 0.7, 0])
        self.play(FadeIn(drive), Write(d1), Write(d2))
        acct = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.2,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([3.2, 0.8, 0])
        avatar = Dot(point=[3.2, 1.9, 0], radius=0.35, color=ACCENT)
        a1 = Text("its own account", font_size=28, color=INK).move_to([3.2, 1.1, 0])
        a2 = Text("its own permissions", font_size=28, color=INK).move_to([3.2, 0.5, 0])
        self.play(FadeIn(acct), FadeIn(avatar), Write(a1), Write(a2))
        cap = Text("it works as itself", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.0, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M08_B06(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.4,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=BLUE, stroke_width=4).move_to([-3.2, 0.7, 0])
        lt = Text("legal channel", font_size=32, color=INK).move_to([-3.2, 1.7, 0])
        lg = Text("contract information", font_size=26, color=GREY).move_to([-3.2, 0.9, 0])
        self.play(FadeIn(left), Write(lt), Write(lg))
        right = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.4,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=GREEN, stroke_width=4).move_to([3.2, 0.7, 0])
        rt = Text("engineering channel", font_size=32, color=INK).move_to([3.2, 1.7, 0])
        rg = Text("edits the codebase", font_size=28, color=GREY).move_to([3.2, 0.9, 0])
        self.play(FadeIn(right), Write(rt), Write(rg))
        cap = Text("same Claude, different rooms", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.9, -2.4, 0], color=BLUE)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M09_B07(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        legal = RoundedRectangle(corner_radius=0.2, width=4.4, height=3.0,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=BLUE, stroke_width=4).move_to([-3.9, 0.6, 0])
        lh = Text("legal channel", font_size=30, color=INK).move_to([-3.9, 1.6, 0])
        tag = RoundedRectangle(corner_radius=0.3, width=3.6, height=0.8,
                               fill_color=ACCENT, fill_opacity=1,
                               stroke_color=ACCENT, stroke_width=2).move_to([-3.9, 0.7, 0])
        tag_t = Text("@Claude", font_size=28, color=CARD).move_to(tag.get_center())
        ask = Text("edit the codebase", font_size=24, color=INK).move_to([-3.9, -0.1, 0])
        self.play(FadeIn(legal), Write(lh), FadeIn(tag), Write(tag_t), Write(ask))
        door = Rectangle(width=1.5, height=3.0, stroke_color=INK, stroke_width=4,
                         fill_color="#E4E1D8", fill_opacity=1).move_to([0, 0.6, 0])
        lock = lock_mark([0, 0.6, 0], scale=1.2)
        self.play(FadeIn(door), FadeIn(lock))
        code = RoundedRectangle(corner_radius=0.2, width=4.4, height=3.0,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=GREY, stroke_width=4).move_to([3.9, 0.6, 0])
        ch = Text("the codebase", font_size=30, color=GREY).move_to([3.9, 1.6, 0])
        self.play(FadeIn(code), Write(ch))
        for i, y in enumerate([0.9, 0.3, -0.3]):
            bar = RoundedRectangle(corner_radius=0.1, width=3.2, height=0.3,
                                   fill_color="#E4E1D8", fill_opacity=1,
                                   stroke_color=GREY, stroke_width=2).move_to([3.9, y, 0])
            self.play(FadeIn(bar))
        cap = Text("it literally cannot see it", font_size=44, color=ACCENT).move_to([0, -2.6, 0])
        self.play(Write(cap))
        self.wait(1.2)


class M10_B08(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        rooms = [
            ("private channel", -4.2, BLUE),
            ("DM", 0.0, ACCENT),
            ("team channel", 4.2, GREEN),
        ]
        for label, x, color in rooms:
            room = RoundedRectangle(corner_radius=0.2, width=3.9, height=2.6,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=4).move_to([x, 0.5, 0])
            chip = RoundedRectangle(corner_radius=0.3, width=3.1, height=0.9,
                                    fill_color=CARD, fill_opacity=1,
                                    stroke_color=color, stroke_width=3).move_to([x, 1.0, 0])
            t = Text(label, font_size=24, color=INK).move_to(chip.get_center())
            lock = lock_mark([x, -0.2, 0], scale=0.9)
            self.play(FadeIn(room), FadeIn(chip), Write(t), FadeIn(lock))
        cap = Text("memory respects the same boundaries", font_size=32, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-4.9, -2.4, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M11_B09(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        card = RoundedRectangle(corner_radius=0.25, width=9.0, height=4.4,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=ACCENT, stroke_width=4).move_to([0, 0.3, 0])
        big = Text("65%", font_size=56, color=ACCENT).move_to([0, 1.5, 0])
        self.play(FadeIn(card), Write(big))
        g1 = Text("of Anthropic's product pull requests", font_size=28, color=INK).move_to([0, 0.4, 0])
        g2 = Text("Claude Tag opens", font_size=28, color=INK).move_to([0, -0.3, 0])
        self.play(Write(g1), Write(g2))
        cap = Text("this is just how they work now", font_size=34, color=INK).move_to([0, -2.7, 0])
        cdot = bullet([-4.4, -2.7, 0], color=ACCENT)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M12_B10(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        left = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.8,
                                fill_color=CARD, fill_opacity=1,
                                stroke_color=GREEN, stroke_width=4).move_to([-3.2, 0.6, 0])
        lt = Text("tag it", font_size=36, color=GREEN).move_to([-3.2, 1.7, 0])
        l1 = Text("the work lives", font_size=26, color=GREY).move_to([-3.2, 1.0, 0])
        l2 = Text("in a channel", font_size=26, color=GREY).move_to([-3.2, 0.5, 0])
        tick = check_mark([-3.2, -0.5, 0], scale=1.0)
        self.play(FadeIn(left), Write(lt), Write(l1), Write(l2))
        self.play(Create(tick[0]), Create(tick[1]))
        right = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.8,
                                 fill_color=CARD, fill_opacity=1,
                                 stroke_color=INK, stroke_width=4).move_to([3.2, 0.6, 0])
        rt = Text("keep it private", font_size=36, color=INK).move_to([3.2, 1.7, 0])
        r1 = Text("the boundary", font_size=26, color=GREY).move_to([3.2, 1.0, 0])
        r2 = Text("is the feature", font_size=26, color=GREY).move_to([3.2, 0.5, 0])
        lock = lock_mark([3.2, -0.5, 0], scale=1.2)
        self.play(FadeIn(right), Write(rt), Write(r1), Write(r2))
        self.play(FadeIn(lock))
        cap = Text("tag it where the work lives", font_size=34, color=INK).move_to([0, -2.4, 0])
        cdot = bullet([-3.7, -2.4, 0], color=GREEN)
        self.play(FadeIn(cdot), Write(cap))
        self.wait(1.2)


class M13_B11(Scene):
    def construct(self):
        self.camera.background_color = PAPER
        head = Text("Claude at Work", font_size=48, color=INK).to_edge(UP, buff=0.7)
        self.play(Write(head))
        dots = []
        for i in range(10):
            x = -5.4 + i * 1.2
            color = ACCENT if i == 3 else GREY
            d = Dot(point=[x, 0.6, 0], radius=0.3, color=color)
            dots.append(d)
            self.play(FadeIn(d))
        four = Text("4", font_size=30, color=CARD).move_to(dots[3].get_center())
        self.play(Write(four))
        lab = Text("Tag Claude In", font_size=24, color=GREY).move_to([-1.8, -0.5, 0])
        self.play(Write(lab))
        nxt = Text("Next: The Verification Loop", font_size=34, color=ACCENT).move_to([0, -1.9, 0])
        ndot = bullet([-5.0, -1.9, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(nxt))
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
            "tag Claude in — it works where the work lives",
            "per-team, per-channel access",
            "memory respects the same boundaries",
            "sixty-five percent of product PRs",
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
        s1a = Text("Pick one team channel. Add Claude.", font_size=30, color=INK).move_to([-4.2, 0.5, 0])
        s1a.shift(RIGHT * (s1a.width / 2 - 0.2))
        s1b = Text("Tag it in on one small job.", font_size=30, color=INK).move_to([-4.2, -0.1, 0])
        s1b.shift(RIGHT * (s1b.width / 2 - 0.2))
        step_mobs.extend([cm1, s1a, s1b])
        self.play(Create(cm1[0]), Create(cm1[1]), Write(s1a), Write(s1b))
        cm2 = check_mark([-5.0, -1.1, 0], scale=0.8)
        s2 = Text("Did it see what that channel is allowed to see?", font_size=28, color=INK).move_to([-4.2, -1.1, 0])
        s2.shift(RIGHT * (s2.width / 2 - 0.2))
        step_mobs.extend([cm2, s2])
        self.play(Create(cm2[0]), Create(cm2[1]), Write(s2))
        # --- outro ---
        self.play(*[FadeOut(m) for m in step_mobs], FadeOut(yt_card), FadeOut(yt_head))
        out = title_card("Tag Claude In", "@NikBearBrown")
        self.play(FadeIn(out[0]), Write(out[1]), Write(out[2]))
        nxt = Text("Next: The Verification Loop", font_size=36, color=GREY).move_to([0, -2.6, 0])
        ndot = bullet([-4.6, -2.6, 0], color=ACCENT)
        self.play(FadeIn(ndot), Write(nxt))
        self.wait(1.2)
