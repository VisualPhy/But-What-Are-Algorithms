from manim import*
from myutils import*

class s5(MovingCameraScene):
    def construct(self):
        #python -m manim algo_intro_scene.py s


        #shorthands

        sp = self.play
        sw = self.wait
        w = Write
        uw = Unwrite
        c = Create 
        uc = Uncreate
        fi = FadeIn
        fo = FadeOut
        sa = self.add
        ret = ReplacementTransform
        anc = self.camera.frame.animate
        dbt = DrawBorderThenFill
        mt = MathTex

        text = Text("Algorithms")
        rect_points = [text.get_corner(UL)+[-0.2,0.2,0],
                       text.get_corner(UR)+[0.2,0.2,0],
                        text.get_corner(DR)+[0.2,-0.2,0],
                        text.get_corner(DL)+[-0.2,-0.2,0] ]
        rect = Polygon(*rect_points, stroke_width=0, fill_color=TEAL, fill_opacity=0.8).round_corners(radius=0.2)
        text.set_z_index(1)
        rect.set_z_index(0)

        flow_text = Text("flow of logic", slant= ITALIC).next_to(text, DOWN, buff=1).scale(0.8)
        sp(w(text), run_time=1)
        sp(dbt(rect))
        sw(1.5)
        sp(w(flow_text))


        algo_with_box = VGroup(text, rect, flow_text)
        sp(algo_with_box.animate.scale(0.5).shift(UP*2))


        start = StartProcess()
        s1_box = ProcessBox(text="Step 1")
        s1_box.nextto(start, buff=1)
        s2_box = ProcessBox(text="Step 2")
        s2_box.nextto(s1_box.final, buff=1)
        s3_box = ProcessBox(text="Step 3")
        s3_box.nextto(s2_box.final, buff=1)
        end = EndProcess().next_to(s3_box.final, buff=1)

        algo = VGroup(start, s1_box.final, s2_box.final, s3_box.final, end).move_to(ORIGIN).scale(0.7)
        algo.to_edge(DOWN)
        sp(fi(start), run_time=1)
        sp(fi(s1_box.final), run_time=1)
        sp(fi(s2_box.final), run_time=1)
        sp(fi(s3_box.final), run_time=1)
        sp(fi(end), run_time=1)

        
  

        nequals7_text = Text("n=7", slant=ITALIC).scale(0.7)
        sp(w(nequals7_text))

        sp(algo.animate.set_opacity(0.1))
        for i in [s1_box.final, s2_box.final, s3_box.final]:
            if i == s1_box.final:
                sp(i.animate.set_opacity(1), run_time=0.5)
                sp(nequals7_text.animate.move_to(s1_box.final.get_center()).scale(0))
                sp(i.animate.set_opacity(0.1), run_time=0.5)
            else:
                sp(i.animate.set_opacity(1), run_time=0.5)
                sp(i.animate.set_opacity(0.1), run_time=0.5)



        t1 = mt(r"\text{7 is a prime number}").move_to(s3_box.final.get_center())
        sp(GrowFromCenter(t1), t1.animate.move_to(ORIGIN))












        sw(1)
            #python -m manim -pql s5.py s5