from manim import*
from myutils import*

class s7(MovingCameraScene):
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

        start = StartProcess().to_corner(UL, buff=0).scale(0.4)
        p1 = ProcessBox(text="Take input as n")
        p1.nextto(start, buff=0).scale(0.4)
        p2 = ProcessBox(text="Init div=1")
        p2.nextto(p1.final, buff=0).scale(0.4)
        p3 = ProcessBox(text="div+=1")
        p3.nextto(p2.final, buff=0).scale(0.4)
        c1 = ConditionBox(text="n%div = 0")
        c1.nexto(p3.final, DOWN,buff=0).scale(0.4)
        c2 = ConditionBox(text="div < n-1")
        c2.nexto(c1.final, DOWN, buff=0).scale(0.4)
        p4 = ProcessBox(text="print NOT PRIME")
        p4.nextto(c1.final, buff=0).scale(0.4)
        p5 = ProcessBox(text="print PRIME")
        p5.nextto(c2.final, buff=0).scale(0.4)
        end1 = EndProcess().next_to(p4.final, buff=0).scale(0.4)
        end2 = EndProcess().next_to(p5.final, buff=0).scale(0.4)
        l1 = Line(start.get_edge_center(RIGHT), p1.final.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l2 = Line(p1.final.get_edge_center(RIGHT), p2.final.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l3 = Line(p2.final.get_edge_center(RIGHT), p3.final.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l4 = Line(p3.final.get_edge_center(RIGHT), c1.final.get_edge_center(UP),stroke_color=WHITE, tip_length=0.2).add_tip()
        l5 = Line(c1.final.get_edge_center(RIGHT), p4.final.get_edge_center(LEFT),stroke_color=GREEN, tip_length=0.2).add_tip()
        l6 = Line(c1.final.get_edge_center(DOWN), c2.final.get_edge_center(UP),stroke_color=RED, tip_length=0.2).add_tip()
        l7 = Line(c2.final.get_edge_center(RIGHT), p5.final.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l8 = Line(p4.final.get_edge_center(RIGHT), end1.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()
        l9 = Line(p5.final.get_edge_center(RIGHT), end2.get_edge_center(LEFT),stroke_color=WHITE, tip_length=0.2).add_tip()  

        l10 = Line(c1.final.get_edge_center(DOWN),c1.final.get_edge_center(DOWN)+DOWN, stroke_color=RED)  
        
        l11 = Line(c1.final.get_edge_center(DOWN)+DOWN,c1.final.get_edge_center(DOWN)+DOWN+LEFT*2, stroke_color=RED) 
        l12 = Line(c1.final.get_edge_center(DOWN)+DOWN+LEFT*2,p3.final.get_edge_center(DOWN),tip_length=0.2, stroke_color=RED).add_tip()
        l13 = Line(c1.final.get_edge_center(DOWN),c2.final.get_edge_center(UP), stroke_color=RED)  
        l14 = Line(c2.final.get_edge_center(LEFT),c2.final.get_edge_center(LEFT)+LEFT*2, stroke_color=GREEN)  
        l15 = Line(c2.final.get_edge_center(LEFT)+LEFT*2, p3.final.get_edge_center(DOWN), tip_length=0.2, stroke_color=GREEN).add_tip()
        l16 = Line(c2.final.get_edge_center(RIGHT),p5.final.get_edge_center(LEFT), stroke_color=RED,tip_length=0.2).add_tip()
        
      
        t1 = Text("True").scale(0.3).next_to(l5.get_center(), UP*0.2)
        t2 = Text("False").scale(0.3).next_to(l11.get_center(), UP*0.2)
        t3 = Text("False").scale(0.3).next_to(l13.get_center(), RIGHT*0.2).rotate(l13.get_angle())
        t4 = Text("True").scale(0.3).next_to(l14.get_center(), UP*0.2)
        t5 = Text("False").scale(0.3).next_to(l16.get_center(), UP*0.2)
        t6 = Text("div=2", slant=ITALIC).scale(0.5).next_to(p3.final, RIGHT*0.5)


        # 1.51
        sp(fi(start), run_time=0.5)#1.51 1.51.5
        sp(fi(l1), run_time=0.1)#1.51.5 1.51.6

        sw(2.4)

        sp(fi(p1.final))#1.54 1.55

        sw(15) #1.55 2.10
        sp(fi(l2), run_time=0.1)#2.10 2.10.1
        sp(fi(p2.final), run_time=1)#2.10.1 2.11.1

        sw(20.9)

        sp(fi(l3), run_time=0.1) #2.31 2.31.1
        sp(fi(p3.final)) #2.31.1 2.32.1

        sw(7.9)
        sp(w(t6), run_time=0.5) #2.40 2.40.5

        sw(18.5)

        sp(fi(l4), run_time=0.1) #2.59 2.59.1
        sp(fi(c1.final)) #2.59.1 3.00.1

        sw(12.9)
        sp(fi(l5), run_time=0.1) #3.13 3.13.1
        sp(fi(p4.final)) #3.13.1 3.14.1
        
        sw(32.9)
        sp(fi(l6), run_time=0.1) #3.47 3.47.1
        sp(fi(c2.final)) #3.47.1 3.48.1

        sw(9.9)
        sp(fi(l14), fi(l15), run_time=0.1) #3.58 3.58.1

        sw(3.9)
        sp(fi(l16), run_time=0.1) #4.02 4.02.1

        sp(fi(p5.final)) #4.02.1 4.03.1




        sw(8.9) #4.12
        
        #python -m manim s7.py s7 -pql