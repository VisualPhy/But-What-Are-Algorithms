from manim import* 

class s1(MovingCameraScene):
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
        ret = ReplacementTransform
        anc = self.camera.frame.animate


        final_list = VGroup()  # to store set of numbers like 1 to 10, then 11 to 20 (contains vgroups in it)

        for num_line in range(0,10):
            a1 = [] 
            

            for i in range(num_line*10+1,num_line*10+11,1):
                integer = Text(str(i),font="Book Antiqua")
                a1.append(integer)
            a1_group = VGroup(*a1)
            a1_group.arrange(DOWN)
            a1_group.move_to(ORIGIN)
            final_list.add(a1_group)
           
            
        final_list.arrange(RIGHT, buff=0.6).move_to(ORIGIN).scale(0.8)


            
            
        def hnum(a,b):
            ''' highlight number by setting its opacity as 1, and make sure background intensity is already low
            highlights num 45 when given arguments as 4,5
            '''
            return final_list[a][b-1].animate.set_opacity(1).set_color(TEAL)
        
        def scan_num(a,b, color=TEAL):
            return final_list[a][b-1].animate.set_color(color)
        def de_scan_num(a,b):
            return final_list[a][b-1].animate.set_color(WHITE)
        def focus_num(a,b):
            return anc.move_to(final_list[a][b-1]).scale(0.5)


            

        sp(w(final_list), run_time=1)
        sw(4.5)
        sp(final_list.animate.set_opacity(0.1))

        l0 = [2,3,5,7]
        l1 = [1,3,7,9]
        l2 = [3,9]
        l3 = [1,7]
        l4 = [1,3,7]
        l5 = [3,9]
        l6 = [1,7]
        l7 = [1,3,9]
        l8 = [3,9]
        l9 = [7]
        
        
   
        for j in range(0,10):

            if j == 0:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l0:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)

            if j == 1:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l1:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 2:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l2:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)

            if j == 3:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l3:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 4:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l4:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 5:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l5:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 6:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l6:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 7:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l7:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 8:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l8:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)
            if j == 9:

                for i in range(1,11):
                    sp(hnum(j,i), run_time=0.05)
                    sp(de_scan_num(j,i), run_time=0.05)
                    
                    if i in l9:
                        sp(final_list[j][i-1].animate.set_color(YELLOW), run_time=0.1)

        



        sw(5)

        

        


        #python -m manim  -p --resolution=3840,2160 s1.py s1
        #python -m manim  -pql s1.py s1