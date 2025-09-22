from manim import*
from myutils import*

class s8(MovingCameraScene):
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
        l6 = Line(c1.final.get_edge_center(DOWN), c2.final.get_edge_center(UP),stroke_color=WHITE, tip_length=0.2).add_tip()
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
        sa(start, p1.final,p2.final,p3.final,p4.final,p5.final,c1.final,c2.final,l1,l2,l3,l4,l5,l7,l10,l13,l14,l15,l16,t1,t3,t4,t5)

        scene1 = VGroup(start, p1.final,p2.final,p3.final,p4.final,p5.final,c1.final,c2.final,l1,l2,l3,l4,l5,l7,l10,l13,l14,l15,l16,t1,t3,t4,t5)


        sp(scene1.animate.set_opacity(0.1), run_time=0.1)

        # 4.12
        sp(start.animate.set_opacity(1), run_time=0.5)#4.12 4.12.5
        sp(l1.animate.set_opacity(1), run_time=0.1)#4.12.5 4.12.6

        sw(1.4)
        sp(p1.highlight()) #4.14 4.15

        sw(1) #4.15 4.16

        sp(p1.change_text("n=7")) #4.16 4.17

        sw(3)

        sp(l2.animate.set_opacity(1), run_time=0.1) #4.20 4.20.1
        sp(p2.highlight()) #4.20.1 4.21.1

        sw(0.9) #4.21.1 4.22
        sp(l3.animate.set_opacity(1), run_time=0.1) #4.22 4.22.1
        
        sp(p3.highlight(), run_time=0.5) #4.22.1 4.22.6
        sp(p3.change_text("div=2"), run_time=0.5) #4.22.6 4.23.1

        sw(0.9) #4.23.1 4.24

        sp(l4.animate.set_opacity(1), run_time=0.1) #4.24 4.24.1
        sp(c1.highlight(), run_time=0.5) #4.24.1 4.24.6
        sp(c1.change_text(r"7%2 = 0?"), run_time=0.5) #4.24.6 4.25.1
       
        sw(2.9) #4.25.1 4.28
        
        sp(l13.animate.set_opacity(1), run_time=0.1) #4.28 4.28.1
        sp(c2.highlight())  #4.28.1 4.29.1
        sp(c2.change_text(r"2 < 7-1?"), run_time=0.5)   #4.29.1 4.29.6
        sp(c2.change_text(r"2 < 6?"), run_time=0.5)   #4.29.6 4.30.1

        sw(3.9) #4.30.1 4.34

        sp(l14.animate.set_opacity(1), l15.animate.set_opacity(1), run_time=0.1) #4.34 4.34.1
        sp(c1.dehighlight(), c2.dehighlight(), l4.animate.set_opacity(0.1), l13.animate.set_opacity(0.1), l14.animate.set_opacity(0.1), l15.animate.set_opacity(0.1))

        for i in range(3,7):
            if i == 6:
                sp(p3.change_text(f"div={i}"), run_time=0.1)
                sp(l4.animate.set_opacity(1), run_time=0.1)
                sp(c1.highlight(), run_time=0.1)
                sp(c1.change_text(f"7%{i} = 0?"), run_time=0.1)
                sp(l13.animate.set_opacity(1), run_time=0.1)
                sp(c2.highlight(), run_time=0.1)
                sp(c2.change_text(f"{i} < 6?"), run_time=0.1)
                sp(l16.animate.set_opacity(1), run_time=0.1)
                sp(p5.highlight(), run_time=0.1)
                break

            sp(p3.change_text(f"div={i}"), run_time=0.1)
            sp(l4.animate.set_opacity(1), run_time=0.1)
            sp(c1.highlight(), run_time=0.1)
            sp(c1.change_text(f"7%{i} = 0?"), run_time=0.1)
            sp(l13.animate.set_opacity(1), run_time=0.1)
            sp(c2.highlight(), run_time=0.1)
            sp(c2.change_text(f"{i} < 6?"), run_time=0.1)
            sp(l14.animate.set_opacity(1), l15.animate.set_opacity(1), run_time=0.1)
            sp(c2.dehighlight(), c1.dehighlight(), l4.animate.set_opacity(0.1), l13.animate.set_opacity(0.1), l14.animate.set_opacity(0.1), l15.animate.set_opacity(0.1), run_time=0.1)
            


        
        


        sw(20)
       

        #python -m manim -pql s8.py s8
