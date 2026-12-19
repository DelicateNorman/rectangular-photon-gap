"""Convert both power variables to Bernstein form without sampling."""
from mixed import *

def transform(n,a):
    return M([[R(comb(i,k))/comb(n,k)*a**k if k<=i else R(0)
               for k in range(n+1)] for i in range(n+1)])

def enclosure(poly,deg):
    n=poly.degree()//K
    assert all(poly[i].is_zero() for i in range(poly.degree()+1) if i%K>deg)
    T=M([[poly[i+K*j] for j in range(n+1)] for i in range(deg+1)])
    C=transform(deg,R(1))*T*transform(n,stop).transpose()
    return min(x.lower() for x in C.entries()),max(x.upper() for x in C.entries())
if __name__=="__main__":
    q,res=polys()
    lo,hi=enclosure(q,20)
    l2,h2=enclosure(res,26)
    print("scalar bounds",show(lo),show(hi))
    print("residual squared bounds",show(l2),show(h2))
    assert lo>R(".8003")
    assert h2<R(".359")**2
