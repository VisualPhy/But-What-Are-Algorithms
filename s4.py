from manim import*

class s4(MovingCameraScene):
    def construct(self):

        sp = self.play
        sw = self.wait
        w = Write
        uw = Unwrite
        c = Create 
        uc = Uncreate
        fi = FadeIn
        fo = FadeOut
        sa = self.add
        sr = self.remove
        ret = ReplacementTransform
        anc = self.camera.frame.animate
        dbt = DrawBorderThenFill
        mt = MathTex

        comp_icon = ImageMobject("comp_icon")
        code = ImageMobject("code_snippet")
        think = ImageMobject("logic_think").to_edge(RIGHT)
       
        t4 = Text("COMPUTERS").next_to(comp_icon, DOWN)
        sp(w(t4),fi(comp_icon), run_time=1)
        sw(8)
        sp(uw(t4), run_time=1)

        sp(comp_icon.animate.to_edge(LEFT), fi(code), run_time=1)
        sw(1)
        sp(fi(think))

        sw(5)

    
        

        
        sp(fo(*self.mobjects))

        # python -m manim -pql s4.py s4

