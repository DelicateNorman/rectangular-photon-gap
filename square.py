"""Full dual certificates on the polynomial square path."""
from common import *

e,W,l=paths()
a=[F(1)]+[p*z for z in e[1:]]
m=norm2(a)
r=[8*i*x-l*y for i,(x,y) in enumerate(zip(e,a))]
P={(u,v):w*(R(1)/len(orb(j,k))) for (j,k),w in W.items() for u,v in orb(j,k)}
P2={}
for (i,j),c in P.items():
    for (u,v),d in P.items():
        k=pair(i+u,j+v)
        P2[k]=P2.get(k,F(0))+c*d
res=norm2(r)+m*P2[0,0]
A=matrix(a,7)
B=matrix(r,13).transpose()
X=A.transpose()
def remove(q,k):
    """Return (f(p)-f(k))/(p-k)."""
    z=[R(0)]*(q.degree()+1)
    for i in range(q.degree()-1,-1,-1):
        z[i]=q[i+1]+k*z[i+1]
    return F(z)
end=R(0)
intensity=F(0)
sup=R(0)
for j in range(1,18):
    for k in range(j+1):
        s=shift(j,k)*A
        g=fold(X*s)
        key=j,k
        mult=len(orb(j,k))
        if key in W:
            res+=2*W[key]*fold(B*s)
        if key in P2:
            res+=P2[key]*g
        d=g-(1-p)*W.get(key,F(0))*m*(1/(b*mult))
        end+=mult*d(1)**2
        intensity+=mult*remove(d,1)**2
        sup+=mult*sum(abs(c) for c in g.coeffs())
l0=18
q=2*pi*l0**2
tail=16*l0*49*(-q/2+192**2/q).exp()*q**192/factorial(192)
assert q>385 and tail<R("5e-152")
assert (R(385)/18-37*pi).exp()<R(".5")
assert mag(m)<R("1.003") and sup+(1+tail)*mag(m)<R("1.44")
assert mag(sum((8*i+1)*x*x for i,x in enumerate(e)))<R(".151")**2
assert sum(mag(x) for x in W.values())<R("1.084") and mag(l)<R(".041")
assert end.sqrt()+tail*mag(m)<R("1.78e-11")
assert bounds(intensity,24)[1]<R("1.48e-5")**2
assert res(1)<R("2.12e-15")
assert abs(res.derivative()(1))<R("1.1e-13")
assert mag(remove(remove(res,1),1),32)<R("1e-10")
assert bounds(res,24)[1]<R("3.3e-7")**2
print("tail factor",show(tail))
print("state norm",show(mag(m)),"energy dev",show(mag(sum((8*i+1)*x*x for i,x in enumerate(e)))))
print("W infinity",show(sum(mag(x) for x in W.values())),"l",show(mag(l)))
print("intensity upper",show(sup+mag(m)))
print("end",show(end.sqrt()),"slope",show(bounds(intensity,24)[1].sqrt()))
print("operator residual at endpoint",show(res(1).sqrt()))
print("uniform residual",show(bounds(res,24)[1].sqrt()))
print("residual quotient",show(mag(remove(remove(res,1),1),32).sqrt()))
print("residual derivative",show(res.derivative()(1)))
