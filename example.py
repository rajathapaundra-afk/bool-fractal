from fractions import Fraction as F
from matrix_audit import weight,check
b=F(10,7)**5
z=1
digits=[]
for i in range(3):
    a,z=divmod(z*b,1)
    digits.append(a)
check(digits==[5,5,3])
for up,t in enumerate([F(1308757,524288),F(654379,262144)]):
    x,y=weight(98,t,up),weight(109,t,up)
    f=5*x+5*x*x+3*x**3+x**3*y
    check(f<1 if up else f>1)
    check(F('2.49625')<t<F('2.49626'))
print('PASS n=3 example',digits)
