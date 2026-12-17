class Solution:
    def solveEquation(self, equation):
        def parse(s):
            x=0
            num=0
            sign=1
            i=0
            while i<len(s):
                if s[i]=='+':
                    sign=1
                    i+=1
                elif s[i]=='-':
                    sign=-1
                    i+=1
                else:
                    j=i
                    while j<len(s) and s[j].isdigit():
                        j+=1
                    val=int(s[i:j]) if j>i else 1
                    if j<len(s) and s[j]=='x':
                        x+=sign*val
                        i=j+1
                    else:
                        num+=sign*val
                        i=j
            return x,num

        left,right=equation.split('=')
        a,b=parse(left)
        c,d=parse(right)

        x=a-c
        val=d-b

        if x==0:
            return "Infinite solutions" if val==0 else "No solution"

        return "x="+str(val//x)