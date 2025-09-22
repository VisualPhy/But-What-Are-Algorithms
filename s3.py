from manim import*

class s3(MovingCameraScene):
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

        n1 = Integer(1517).set_color(YELLOW)
        
        t1 = MathTex(r"\frac{1517}{ }").set_color(YELLOW)
        eql = MathTex(r"=").next_to(t1).shift(DOWN*0.3)
        rem_text = mt(r"remainder = ").shift(DOWN*1.5)
        sp(w(t1), w(eql), w(rem_text))

        for i in range(2,38):
            
            div = Integer(i).next_to(n1, DOWN)
            div_value = div.get_value()
            result_value = 1517/i
            result_display = DecimalNumber(result_value).next_to(eql)
            rem_value = int(1517-int(1517/div_value)*div_value)
            rem_value_display = Integer(rem_value).next_to(rem_text)
            sa(div, result_display, rem_value_display)
            sw(3/(i+7))
            if i == 37:
                sp(rem_text.animate.set_color(GREEN),rem_value_display.animate.set_color(GREEN))
                sw(2)
                sp(fo(*self.mobjects))
            else:
                sr(div, result_display, rem_value_display)

            

        
        

        t2 = mt(r"\Rightarrow \text{1517 is }  not \text{ PRIME}")
        sp(w(t2))
        sp(uw(t2))

        t3 = Text("More Efficient Way?")

        sp(w(t3))
        sp(uw(t3))



        sw(1)

        #python -m manim  -pql s3.py s3#
    #python -m manim  -pqh s3.py s3