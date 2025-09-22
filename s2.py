from manim import*

class s2(MovingCameraScene):
    def construct(self):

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
        sr = self.remove
        ret = ReplacementTransform
        anc = self.camera.frame.animate
        dbt = DrawBorderThenFill
        mt = MathTex



        n1 = MathTex(r"\frac{13}{ }").set_color(YELLOW)

        list_of_divisors = VGroup()
        

        for i in range(2,13):
            divisor = Integer(i)
            list_of_divisors.add(divisor)

        sp(w(n1), run_time=0.5)
       
        list_of_divisors.shift(DOWN*0.7)
        denominator = list_of_divisors.get_center()
        for div in list_of_divisors:
            if div == list_of_divisors[0]:
                sp(div.animate.to_corner(UL), run_time=0.1)
            else:
                sp(div.animate.next_to(list_of_divisors[list_of_divisors.submobjects.index(div)-1], DOWN, buff=0.3), run_time=0.1)

        s = MathTex(r"x_1")
        
        

        t1 = Text("Not Divisible By").to_corner(UR).scale(0.8)
        eql = mt(r"=").next_to(n1).shift(DOWN*0.3)

        sp(w(t1))
        


        for div in list_of_divisors:
            div_value = div.get_value()
            n = 13/div_value
            sp(div.animate.move_to(denominator))
            if div == list_of_divisors[0]:
                sp(w(eql))
                rem_text = mt(r"remainder = ").next_to(div, DOWN)
                sp(w(rem_text))
                answer = DecimalNumber(n).next_to(eql)
                
                rem_value = int(13-int(13/div_value)*div_value)
                rem_value_display = Integer(rem_value).next_to(rem_text)
                sa(answer, rem_value_display)
                sp(div.animate.next_to(t1, DOWN, buff=0.3).set_color(GREEN))
                sr(answer, rem_value_display)
            else:
                answer = DecimalNumber(n).next_to(eql)
                rem_value = int(13-int(13/div_value)*div_value)
                rem_value_display = Integer(rem_value).next_to(rem_text)
                sa(answer, rem_value_display)
                
                
                sp(div.animate.next_to(list_of_divisors[list_of_divisors.submobjects.index(div)-1], DOWN, buff=0.3).set_color(GREEN))
                sr(answer, rem_value_display)
            
        sp(fo(*self.mobjects))
                
                



        t2 = mt(r"remainder \neq 0")
        t3 = mt(r"\Rightarrow 13 \text{ is a PRIME Number}").next_to(t2, DOWN, buff=0.5)
        g1 = VGroup(t2,t3)

        sp(w(t2))
        sp(w(t3))
        sp(uw(g1))


        sw(1)
        


        #python -m manim -pql s2.py s2
        #python -m manim -pqh s2.py s2