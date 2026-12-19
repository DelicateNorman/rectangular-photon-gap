"""Independent floating check on real cells. No displacement matrix, orbit convolution,
Laguerre functions, Bernstein conversion or truncation of the squeezed Gaussian.
Only the input polynomial and the final comparison use data from the other computation.
"""
import json
from pathlib import Path
import numpy as np

def grid(n,edge):
    x=(np.arange(n)+.37)/n-.5
    y=(np.arange(n)+.23)/n-.5
    ell=np.arange(-edge,edge+1)
    f=x[:,None]+ell
    A=np.pi*f*f
    X=np.sqrt(np.pi)*f
    # Each profile or H-profile is built in the spatial coordinate.
    H=[np.exp(-A/2)]
    H.append(np.sqrt(2)*X*H[0])
    for i in range(1,192):
        H.append((np.sqrt(2)*X*H[i]-np.sqrt(i)*H[i-1])/np.sqrt(i+1))
    sectors=[np.exp(np.pi*1j*ell[:,None]*y)*(ell%2==j)[:,None] for j in (0,1)]
    def Z(w):
        return np.array([w@mat for mat in sectors])
    def ip(v,w):
        return np.vdot(v,w).real/n**2
    def power(v):
        return np.sum(abs(v)**2,axis=0)
    def norm(v):
        return np.sqrt(ip(v,v))
    def wave(c):
        return sum(v*H[i] for i,v in c.items())
    def act(c):
        return sum((2*i+1)*v*H[i] for i,v in c.items())
    def cosine(a,h):
        return np.cos(2*np.pi*a*h)
    def sym(j,k):
        return (np.outer(cosine(j,x),cosine(k,y))+np.outer(cosine(k,x),cosine(j,y)))/2
    C=cosine(1,x)[:,None]-cosine(1,y)[None,:]
    path=json.loads(Path("path.json").read_text())
    values=np.array(path['coefs'],float)/path['den']
    v={2:1/np.sqrt(2)-.4286,6:.165,10:.064,14:.0166}
    z={4:-.3688,8:-.1787,12:-.0824,16:-.0284,20:-.0016,24:.0017}
    rows=[]
    for p in [.0625,.2,.5,.78,.95,1.]:
        data=np.polynomial.polynomial.polyval(p,values)
        u={0:1.}
        u.update({4*(j+1):p*b for j,b in enumerate(data[:48])})
        W=sum(w*sym(j,k) for (j,k),w in zip(path["orbits"],data[48:-1]))
        point=1+p*data[-1]
        a=wave(u)
        Ha=act(u)
        Ua=Z(a)
        sq=Z(Ha)+(p*W-point)*Ua
        m=ip(Ua,Ua)
        defect=power(Ua)-m*(1+(1-p)*W/5.46)
        assert norm(sq)/p<3.3e-7 and norm(defect)<1.78e-11+1.48e-5*(1-p)
        if p==1.:print("endpoint",n,edge,norm(sq),norm(defect))
        for s in [.0125,.054,.123,.172]:
            scale=(1+s)/(1-s)
            xi=scale**.25*np.exp(-A*scale/2)/(1-s*s)**.25
            extra=wave(v)+s*wave(z)
            g=a-H[0]+s*p*extra
            Hg=Ha-H[0]+s*p*(act(v)+s*act(z))
            # H_t=exp(-t)H+(exp(t)-exp(-t)) pi f^2
            b=g+xi
            Hb=Hg/scale+(scale-1/scale)*A*g+xi
            b=Z(b)
            gamma=2*.85**2*(1-p)/5.46/(1-.172**2)
            S=(1-s*s)*(Z(Hb)+(p*W-point)*b)+(2*s*p*.85*C-p*gamma*s*s)*b
            q=(ip(b,S)-ip(Ua,sq))/(p*s*s)
            r=(norm(S-sq)/(p*s))**2
            rows.append((p,s,q,r))
    return np.array(rows)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    small=grid(48,19)
    large=grid(72,25)
    print("mesh difference",np.max(abs(small-large),axis=0))
    assert np.max(abs(small-large))<1.e-8
    from mixed import polys,K
    q,r=polys()
    def coefficients(a):
        f=np.zeros((K,a.degree()//K+1))
        for i,c in enumerate(a.coeffs()):
            f[i%K,i//K]=float(c.mid())
        return f
    approx=np.array([np.polynomial.polynomial.polyval2d(large[:,0],large[:,1],coefficients(a)) for a in [q,r]]).T
    print("24 full vs truncated differences",np.max(abs(large[:,2:]-approx),axis=0))
    print("sample ranges",np.min(large[:,2:],axis=0),np.max(large[:,2:],axis=0))
    assert np.max(abs(large[:,2:]-approx))<1.e-7
