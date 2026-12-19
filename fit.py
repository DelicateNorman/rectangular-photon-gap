"""Generate, not certify, polynomial square profiles. Uses trial.json of PC-90241."""
import json, sys
from pathlib import Path
from math import pi
import numpy as np
from scipy.special import eval_genlaguerre,gammaln

source=Path(sys.argv[1])
data=json.loads(source.read_text())
N=192
J=np.arange(0,N+1,4)
h=np.eye(1,len(J))[0]
H=2.*J
A=5.46
orbits=[(j,k) for j in range(1,6) for k in range(j+1) if j*j+k*k<=20]
cnt=np.array([4 if not k or j==k else 8 for j,k in orbits])
y,x=np.meshgrid(J,J)
n=np.maximum(x,y)
m=np.minimum(x,y)
def dis(j,k):
    a=np.sqrt(2*pi)*(j+1j*k)
    q=abs(a)**2
    return np.exp((gammaln(m+1)-gammaln(n+1)-q)/2)*(a**(n-m)).real*eval_genlaguerre(m,n-m,q)
D=np.array([dis(j,k) for j,k in orbits])
base=np.array(data["c"][:N//2+1:2],float)
base/=base[0]
z0=base-h
pot={(j,k):2*r/data['den'] for j,k,r in data['V']}
W0=np.array([pot[x]/(2 if x[0]==x[1] else 1) for x in orbits])
# Fourier orbit weights denote the sum of all coefficients in the orbit.
seed=np.r_[z0[1:],W0,h@(W0@(D@base))]
def equations(a,p):
    v=np.r_[0.,a[:len(J)-1]]
    w=a[len(J)-1:-1]
    lam=a[-1]
    u=h+p*v
    T=np.tensordot(w,D,axes=1)-lam*np.eye(len(J))
    grad=H*v+T@u
    g=D@u
    b=(1-p)/A/cnt
    moment=g@u-b*w*(u@u)
    res=np.r_[grad,moment]
    mat=np.vstack((np.column_stack(((np.diag(H)+p*T)[:,1:],g.T,-u)),
                   np.column_stack((2*p*(g-np.outer(b*w,u))[:,1:],-np.diag(b*(u@u)),np.zeros(len(w))))))
    return res,mat

def solve(p):
    x=seed.copy()
    if p==1:return x
    for i in range(10):
        f,J0=equations(x,p)
        if max(abs(f))<1.e-15:break
        x-=np.linalg.solve(J0,f)
    assert max(abs(equations(x,p)[0]))<1e-12
    return x

def fit(deg,write=False):
    grid=.5-.5*np.cos(np.arange(deg+1)*pi/deg)
    c=np.linalg.solve(np.vander(grid,deg+1,increasing=True),np.array([solve(x) for x in grid]))
    if write:
        den=10**18
        q=[[round(float(x)*den) for x in l] for l in c]
        Path("candidate.json").write_text(json.dumps(dict(den=den,N=N,orbits=orbits,coefs=q),indent=1)+"\n")
    vals=[]
    for p in np.linspace(0,1,201):
        x=np.power(p,np.arange(deg+1))@c
        r=equations(x,p)[0]
        s=r[len(J):]
        vals.append([np.linalg.norm(r[:len(J)]),np.linalg.norm(s*np.sqrt(cnt)),np.linalg.norm(s*np.sqrt(cnt))/max(1.e-7,1-p),sum(abs(x[len(J)-1:-1]))])
    print(deg,np.amax(vals,axis=0),vals[-1][:2])
if __name__=="__main__":
    print(N,orbits)
    for d in [1,2,3,4,5,6,7,8]:
        fit(d,d==6)
