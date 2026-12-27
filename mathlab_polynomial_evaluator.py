"""Polynomials as coefficient lists, highest degree first."""
def evaluate(c,x):
    r=0.0
    for coef in c: r=r*x+coef
    return r
def add(a,b):
    n=max(len(a),len(b)); a=[0]*(n-len(a))+a; b=[0]*(n-len(b))+b
    return [x+y for x,y in zip(a,b)]
def multiply(a,b):
    out=[0.0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out
def derivative(c):
    n=len(c)-1; return [c[i]*(n-i) for i in range(n)] or [0]
def integral(c):
    n=len(c)-1; return [c[i]/(n-i+1) for i in range(len(c))]+[0]
def fmt(c):
    terms=[]; n=len(c)-1
    for i,coef in enumerate(c):
        if coef==0: continue
        p=n-i; terms.append(f"{coef:g}" + (f"x^{p}" if p>1 else "x" if p==1 else ""))
    return " + ".join(terms).replace("+ -","- ") or "0"
def bisect(c,lo,hi,tol=1e-10):
    flo=evaluate(c,lo)
    for _ in range(200):
        mid=(lo+hi)/2; fm=evaluate(c,mid)
        if abs(fm)<tol: return mid
        if flo*fm<0: hi=mid
        else: lo,flo=mid,fm
    return (lo+hi)/2
def newton(c,x0,tol=1e-12):
    d=derivative(c); x=x0
    for _ in range(100):
        dx=evaluate(c,x)/evaluate(d,x); x-=dx
        if abs(dx)<tol: break
    return x

if __name__=="__main__":
    p=[1,-6,11,-6]  # (x-1)(x-2)(x-3)
    print("p(x) =",fmt(p)); print("p(0),p(1.5),p(4) =",[evaluate(p,x) for x in (0,1.5,4)])
    print("p'(x) =",fmt(derivative(p))); print("integral =",fmt(integral(p)))
    print("(x-1)(x-2) =",fmt(multiply([1,-1],[1,-2])))
    print("Roots via bisection:",[round(bisect(p,a,b),8) for a,b in [(0,1.5),(1.5,2.5),(2.5,4)]])
    print("Newton root from 3.5:",round(newton(p,3.5),10))
    print("Definite integral 0..3:",round(evaluate(integral(p),3)-evaluate(integral(p),0),6))
