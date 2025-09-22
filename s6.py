from manim import*
from myutils import*

class s6(MovingCameraScene):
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

        start1 = StartProcess().to_corner(UL).scale(0.5)
        p1 = ProcessBox(text="Take input as n").nextto(start1, buff=0.4).scale(0.5)
        
        c1 = ConditionBox(text="Prime?").nexto(p1, buff=0.4).scale(0.5)
        p2 = ProcessBox(text="print PRIME").nextto(c1, buff=0.8).scale(0.5)
        p3 = ProcessBox(text="print NOT PRIME").nextto_to(c1, DOWN, buff=0.8).scale(0.5)
        end1 = EndProcess().next_to(p2, buff=0.4).scale(0.5)
        end2 = EndProcess().next_to(p3, buff=0.4).scale(0.5)

        l1 = Line(start1.get_edge_center(RIGHT), p1.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l2 = Line(p1.get_edge_center(RIGHT), c1.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l3 = Line(c1.get_edge_center(RIGHT), p2.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l4 = Line(c1.get_edge_center(DOWN), p3.get_edge_center(UP),stroke_color=WHITE, tip_length=0.2).add_tip()
        l5 = Line(p2.get_edge_center(RIGHT), end1.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l6 = Line(p3.get_edge_center(RIGHT), end2.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()


        
        

        sp(fi(start1))
        sp(fi(l1), run_time=0.3)

        sp(fi(p1))
        sw(3)
        sp(fi(l2), run_time=0.3)
        
        sp(fi(c1))
        sp(fi(l3), run_time=0.3)
        
        sp(fi(p2))
        sp(fi(l4), run_time=0.3)
        sp(fi(p3))
        sp(fi(l5), run_time=0.3)
        sp(fi(end1))
        sp(fi(l6), run_time=0.3)
        sp(fi(end2))
        sw(1)

        

        ##sp(fi(s2_box.final))
        #sp(fi(s3_box.final))
        #sp(fi(s4_box.final))
        #sp(fi(end1))
        #sp(fi(end2))

        # python -m manim -pql s6.py s6

        
        