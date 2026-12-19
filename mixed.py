"""Uniform bounds for the scalar and residual polynomials."""
from common import *

K=32
s=F([1]).left_shift(K)
stop=R(172)/1000
d=R(85)/100
gam=(1-p)*(2*d*d/(b*(1-stop**2)))
e0,W,l=paths()
P={(u,v):w*(R(1)/len(orb(j,k))) for (j,k),w in W.items() for u,v in orb(j,k)}
D={(0,1):F([R(1)/2]),(0,-1):F([R(1)/2]),(1,0):F([-R(1)/2]),(-1,0):F([-R(1)/2])}

# Even Hermite indices through 194, including the raising step from 192.
M0=194
dim=M0//2+1
def zero():
    return [F(0) for _ in range(dim)]
h=zero()
h[0]=F(1)
e=zero()
e[0::2]=e0
v=zero()
z=zero()
for i,n in enumerate([-2143,825,320,83]):
    v[1+2*i]=F([R(n)/5000])
v[1]+=R(2).rsqrt()
for i,n in enumerate([-3688,-1787,-824,-284,-16,17]):
    z[2+2*i]=F([R(n)/10000])
g=zero()
for i in range(1,11):
    g[i]=(-s)**(i-1)*(-R(comb(2*i,i)).sqrt()/2**i)

def add(*args):
    return [sum(a,F(0)) for a in zip(*args)]
def mult(c,y):
    return [a*c for a in y]
def inner(y,u):
    return sum((x*q for x,q in zip(y,u)),F(0))
def H(y):
    return [x*(4*i+1) for i,x in enumerate(y)]
def L(y):
    assert y[-1].degree()<0
    a=zero()
    for i in range(1,dim):
        c=R(2*i*(2*i-1)).sqrt()
        a[i-1]+=y[i]*c
        a[i]+=y[i-1]*c
    return a
def G(y):
    return add(mult(1+s*s,H(y)),mult(2*s,L(y)),mult(s*s-1,y))

def convolution(a,b):
    out={}
    for (j,k),c in a.items():
        for (u,v),q in b.items():
            key=pair(j+u,k+v)
            out[key]=out.get(key,F(0))+c*q
    return out

jv=add(v,mult(s,z))
r=add(g,mult(p,jv))
u=add(h,mult(p,e))
a=add(u,mult(s,r))
f=add(e,mult(s,jv))
x=add(mult(1-s*s,r),mult(-s,u))
y=mult(2*d,a)
free=add(mult(2,L(e)),mult(s,add(H(e),e)),G(jv),mult(-l,x),mult(-s*gam,a))

def compact(v):
    active=sorted(set(i for q in v for i,c in enumerate(q.coeffs()) if not c.is_zero()))
    return active,M([[q[i] for i in active] for q in v])
def prod(u,v,op):
    i,U=u
    j,V=v
    C=U.transpose()*(op*V)
    z=[R(0)]*(max(i)+max(j)+1)
    for i1,i2 in enumerate(i):
        for j1,j2 in enumerate(j):
            z[i2+j2]+=C[i1,j1]
    return F(z)

def polys():
    Z,X,Y,A=map(compact,(free,x,y,a))
    q=p*inner(f,G(f))-((1-s*s)*l+gam*s*s)*norm2(a)
    res=norm2(free)
    P2=convolution(P,P)
    DP=convolution(P,D)
    D2=convolution(D,D)
    # P, P^2 and D^2 are exchange-even, D and D*P are exchange-odd.
    for j,k in sorted(set(P2)|set(DP)|set(D2)|set(W)|{(1,0)}):
        jk=j,k
        M1=shift(j,k,M0,2)
        if j!=k:
            M2=shift(k,j,M0,2)
            plus=(M1+M2)*R(".5")
            minus=M1-M2
        else:
            plus=M1
        if jk in W:
            q+=(1-s*s)*W[jk]*prod(A,A,plus)
            res+=2*W[jk]*prod(Z,X,plus)
        if jk==(1,0):
            q-=2*s*d*prod(A,A,minus)
            res-=2*prod(Z,Y,minus)
        if jk in P2:
            res+=P2[jk]*prod(X,X,plus)
        if jk in D2:
            res+=D2[jk]*prod(Y,Y,plus)
        if jk in DP and j!=k:
            # DP as an unordered sum vanishes. Take only |first|>=|second|.
            coeff=F(0)
            for (a1,b1),u1 in P.items():
                for (a2,b2),u2 in D.items():
                    if (abs(a1+a2),abs(b1+b2))==jk:
                        coeff+=u1*u2
            res+=2*coeff*prod(X,Y,minus)
    return q.right_shift(2*K),res
