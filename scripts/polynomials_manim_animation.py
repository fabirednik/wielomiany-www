from manim import *

# Neo-Brutalist / Swiss editorial palette
INK = "#111111"
PAPER = "#F4F3EE"
ACCENT = "#FF5500"
MUTED = "#E8E7E2"

SANS = "Adwaita Sans"
MONO = "JetBrainsMono Nerd Font"

config.background_color = INK
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30

class Polynomials(Scene):
    def construct(self):
        self.camera.background_color = INK

        def text(s, size=32, color=PAPER, font=SANS, weight="NORMAL"):
            return Text(
                s,
                font=font,
                font_size=size,
                color=color,
                weight=weight
            )

        def kicker(s):
            t = text(s, 26, ACCENT, MONO)
            t.to_edge(UP, buff=0.48)
            return t

        def line(y, width=11.2):
            l = Line(
                LEFT * width / 2,
                RIGHT * width / 2,
                color=ACCENT,
                stroke_width=6
            )
            l.move_to(UP * y)
            return l

        def note(s, y=-2.35, size=30, color=MUTED):
            t = text(s, size, color)
            t.move_to(UP * y)
            return t

        # ============================================================
        # OPENING — what is a polynomial and why do we simplify?
        # ============================================================

        header = text("ALGEBRA / W PIGUŁCE", 26, MUTED, MONO)
        header.to_edge(UP, buff=0.5)

        title = text("WIELOMIANY", 100, PAPER, SANS, "HEAVY")
        title.move_to(UP * 0.65)

        accent_line = line(-0.15, 8.5)

        intro = text(
            "Mnożenie. Skracanie. Rozkład na czynniki.",
            34,
            ACCENT
        )
        intro.move_to(DOWN * 0.95)

        why = text(
            "Po co? Żeby rachunki robić szybciej i czytelniej.",
            29,
            MUTED
        )
        why.move_to(DOWN * 1.65)

        self.play(
            FadeIn(header, shift=DOWN * 0.15),
            Write(title),
            run_time=2.0
        )

        self.play(
            GrowFromCenter(accent_line),
            FadeIn(intro),
            run_time=1.5
        )

        self.play(
            FadeIn(why),
            run_time=1.2
        )

        self.wait(2.5)

        self.play(
            FadeOut(header),
            FadeOut(title),
            FadeOut(accent_line),
            FadeOut(intro),
            FadeOut(why),
            run_time=1.0
        )

        # ============================================================
        # IDEA — square of a sum
        # ============================================================

        k = kicker("01 / KWADRAT SUMY")

        equation = MathTex(
            r"(a+b)^2",
            r"=",
            r"(a+b)(a+b)",
            font_size=72
        )

        equation[0].set_color(ACCENT)
        equation[2].set_color(MUTED)
        equation.move_to(UP * 0.95)

        expl = note(
            "Kwadrat sumy to nawias pomnożony przez siebie.",
            -0.15,
            32
        )

        expanded = MathTex(
            r"a\cdot a",
            r"+",
            r"a\cdot b",
            r"+",
            r"b\cdot a",
            r"+",
            r"b\cdot b",
            font_size=58
        )

        expanded.move_to(DOWN * 1.15)
        expanded[2].set_color(ACCENT)
        expanded[4].set_color(ACCENT)

        combine = MathTex(
            r"a^2",
            r"+",
            r"2ab",
            r"+",
            r"b^2",
            font_size=68
        )

        combine.move_to(DOWN * 1.15)
        combine[2].set_color(ACCENT)

        conclusion = note(
            "Dwa jednakowe składniki ab łączą się w 2ab.",
            -2.25,
            30
        )

        self.play(
            FadeIn(k),
            Write(equation),
            run_time=2.0
        )

        self.play(
            FadeIn(expl),
            run_time=2.0
        )

        self.wait(1.5)

        self.play(
            Write(expanded),
            run_time=2.5
        )

        self.wait(2.5)

        self.play(
            Transform(expanded, combine),
            FadeIn(conclusion),
            run_time=2.5
        )

        self.wait(3.5)

        self.play(
            FadeOut(k),
            FadeOut(equation),
            FadeOut(expl),
            FadeOut(expanded),
            FadeOut(conclusion),
            run_time=1.0
        )

        # ============================================================
        # WORKED EXAMPLE — square of a sum
        # ============================================================

        k = kicker("ZOBACZ, JAK OSZCZĘDZA RACHUNKI")

        example = MathTex(
            r"(x+3)^2",
            r"=",
            r"x^2+6x+9",
            font_size=68
        )

        example[0].set_color(ACCENT)
        example[2].set_color(PAPER)
        example.move_to(UP * 0.75)

        step1 = text(
            "a = x,   b = 3",
            34,
            MUTED,
            MONO
        )
        step1.move_to(UP * -0.35)

        step2 = MathTex(
            r"x^2",
            r"+",
            r"2\cdot x\cdot3",
            r"+",
            r"3^2",
            font_size=54
        )

        step2.move_to(DOWN * 1.15)
        step2[2].set_color(ACCENT)

        benefit = text(
            "Wystarczy podstawić do wzoru.",
            30,
            ACCENT
        )
        benefit.move_to(DOWN * 2.2)

        self.play(
            FadeIn(k),
            Write(example),
            run_time=2.0
        )

        self.play(
            FadeIn(step1),
            run_time=1.2
        )

        self.wait(1.5)

        self.play(
            Write(step2),
            run_time=2.3
        )

        self.wait(2.5)

        self.play(
            FadeIn(benefit),
            run_time=1.2
        )

        self.wait(3.0)

        self.play(
            FadeOut(k),
            FadeOut(example),
            FadeOut(step1),
            FadeOut(step2),
            FadeOut(benefit),
            run_time=1.0
        )

        # ============================================================
        # SQUARE OF DIFFERENCE
        # ============================================================

        k = kicker("02 / KWADRAT RÓŻNICY")

        eq2 = MathTex(
            r"(a-b)^2",
            r"=",
            r"a^2-2ab+b^2",
            font_size=70
        )

        eq2[0].set_color(ACCENT)
        eq2[2][3:6].set_color(ACCENT)
        eq2.move_to(UP * 0.7)

        explanation = text(
            "Minus daje dwa ujemne iloczyny ab.",
            31,
            MUTED
        )
        explanation.move_to(DOWN * 0.2)

        worked = MathTex(
            r"(x-4)^2",
            r"=",
            r"x^2-8x+16",
            font_size=58
        )

        worked.move_to(DOWN * 1.35)
        worked[0].set_color(ACCENT)
        worked[2].set_color(ACCENT)

        memory = text(
            "Pierwszy i ostatni składnik są dodatnie.",
            29,
            PAPER
        )
        memory.move_to(DOWN * 2.25)

        self.play(
            FadeIn(k),
            Write(eq2),
            run_time=2.0
        )

        self.wait(1.5)

        self.play(
            FadeIn(explanation),
            Write(worked),
            run_time=2.4
        )

        self.wait(2.5)

        self.play(
            FadeIn(memory),
            run_time=1.2
        )

        self.wait(3.0)

        self.play(
            FadeOut(k),
            FadeOut(eq2),
            FadeOut(explanation),
            FadeOut(worked),
            FadeOut(memory),
            run_time=1.0
        )

        # ============================================================
        # DIFFERENCE OF SQUARES
        # ============================================================

        k = kicker("03 / RÓŻNICA KWADRATÓW")

        formula = MathTex(
            r"a^2-b^2",
            r"=",
            r"(a-b)(a+b)",
            font_size=76
        )

        formula[0].set_color(ACCENT)
        formula[2].set_color(ACCENT)
        formula.move_to(UP * 0.7)

        description = text(
            "Tu działamy odwrotnie: rozkładamy na nawiasy.",
            30,
            MUTED
        )
        description.move_to(DOWN * 0.2)

        example_a = MathTex(
            r"x^2-25",
            font_size=66
        )
        example_a.move_to(DOWN * 1.15)

        example_b = MathTex(
            r"(x-5)(x+5)",
            font_size=66,
            color=ACCENT
        )
        example_b.move_to(DOWN * 1.15)

        cancellation = MathTex(
            r"x^2+5x-5x-25",
            r"\longrightarrow",
            r"x^2-25",
            font_size=46
        )

        cancellation.move_to(DOWN * 2.15)
        cancellation[0][2:7].set_color(ACCENT)
        cancellation[2].set_color(ACCENT)

        self.play(
            FadeIn(k),
            Write(formula),
            run_time=2.0
        )

        self.wait(1.5)

        self.play(
            FadeIn(description),
            Write(example_a),
            run_time=1.8
        )

        self.wait(2.0)

        self.play(
            Transform(example_a, example_b),
            run_time=1.8
        )

        self.wait(2.0)

        self.play(
            FadeIn(cancellation),
            run_time=1.5
        )

        self.wait(3.5)

        self.play(
            FadeOut(k),
            FadeOut(formula),
            FadeOut(description),
            FadeOut(example_a),
            FadeOut(cancellation),
            run_time=1.0
        )

        # ============================================================
        # RECAP — three identities
        # ============================================================

        title = text(
            "TRZY WZORY. JEDEN CEL.",
            64,
            PAPER,
            SANS,
            "HEAVY"
        )
        title.move_to(UP * 1.65)

        bar = line(0.85, 10.5)

        recap = VGroup(
            MathTex(
                r"(a+b)^2=a^2+2ab+b^2",
                font_size=43
            ),
            MathTex(
                r"(a-b)^2=a^2-2ab+b^2",
                font_size=43
            ),
            MathTex(
                r"a^2-b^2=(a-b)(a+b)",
                font_size=43
            ),
        ).arrange(DOWN, buff=0.38)

        recap.move_to(DOWN * 0.25)

        for row in recap:
            row.set_color(PAPER)

        footer = text(
            "ROZWIJAJ  /  UPRASZCZAJ  /  FAKTORYZUJ",
            27,
            ACCENT,
            MONO
        )
        footer.to_edge(DOWN, buff=0.5)

        takeaway = text(
            "Rozpoznaj wzór — unikaj długiego mnożenia.",
            29,
            MUTED
        )
        takeaway.next_to(footer, UP, buff=0.3)

        self.play(
            Write(title),
            GrowFromCenter(bar),
            run_time=1.5
        )

        self.wait(1.0)

        self.play(
            LaggedStart(
                *[FadeIn(r, shift=UP * 0.12) for r in recap],
                lag_ratio=0.3
            ),
            run_time=3.0
        )

        self.wait(2.0)

        self.play(
            FadeIn(takeaway),
            FadeIn(footer),
            run_time=1.2
        )

        self.wait(5.0)

        self.play(
            FadeOut(title),
            FadeOut(bar),
            FadeOut(recap),
            FadeOut(takeaway),
            FadeOut(footer),
            run_time=1.0
        )
