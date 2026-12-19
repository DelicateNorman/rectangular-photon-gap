"""Shared real polynomial arithmetic. All interval operations are outward."""
import json
from math import comb,factorial
from functools import lru_cache
from flint import arb as R, arb_poly as F, arb_mat as M, ctx

if not __debug__:
    raise RuntimeError("enable assertions")
ctx.prec=512
p=F([0,1])
b=R(546)/100
pi=R.pi()
def norm2(w):
    return sum((x*x for x in w),F(0))

def pieces(q,n=8):
    """Power coefficients -> Bernstein coefficients on each cell."""
    d=q.degree()
    for i in range(n):
        t=q(F([R(i)/n,R(1)/n]))
        yield [sum((t[j]*comb(k,j)/comb(d,j) for j in range(k+1)),R(0))
               for k in range(d+1)] or [R(0)]

def bounds(q,n=8):
    a=[y for x in pieces(q,n) for y in x]
    return min(z.lower() for z in a),max(z.upper() for z in a)
def mag(q,n=8):
    a,c=bounds(q,n)
    return max(-a,c)
def show(s,n=9):
    return s.str(n)
def orb(j,k):
    return {(a*x,b*y) for x,y in [(j,k),(k,j)] for a in [-1,1] for b in [-1,1]}
def pair(j,k):
    return (max(abs(j),abs(k)),min(abs(j),abs(k)))

def paths():
    with open("path.json") as fp: v=json.load(fp)
    assert v["N"]==192 and v["den"]==10**18
    modes=[tuple(x) for x in v["orbits"]]
    assert modes==[(j,k) for j in range(1,6) for k in range(j+1) if j*j+k*k<=20]
    assert len(v["coefs"])==7
    assert all(len(w)==48+len(modes)+1 and all(type(i)==int for i in w) for w in v["coefs"])
    arr=[F(list(w))*(R(1)/v["den"]) for w in zip(*v['coefs'])]
    return [F(0)]+arr[:48],dict(zip(modes,arr[48:-1])),arr[-1]

def matrix(w,d):
    return M([[q[i] for i in range(d+1)] for q in w])
def fold(A):
    q=[R(0)]*(A.nrows()+A.ncols()-1)
    for i in range(A.nrows()):
        for j in range(A.ncols()):
            q[i+j]+=A[i,j]
    return F(q)

def shift(j,k,N=192,stride=4):
    """Real part on the even Hermite indices 0,stride,...,N."""
    assert stride in (2,4) and N%stride==0
    if (j,k)==(0,0):
        S=M(N//stride+1,N//stride+1)
        for i in range(S.nrows()): S[i,i]=1
        return S
    q=2*pi*(j*j+k*k)
    S=M(N//stride+1,N//stride+1)
    u,v=1,0
    f=(-q/2).exp()
    for d in range(0,N+1,stride):
        scale=f*u
        a,l=R(0),R(1)
        for n in range(N-d+1):
            if n%stride==0:
                i=(n+d)//stride
                z=n//stride
                S[i,z]=S[z,i]=scale*l*root(n,d)
            a,l=l,((2*n+1+d-q)*l-(n+d)*a)/(n+1)
        for _ in range(stride):
            u,v=u*j-v*k,u*k+v*j
        f*=(2*pi)**(stride//2)
    return S

@lru_cache(None)
def root(n,d):
    return (R(factorial(n))/factorial(n+d)).sqrt()
