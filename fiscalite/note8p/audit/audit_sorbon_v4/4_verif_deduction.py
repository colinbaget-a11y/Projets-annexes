# Reconstruction indépendante du coût de la déduction immédiate (50 %), sans lire notre code
import math
g=0.03; tau=0.25; s=0.75
# plan actuel équipements : moyenne linéaire 7 ans (prorata 1/2 an) et dégressif coef 2,25 (prorata 1/2, bascule linéaire)
def lin(n=7):
    d=[0.5/n]+[1/n]*(n-1)+[0.5/n]; return d
def deg(n=7,c=2.25):
    rate=c/n; v=1; d=[]
    for k in range(n+1):
        rest=n-k+0.5 if k>0 else n
        a = v*rate*(0.5 if k==0 else 1)
        if k>0 and v/(n-k+0.5) > a: a=v/(n-k+0.5)
        a=min(a,v); d.append(a); v-=a
        if v<=1e-12: break
    return d
L=lin(); Dg=deg()
eq=[(L[k] if k<len(L) else 0)/2+(Dg[k] if k<len(Dg) else 0)/2 for k in range(max(len(L),len(Dg)))]
log=[1/6,1/3,1/3,1/6]
print('d0 équipements', round(eq[0],4), 'somme', round(sum(eq),4))
def b_eq(e): return 0 if e<2028 else (0.25 if e==2028 else 0.5)
def b_log(e): return 0.5 if e>=2030 else 0
I_eq=lambda e:84.1*(1+g)**(e-2025); I_log=lambda e:0.4*77.5*(1+g)**(e-2025)
def cost(e):  # coût de l'exercice e, euros courants
    c=0
    for I,b,d in [(I_eq,b_eq,eq),(I_log,b_log,log)]:
        c+=tau*s*I(e)*b(e)*(1-d[0])
        for k in range(1,len(d)):
            c-=tau*s*I(e-k)*b(e-k)*d[k]
    return c
for a in [2029,2030,2031,2032,2033,2035,2040]:
    e=a-1; print(a, round(-cost(e)/(1+g)**(a-2025),2))
