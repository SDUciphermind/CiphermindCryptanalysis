#!/usr/bin/env python3
"""Finite checks for Exact Euclidean CVP in 2^(0.776 n + o(n)) Time.

Run from any directory with Python 3.10 or newer, standard library only.

    python3 Verify_CVP_0776.py
    python3 Verify_CVP_0776.py --geometry

The default run checks the seven bounds in Table 1 (pp. 19-20), the
subsidiary scalar inequalities, and the small prime counts in Appendix A.4.
It takes the two geometric bounds in (2) as inputs. All interval endpoints
are computed from the formulas in the paper. No stored results are loaded.

The optional, slower run also checks finite inequalities underlying the
two geometric inputs. All constants and numerical witnesses appear below.
These checks leave the analytic arguments in the paper and the cited work
to mathematical review. This file does not implement the CVP search.

No network, compiler, external data, or writes to disk are required.
"""

import argparse
import hashlib
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, comb, factorial, floor, isqrt, lcm, prod

if not __debug__:
    raise SystemExit("The certificate requires Python assertions.")

# Each interval is a pair of integers in units of 10^(-24).
B = 10**24

def ceildiv(x,y):
    return -(-x//y)

class Box:
    __slots__ = ("lo","hi")
    def __init__(self,x,y=None):
        if y is not None:
            self.lo,self.hi=x,y
        elif isinstance(x,Box):
            self.lo,self.hi=x.lo,x.hi
        else:
            assert isinstance(x,(int,str,F))
            a=F(x)*B
            self.lo,self.hi=a.__floor__(),a.__ceil__()
        assert self.lo<=self.hi
    def __eq__(self,b):
        return isinstance(b,Box) and (self.lo,self.hi)==(b.lo,b.hi)
    def __hash__(self):
        return hash((self.lo,self.hi))
    def __neg__(self):
        return Box(-self.hi,-self.lo)
    def __add__(self,b):
        b=Box(b)
        return Box(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __sub__(self,b):
        return self+(-Box(b))
    def __rsub__(self,b):
        return Box(b)+(-self)
    def __mul__(self,b):
        b=Box(b)
        v=[a*c for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return Box(min(v)//B,ceildiv(max(v),B))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=Box(b)
        assert b.lo>0
        return self*Box(B*B//b.hi,ceildiv(B*B,b.lo))
    def __rtruediv__(self,b):
        return Box(b)/self
    def __lt__(self,b):
        return self.hi<Box(b).lo
    def __gt__(self,b):
        return self.lo>Box(b).hi

def upper(x,y):
    x,y=Box(x),Box(y)
    return Box(max(x.lo,y.lo),max(x.hi,y.hi))

def decimal(a):
    s,d=divmod(abs(a),B)
    return ('-' if a<0 else '')+str(s)+'.'+str(d).zfill(24)

def atan_inv(k):
    z=F(1,k)
    a=sum((-1)**j*z**(2*j+1)/(2*j+1) for j in range(26))
    return Box(Box(a).lo,Box(a+z**53/53).hi)

def ln_reduced(x):
    assert B<=x.lo<=x.hi<=2*B
    z=(x-1)/(x+1)
    s,t=Box(0),z
    for j in range(27):
        s+=t/(2*j+1)
        t=t*(z*z)
    assert F(2,55*3**55)*F(9,8)<F(1,B)
    return 2*s+Box(0,1)

pi=16*atan_inv(5)-4*atan_inv(239)
p2=pi*pi
b2=ln_reduced(Box(2))

@lru_cache(None)
def log_point(k):
    a=F(k,B)
    assert a>0
    j=0
    while a<1:
        a*=2
        j-=1
    while a>=2:
        a/=2
        j+=1
    return j+ln_reduced(Box(a))/b2

def log(x):
    return Box(log_point(x.lo).lo,log_point(x.hi).hi)

@lru_cache(None)
def exp_point(k):
    assert k>=0
    if k>=60*B:
        assert F(27,10)**60>B
        return Box(0,1)
    x=-Box(k,k)/128
    t=s=Box(1)
    for j in range(1,25):
        t=t*x/j
        s=s+t
    s=Box((s+t*x/25).lo,s.hi)
    assert s.lo>0
    for _ in range(7):
        s=s*s
    return s

def negexp(x):
    return Box(exp_point(x.hi).lo,exp_point(x.lo).hi)

A,c,M,eps,omega,t,V,v0=map(Box,("0.25001","0.776","0.08533",
                                 "0.00001","0.000001","1.91","5.5","1.05"))
kappa=t/V
scale=negexp(2*omega)

@lru_cache(None)
def U(z):
    """Equation (5). The logarithm in log() is base two."""
    y=scale*z
    w=upper(y,p2/y)
    return upper(0,log(pi/y)/2)+pi*M*negexp(upper(0,w-pi)/(2*p2*M))/(2*b2)

@lru_cache(None)
def lower(a):
    """Phi in (6), with the geometric tail bounded starting at j=5."""
    assert 32*scale*p2/a>pi and 2*negexp(32*scale/(2*M*a))<"0.5"
    return (log(pi/a)/2-eps-sum(2**j*U(2**j*p2/a) for j in range(5))
            -64*U(32*p2/a))

@lru_cache(None)
def J(v):
    """The parity bound in Section 4.1."""
    return sum(U(2**j*v)/(2**j) for j in range(1,6))+U(64*v)/32

def s(v):
    return -upper(-v,-t)

# The four enclosures in Section 7.1, evaluated at the two endpoints.
# The returned bounds hold on the whole closed interval [u,w].
def cell(u,w):
    au,aw=(u+s(u))/2,(w+s(w))/2
    alpha=b2*upper(0,c-lower(aw))/au
    X=(kappa*w*A+upper(0,s(w)-kappa*u)*alpha)/(2*b2)
    C=1-c+log(pi/(2*s(u)))/2+eps+2*X+J(u)/2
    D=w*A/(2*b2)-(c-lower(au))/2
    return C,D

def check_cvp():
    assert Box("1.00000781")/(4*scale)<A and 12*M>"1.02386798"
    assert omega/b2<eps and 1<v0<t<V
    assert lower(v0)>"0.7858" and c<"0.7858"
    Q=U(2*p2/t)
    initial=U(p2/(4*t))
    pilot=log(pi)/2+Box("0.17")+eps-c+(t+1)*A/(2*b2)
    assert Q<"0.002703" and initial<"0.654422" and initial+2-4*Box("0.70")<"-0.1"
    assert U(p2/(t+1))<"0.166699" and pilot<"0.744560"
    assert c+t*A/(2*b2)<"1.14" and U(v0/4)<3
    assert Box(".75")*b2>".5" and Box(".5")+(Box(".75")*b2-Box(".5"))/(2*b2)<".52"
    assert negexp(pi/4)>Box(".2")*Box("2.1")
    e=negexp(2*pi)
    assert 1+2*e/(1-e)<"1.01"
    assert Box("5.77")*b2<20 and (1+2*kappa)*Box(".382")<".66"
    assert 2*Box(".382")<".77" and c>".77"
    # Bisect until both strict interval tests on page 19 hold.
    todo=[(v0,t,0),(t,V,0)]
    cells=[]
    while todo:
        u,w,d=todo.pop()
        assert u.lo==u.hi and w.lo==w.hi and u.lo<w.lo
        C,D=cell(u,w)
        if C+Q<c-Box(".00012") and D<".382":
            cells.append((u.lo,w.hi,d,(C+Q).hi,D.hi))
        else:
            assert d<30
            mid=(u+w)/2
            todo.extend([(u,mid,d+1),(mid,w,d+1)])
    cells.sort()
    assert cells[0][0]==v0.lo and cells[-1][1]==V.hi
    assert all(a[1]==b[0] for a,b in zip(cells,cells[1:]))
    assert len(cells)==91 and max(z[2] for z in cells)==10
    assert all((r-l)*(2**d)==(t.lo-v0.lo if r<=t.lo else V.lo-t.lo)
               for l,r,d,_,_ in cells)
    assert any(r==t.lo for l,r,_,_,_ in cells)
    Cmax,Dmax=max(z[3] for z in cells),max(z[4] for z in cells)
    assert Cmax<Box(".775851").lo and Dmax<Box(".358768").lo
    print("Section 7.1, pages 19-20. The geometric inputs are given in (2).")
    print("Checked", len(cells), "closed intervals. Maximum depth", max(z[2] for z in cells))
    print("Phi(1.05) >=", decimal(lower(v0).lo), "> 0.785800")
    print("Initial dual mass exponent <=", decimal(initial.hi), "< 0.654422")
    print("Pilot dual mass exponent <=", decimal(U(p2/(t+1)).hi), "< 0.166699")
    print("Pilot exponent <=", decimal(pilot.hi), "< 0.744560")
    print("Q0 <=", decimal(Q.hi), "< 0.002703")
    print("max D_hat <=", decimal(Dmax), "< 0.358768")
    print("max (C_hat + Q0) <=", decimal(Cmax), "< 0.775851")
    print("PASS  Table 1 and subsidiary scalar inequalities")


def check_primes():
    # Appendix A.4, page 30. Independently count the primes in each range.
    def prime(n):
        return all(n % d for d in range(2, isqrt(n)+1))
    counts = [sum(map(prime, range(2**j, 2**(j+1)))) for j in range(5, 16)]
    assert counts == [7, 13, 23, 43, 75, 137, 255, 464, 872, 1612, 3030]
    assert all(4*(j+1)*n >= 2**j for j, n in enumerate(counts, 5))
    print("PASS  Appendix A.4, prime counts for j = 5 through 15", flush=True)


# Optional numerical checks for equation (2), page 5.
#
# Source of the numerical witnesses, reformatted as integers in this file:
# Thijs Laarhoven, The Shapira-Weiss conjecture holds for all dimensions
# n <= 10^5, Hexagon 2612.01886v2, December 14, 2026, Section 7.4 and
# Appendix B. https://hexagonmath.org/2612.01886v2
# Numerical witnesses adapted under CC BY 4.0.
# https://creativecommons.org/licenses/by/4.0/
#
# The second-moment calculation checks the scalar inequalities for the
# transport argument. For the radius, we check an alternative linear
# induction and an integer Fourier subdivision using the same weights.
# The subdivision counts depend on the arithmetic and splitting rule.
# Q denotes the exact rational type in these routines.
Q = F


def check_transport():
    """Finite transport inequalities for the moment input of Theorem 18."""
    L = Q('0.115482365')
    c = Q('0.688279')
    GRID = 10**32


    def floorq(y):
        return Q((y * GRID).__floor__(), GRID)


    def ceilq(y):
        return -floorq(-y)


    @lru_cache(None)
    def ex(y):
        """exp(y) bracket, |y| <= 12."""
        assert abs(y) <= 12
        if y < 0:
            low, high = ex(-y)
            return floorq(1/high), ceilq(1/low)
        t = s = Q(1)
        for k in range(1, 101):
            t = t * y / k
            s += t
        return floorq(s), ceilq(s + 2*t*y/101)


    def loglow(y):
        z = (y-1)/(y+1)
        assert abs(z) < 1
        s = sum(2*z**j/j for j in range(1, 111, 2))
        return floorq(s - 2*abs(z)**111/(111*(1-z*z)))


    def add(*a):
        return [sum(p[j] for p in a if j < len(p))
                for j in range(max(len(p) for p in a))]


    def mul(p, q):
        out = [Q(0)] * (len(p) + len(q) - 1)
        for i, v in enumerate(p):
            for j, w in enumerate(q):
                out[i+j] += v*w
        return out


    def scale(a, p):
        return [a*x for x in p]


    def positive(p, length):
        """Exact Bernstein check with common-denominator integer de Casteljau steps."""
        n = len(p)-1
        base = [Q(x)*length**k/comb(n, k) for k, x in enumerate(p)]
        denom = lcm(*(t.denominator for t in base))
        terms = [int(t*denom) for t in base]
        bern = [sum(terms[j]*comb(i, j) for j in range(i+1)) for i in range(n+1)]
        def check(row, d):
            if min(row) > 0:
                return d, 1, Q(min(row), denom << (d*n))
            assert min(row[0], row[-1]) > 0 and d < 28, (row[0], row[-1], d)
            left, right = [], []
            for i in range(n+1):
                left.append(row[0] << (n-i))
                right.append(row[-1] << (n-i))
                row = [u+v for u,v in zip(row, row[1:])]
            da, na, ma = check(left, d+1)
            db, nb, mb = check(right[::-1], d+1)
            return max(da, db), na+nb, min(ma, mb)
        return check(bern, 0)


    def stencil():
        data = TRANSPORT
        unit = data['denominator']
        assert unit == 10**9
        b = [Q(x, unit) for x in data['derivatives']]
        rows = [[Q(x, unit) for x in line] for line in data['rows']]
        assert len(b) == 31 and len(rows) == 19 and b == sorted(b) and b[0] > 0
        u = [Q(-10), Q(-9), Q(-8)]
        for end, count in [(-4,5), (-2,5), (-1,5), (0,10), (Q(9,20),5)]:
            step = (end-u[-1])/count
            u.extend([u[-1]+step*i for i in range(1,count+1)])
        b = [b[0],b[0]]+b
        H = [Q(0)]
        for i in range(32):
            H.append(H[i]+(b[i]+b[i+1])*(u[i+1]-u[i])/2)
        H = [x-H[u.index(0)]+Q('0.068721968') for x in H]
        assert H[u.index(0)] == Q('0.068721968')
        theta = b[0]**2
        segments = []
        for i in range(32):
            hi = u[i+1]-u[i]
            s = (b[i+1]-b[i])/hi
            assert 0 < hi <= 1 and s >= 0
            hp = [H[i], b[i], s/2]
            vp = [b[i]**2-2*b[i]*s+2*s*s, 2*s*(b[i]-s), s*s]
            # theta(u_i+z) <= V(z) + alpha*exp(-z)
            alpha = theta-vp[0]
            segments.append((u[i],hi,hp,vp,alpha))
            theta = ceilq(sum(x*hi**j for j,x in enumerate(vp))
                          + max(alpha*y for y in ex(-hi)))
        return rows, u, b, H, theta, segments


    def cases(rows):
        m0, a0, p0, _, _ = rows[0]
        assert m0 == Q(9,10) and rows[-1][0] == Q(8,5)
        # Concavity in m for the first fixed triple.
        assert -2*L**2 >= -2*L**2*(m0-1)**2-a0*m0-p0*m0**2/3
        for (m,a,p,_,v),(m2,a2,p2,_,v2) in zip(rows,rows[1:]):
            dm, da, dp = m2-m, a2-a, p2-p
            assert dm > 0 and min(v,v2,p,p2) > 0
            cap = (-(4*L*L+2*min(p,p2)/3)*dm*dm - 2*da*dm
                   - 4*min(m*dp,m2*dp)*dm/3 - dp**2/(2*max(p,p2)**2))
            assert cap <= 2*(v+v2) or (cap-2*(v+v2))**2 < 16*v*v2
        for m, a, p, d, v in rows:
            yield (c-2*L**2*(m-1)**2-a*m-d*L-p*m*m/3+loglow(p)/2-v,
                   Q(2), d, Q(0), a+d*L, -p/6)
        q, p, M = 1+6*L**2, Q(7,10), Q(8,5)
        yield (c+(1-p)*M*M/3+loglow(p)/2+2*L*L/q, 2/q, -4*L/q,
               4*L/q, -4*L*L/q, 2*L*L/q-Q(1,2)+(1-p)/6)


    ORDER = 24
    TPS = {r: [Q(r**j, factorial(j)) for j in range(ORDER+1)] for r in (-1,1,2)}


    def finite(case, seg):
        D,A,B,C,E,F = case
        u,h,H,V,alpha = seg
        q = add(scale(C,H), [E])
        q1 = [min(a*t for t in ex(u)) for a in q]
        q2 = min(F*t*t for t in ex(u))
        # z >= 0 permits independent lower rounding of polynomial coefficients.
        # For 0 <= z <= 1 the three Taylor remainders are bounded by
        # 8 |r|^25 / 25! (e^2 < 8). Keep the actual coefficients.
        error = 8*(sum(map(abs,q1)) + abs(q2)*2**(ORDER+1) + abs(alpha))/factorial(ORDER+1)
        p = add([D+u-error, Q(1)], scale(A,mul(H,H)), scale(B,H), scale(-1,V),
                mul(q1,TPS[1]),scale(q2,TPS[2]),scale(-alpha,TPS[-1]))
        return positive(p,h)


    def tails(case, u, b, H, theta):
        D,A,B,C,E,F = case
        # For r = -10-u >= 0, both exponential multipliers are negative.
        assert C >= 0 and C*H[0]+E < 0 and F < 0
        a = ex(-10)[1]
        left = [H[0],-b[0]]
        p = add([D-10-b[0]**2+E*a+F*a*a, Q(-1)], scale(B+C*a,left),
                scale(A,mul(left,left)))
        assert len(p) == 3 and min(p) > 0
        # y=exp(u-u_*) >= 1. Homogenize using x=(y-1)/(y+1) in [0,1).
        hs, bs = H[-1]-b[-1], b[-1]
        e = ex(u[-1])
        coeff = [D+u[-1]+A*hs**2+B*hs,
                 2*A*hs*bs+B*bs+min(t*(C*hs+E) for t in e),
                 A*bs**2-bs**2/3+min(t*C*bs for t in e)+min(F*t*t for t in e)]
        inverse = bs**2/3-theta
        num, den = [Q(1),Q(1)], [Q(1),Q(-1)]
        logpoly = [Q(2,j) if j%2 else Q(0) for j in range(16)]
        p = mul(mul(den,den),mul(num,logpoly))
        for i,w in enumerate([inverse]+coeff):
            term = [w]
            for j in range(3):
                term = mul(term,num if j < i else den)
            p = add(p,term)
        return positive(p,Q(1))


    def run_transport():
        rows,u,b,H,theta,segments = stencil()
        finite_checks, tail_checks = [], []
        for case in cases(rows):
            tail_checks.append(tails(case,u,b,H,theta))
            for seg in segments:
                finite_checks.append(finite(case,seg))
        # Machin's identity. Even count => last term has a minus sign.
        def atan(x,count):
            return sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(count))
        pi_low = 16*atan(Q(1,5),24)-4*atan(Q(1,239),9)
        pi_high = 16*atan(Q(1,5),25)-4*atan(Q(1,239),10)
        cl, ch = ex(2*c-2)
        B1, B2 = floorq(6*cl/pi_high), ceilq(6*ch/pi_low)
        assert 1 < B1 < B2 < Q('1.02386798')
        def info(tests):
            return dict(tests=len(tests), max_depth=max(t[0] for t in tests),
                        leaves=sum(t[1] for t in tests),
                        min_scaled_margin_floor_1e30=int(min(t[2] for t in tests)*10**30))
        out = dict(check='PASS', interpolations=18, left_tails=20, finite=info(finite_checks),
                   right_tails=info(tail_checks), B_scale=GRID,
                   B_lower=int(B1*GRID),B_upper=int(B2*GRID))
        return out

    result = run_transport()
    assert result["finite"]["tests"] == 640
    assert result["right_tails"]["tests"] == 20
    assert Q(result["B_upper"],result["B_scale"]) < Q("1.02386798")
    print("PASS  Transport inequality on 640 intervals, both tails and 18 interpolations", flush=True)


def check_cover():
    """Check the induction constants and Fourier inequalities for the radius."""
    P, K = 96879013007, 96903408783   # Original constants in the printed Fourier inequality.
    D=Q(49729000000016224,49729)
    pilo,pihi=Q('3.14159265358'),Q('3.14159265359')
    scale=1<<58


    def pi_check():
        def arc(n,k):
            return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k))
        assert pilo < 16*arc(5,16)-4*arc(239,7) < 16*arc(5,17)-4*arc(239,8) < pihi


    def root_hi(x,m):
        l,u=0,10**15
        while u>l+1:
            a=(u+l)//2
            if Q(a,10**14)**m<x:
                l=a
            else:
                u=a
        assert Q(u,10**14)**m >= x
        return Q(u,10**14)


    def blich(m):
        """Upper bound for G_m^m, cancelling the half-integral gamma."""
        if m%2==0:
            return (2/pilo)**m * factorial(1+m//2)**2
        a=Q(prod(range(1, m+4, 2)),2**((m+3)//2))
        return (2/pilo)**(m-1)*2*a*a


    def induction():
        # Write s for the squared dual minimum and use h*(s**(1/h)-1)
        # on each of four intervals. Convexity in log(s) reduces the tests
        # to endpoints, with a split at 1/H. For s > 2.5, the last retained
        # block has rank at least 18. k is the slope in 12 M - n <= k (n - R).
        # The intersection with the Fourier bound then gives the excess err.
        k,b,p=Q('.032'),Q('4.15'),Q('7')
        H=1-k*(b-1)
        eta=b/(b-1)
        F=1+k*(1+eta)
        smax=Q('3.936')
        radius=Q('2.5')
        assert 1/(1-Q('.02386798')/k)<smax<b
        assert H<k*b*p and (1+k)/(1+p)<k*b
        assert all(blich(i)<Q('3.3')**i for i in range(2,18))
        low=[(Q(1),Q('1.5'),1),(Q('1.5'),Q(2),3),
             (Q(2),radius,5),(radius,Q('3.3'),8)]
        tests=[]
        for lo,hi,h in low:
            for i in range(1,h):
                assert blich(i+1)**h < lo**(i*(h+1))
            for s in sorted({lo,hi} | ({1/H} if lo<=1/H<=hi else set())):
                r=1/s
                u=h*(root_hi(s,h)-1)
                if s==1:
                    assert u==0
                else:
                    tests.append(2-2*r-u)
                if h==8:
                    continue
                tests.append(1+k-r+max(0,H-r)-F*u)
                if h==1:
                    # F*(s-1) - (1+k)(2-1/b)*(1-r)
                    assert F*hi < (1+k)*(2-1/b)
                else:
                    tests.append(2*(1+k)*(1-r)-k*p*r*r/b-F*u)
        # Squared scales t <= 1.20 when the dual minimum squared exceeds 2.5.
        t=Q('1.20')
        assert smax < t**8
        for i in range(1,8):
            assert blich(i+1)*smax < radius**(i+1)*t**i
        assert t-1-(1+k)*2*(t-1)/(t+1)<k*(1-1/radius)
        for s in (radius,smax):
            tests.append(2*(1+k)*(1-1/s)-k*p/(s*s*b)-F*18*(root_hi(s,18)-1))
        assert min(tests)>Q('.006')
        assert k*(3*D-P) < K
        err=k*(K-P)/(K+k*P)
        assert err < Q('.00000781')
        return {'positive_tests':len(tests),'min_margin_lower':str(min(tests)),
                'cover_excess_upper':str(err),
                'upper_times_1e14':ceil(err*10**14)}


    def exp_pair(x):
        assert 0<=x<=3
        s=t=Q(1)
        for i in range(1,51):
            t=t*x/i
            s+=t
        return s,s+2*t*x/51


    def attenuation(h):
        x=Q(h*h,100000)
        a,b=exp_pair(x)
        return floor(scale/b),ceil(scale/a)


    def input_rows():
        src = FOURIER
        assert hashlib.sha256(src.encode('ascii')).hexdigest()==(
            'a95b553221cdf04b22c762c59369344cf1c0d49c9271892fbb8bdad1b07bb233')
        rows = [(i,int(k),int(j),int(b)) for i,k,j,b in
                (line.split() for line in src.splitlines())]
        H,L,C=([t[1:] for t in rows if t[0]==name] for name in 'HIC')
        assert [len(H),len(L),len(C)]==[324,8,71]
        assert all(1<=k<223 and j>0 and w>0 for k,j,w in H)
        assert all(1<=k<=116 and 0<=j<=116 and j%k==0 and w>0 for k,j,w in C)
        assert D==sum(Q(4*k*(223-k),223**2)*w for k,j,w in H)
        def cmin(j):
            r=Q(j,100000)
            z=r/(pihi**3)
            sq=Q(isqrt(floor(z*2**140)),2**70)
            return 6*sq-3*r/(pilo**2)
        cost=(6/pilo**2*sum(w*Q(j,100000) for _,j,w in H)
              -sum(w*cmin(j) for _,j,w in L)
              +6/pilo**2*sum(w*(Q(1,k*k)-(Q(1,j*j) if j else 0)) for k,j,w in C))
        assert cost<K
        base=3*D-2*sum(w for _,_,w in H)-sum(w for _,_,w in L)-P
        out=[(base.numerator,base.denominator)]
        out.extend((k,j,w,scale) for k,j,w in H)
        out.extend((0,j,w,floor(scale*exp_pair(Q(3*j,400000))[0])) for _,j,w in L)
        def cap(h):
            return sum(w*((k==h)-(j==h)) for k,j,w in C)
        out.extend((*attenuation(h),cap(h)) for h in range(1,547))
        out.extend([(0,attenuation(547)[1],0),(0,attenuation(1)[1],0)])
        return ''.join(' '.join(map(str,r))+'\n' for r in out), floor((K-cost)*10000)


    pi_check()
    results = induction()
    assert results["positive_tests"] == 21
    data, margin = input_rows()
    assert margin > 2960
    print("PASS  Covering inequalities and Fourier weights", flush=True)
    print("Checking both phase signs and the continuous Fourier domains...", flush=True)
    rect = check_fourier(data)
    assert rect["parallel"] == 420650 and rect["total"] == 2372431
    assert rect["min_margin_floor_2pow30"] > 0
    print("PASS  Fourier bound on", rect["total"], "rectangles including",
          rect["parallel"], "parallel rectangles")
    print("Covering excess upper bound", results["cover_excess_upper"], "< 0.00000781")


def check_fourier(data):
    """Check the Fourier rectangles of Laarhoven, 2612.01886v2, §4.3 and
    Appendix B. Input is the integer text prepared by input_rows(). All
    arithmetic is integral. Python's signed right shift rounds down, so
    -((-a) >> k) rounds up even when a is not a multiple of 2**k.
    """
    from functools import lru_cache
    from operator import mul

    if not __debug__:
        raise SystemExit("Run Python without -O.")
    XB, TB, DB, WB, N = 58, 30, 23, 18, 222
    X, T = 1 << XB, 1 << TB
    rows = [tuple(map(int, line.split())) for line in data.splitlines()]
    assert len(rows) == 1 + 332 + 548
    num, den = rows[0]
    assert num > 0 and den > 0
    base = num * X // den
    terms = rows[1:333]
    # Collect only x-independent factors. Every term retains its own
    # directed rounding before aggregation into a frequency.
    oscillating, positive = [], []
    powers = {0, 1}
    for index, (k, j, b, f) in enumerate(terms):
        assert 0 <= k <= N and 1 <= j < 61000
        assert 1 <= b < 1 << 40 and X <= f < 2*X
        assert (index < 324) == (k != 0)
        jj = max(0, j-2)
        powers.update((j, jj))
        if k:
            oscillating.append((k-1, j, jj, 2*b, 2*b*j*(j-1), 2*b*(4*k*k+2*k)))
            # x-power, Chebyshev and coefficient rounding losses.
            base -= 2*b*(j+2*k*k) + 2*(X >> WB)
        else:
            positive.append((j, jj, b, f, b*j*(j-1)))
    assert sum(row[2] for row in terms) < 1 << 41

    # Record the original low-bit-first exponentiation order. The value
    # for a non-power of two multiplies its lower bits by the highest bit
    # last. Reuse these exact intermediate integers for all the exponents.
    for j in tuple(powers):
        while j > 1:
            top = 1 << (j.bit_length()-1)
            powers.add(top)
            j -= top
            powers.add(j)
    powers.update(1 << i for i in range(max(powers).bit_length()))
    index = {j: i for i, j in enumerate(sorted(powers))}
    plan = []
    for j in sorted(powers)[2:]:
        high = 1 << (j.bit_length()-1)
        a = high if high != j else j//2
        plan.append((index[a], index[j-a]))
    oscillating = [(k, index[j], index[jj], j, fac, ux, uy)
                   for k, j, jj, fac, ux, uy in oscillating]
    positive = [(index[j], index[jj], j, b, f, ux)
                for j, jj, b, f, ux in positive]

    @lru_cache(maxsize=2048)
    def column(x, parallel):
        assert 0 <= x <= X
        pw = [X, x]
        for a, b in plan:
            pw.append((pw[a]*pw[b]) >> XB)
        weights = [0]*N
        constant, mx, my = base, 0, 0
        shift, pad = XB-DB, (1 << (XB-DB))-1
        for k, i, ii, j, fac, ux, uy in oscillating:
            v = pw[i]
            mx += ux*((pw[ii]+j+pad) >> shift)
            my += uy*((v+j+pad) >> shift)
            weights[k] += (fac*v) >> (XB-WB)
        for i, ii, j, b, f, ux in positive:
            mx += (ux if parallel else 2*ux)*((pw[ii]+j+pad) >> shift)
            constant += b*((pw[i]*(X if parallel else f)) >> XB)
        assert mx < 1 << 101 and my < 1 << 101
        return mx, my, constant, tuple(weights)

    @lru_cache(maxsize=2048)
    def phase(y):
        assert 0 <= y <= T
        a, b = T*T, y*y
        c1 = X*(a-b)//(a+b)
        c = [X, c1]
        twice = 2*c1
        limit = X+2*N*N
        for k in range(2, N+1):
            u = ((twice*c[-1]) >> XB) - c[-2]
            assert -limit <= u <= limit
            c.append(u)
        # The two signs change precisely the odd frequencies.
        plus = tuple(c[1:])
        c[1::2] = [-z for z in c[1::2]]
        return tuple(c[1:]), plus

    @lru_cache(maxsize=131072)
    def value(x, y, parallel, sign):
        _, _, constant, weights = column(x, parallel)
        cosines = phase(y)[sign == 1]
        return constant + (sum(map(mul, weights, cosines)) >> WB)

    def error(a, b, k):
        # Apply ceil(a*b/2^k) twice, without combining the two roundings.
        assert a >= 0 and 0 <= b <= (1 << k)
        once = -((-a*b) >> k)
        assert once >= 0
        return -((-once*b) >> k)

    leaves, max_x, max_y = 0, 0, 0
    minimum = 1 << 122

    def visit(a, b, c, d, ac, ad, bc, bd, dx, dy):
        nonlocal leaves, minimum, max_x, max_y
        assert dx <= XB+2 and dy <= TB+2
        h, t = b-a, d-c
        mx, my, _, _ = column(b, parallel)
        ex, ey = error(mx, h, XB), error(my, t, TB)
        if ex+ey < 1 << 90:
            bound = (ex+ey) << (XB-DB-3)
            margin = min(ac, ad, bc, bd) + correction - bound
            if margin > 0:
                leaves += 1
                if leaves % 500000 == 0:
                    print("  Verified", leaves, "rectangles", flush=True)
                minimum = min(minimum, margin)
                max_x = max(max_x, dx)
                max_y = max(max_y, dy)
                return
        if h >= 2 and (t < 2 or ex >= ey):
            m = a+h//2
            mc, md = value(m, c, parallel, sign), value(m, d, parallel, sign)
            visit(a, m, c, d, ac, ad, mc, md, dx+1, dy)
            visit(m, b, c, d, mc, md, bc, bd, dx+1, dy)
        else:
            assert t >= 2
            m = c+t//2
            am, bm = value(a, m, parallel, sign), value(b, m, parallel, sign)
            visit(a, b, c, m, ac, am, bc, bm, dx, dy+1)
            visit(a, b, m, d, am, ad, bm, bd, dx, dy+1)

    for i, (a, b, offset) in enumerate(rows[333:], 1):
        assert 0 <= a <= b <= X and -10**10 <= offset <= 10**10
        parallel, correction = (i < 548), offset*X
        for sign in (-1, 1):
            visit(a, b, 0, T, value(a, 0, parallel, sign),
                  value(a, T, parallel, sign), value(b, 0, parallel, sign),
                  value(b, T, parallel, sign), 0, 0)
        if i in (100, 200, 300, 400, 500, 547):
            print("  Checked", i, "of 547 parallel frequency ranges", flush=True)
        if i == 547:
            parallel_count = leaves
    assert 0 < minimum < 1 << 120
    result = dict(parallel=parallel_count, total=leaves, max_depth_x=max_x,
                  max_depth_phase=max_y,
                  min_margin_floor_2pow30=min(minimum >> (XB-30), 1 << 61))
    value.cache_clear()
    phase.cache_clear()
    column.cache_clear()
    return result


# Integer slopes and interpolation witnesses. Divide each entry by 10**9.
TRANSPORT = {
    "denominator": 10**9,
    "derivatives": [
        131173996, 142964978, 151201007, 163424797, 178357466,
        198868818, 211420256, 226015927, 243670484, 264616205,
        291245439, 306831807, 324146661, 343998510, 366337475,
        392475120, 406943035, 422406992, 439131266, 457204235,
        476756948, 497969064, 520977236, 546013526, 573121421,
        602735175, 632077916, 663892149, 698547248, 735999427,
        776844169,
    ],
    "rows": [
        [900000000, 0, 1228574000, -796276000, 9000000],
        [930000000, -553106853, 1095389480, -109492269, 1163141],
        [940000000, -603634041, 1056322770, -58602945, 293813],
        [950000000, -640013888, 1023603509, -24466083, 6451],
        [952500000, -644921405, 1018728918, -20086750, 3051],
        [955000000, -645855090, 1017717943, -19291188, 3346],
        [960000000, -647953840, 1015344326, -17542820, 3299],
        [965000000, -649528635, 1013445694, -16293530, 3314],
        [970000000, -651896419, 1010212336, -14579118, 3286],
        [975000000, -653710234, 1007544228, -13356612, 3254],
        [980000000, -655033138, 1005417001, -12552675, 3275],
        [985000000, -657140041, 1001634005, -11443361, 3106],
        [990000000, -658937774, 997821297, -10718732, 3121],
        [993750000, -659676926, 996110266, -10501380, 2246],
        [997500000, -663125215, 988182739, -9482454, 13761],
        [1005000000, -670417199, 972197735, -7260260, 107334],
        [1020000000, -685211968, 941217589, -2621841, 579988],
        [1200000000, -867010857, 658257072, 65426551, 34580670],
        [1600000000, -1543291023, 344935217, 469494110, 309656281],
    ],
}

# The H, I, C families supply two indices and an integer weight per term.
FOURIER = """H	1	7	11370740124
H	2	5	4033662482
H	2	19	8325228042
H	3	3	226779737
H	3	7	2113733133
H	3	12	1444295681
H	3	35	7827229468
H	4	3	482578631
H	4	7	503452534
H	4	24	3278006679
H	4	53	7564463989
H	5	2	34682730
H	5	7	946112496
H	5	62	2262714974
H	5	70	8655306372
H	6	3	260952442
H	6	12	541699494
H	6	89	7543601998
H	6	101	3007462290
H	7	4	213436154
H	7	7	152035115
H	7	121	11631245790
H	8	3	110241594
H	8	12	205984479
H	8	138	513754740
H	8	158	10426933275
H	9	3	75386977
H	9	7	36606983
H	9	12	51485650
H	9	174	2483018455
H	9	200	9160510832
H	10	3	14959300
H	10	7	95864983
H	10	209	31645219
H	10	237	11142787715
H	11	3	28759648
H	11	12	35224446
H	11	287	11386325962
H	12	7	33352321
H	12	301	2041351340
H	12	342	9269247105
H	13	3	4454990
H	13	12	9239122
H	13	353	3344147860
H	13	401	1714522799
H	13	438	6163111653
H	14	3	706105
H	14	12	7438604
H	14	410	2866134108
H	14	465	8369030028
H	15	471	651268008
H	15	534	10373768408
H	16	535	1489389105
H	16	607	9704228202
H	17	604	262324533
H	17	686	10776567879
H	18	769	11075708077
H	19	755	1187171337
H	19	857	9720615278
H	20	837	206382134
H	20	949	10654865414
H	21	922	407007087
H	21	1046	10492851472
H	22	1148	10711261461
H	23	1255	10755800594
H	24	1367	10504137524
H	25	1483	10638937879
H	26	1604	10341715846
H	27	1730	10085907963
H	27	1891	384512085
H	28	1860	6937115049
H	28	2034	3475313770
H	29	1996	10296248287
H	30	2136	8605104455
H	30	2335	1710799291
H	31	2280	8204396566
H	31	2493	1908332600
H	32	2430	8815821934
H	32	2656	1408281501
H	33	2584	8388027572
H	33	2825	1652591663
H	34	2743	10099320083
H	35	2907	7317733199
H	35	3178	2703680270
H	36	3075	6325728406
H	36	3362	3645447596
H	37	3248	7080429393
H	37	3551	2888180413
H	38	3426	3816306653
H	38	3746	6033590275
H	39	3609	5728772575
H	39	3946	4285402510
H	40	3797	6303748092
H	40	4150	3274594297
H	41	3989	3380695643
H	41	4361	6596576563
H	42	4186	8858881526
H	42	4576	570344082
H	43	4796	9865122286
H	44	4594	5418854923
H	44	5022	4115976048
H	45	4805	3101686199
H	45	5253	6318461987
H	46	5021	2108968769
H	46	5489	7738254586
H	47	5242	3584313225
H	47	5730	5494281795
H	48	5977	9699425417
H	49	5697	7519495526
H	49	6228	1344803596
H	50	6485	9591180008
H	51	6172	5868672124
H	51	6747	3371239743
H	52	7014	9194676873
H	53	6665	7300563323
H	53	7287	1989184701
H	54	6919	3971714896
H	54	7564	4784508599
H	55	7847	9476048717
H	56	8135	9092233604
H	57	8428	9051934839
H	58	8726	9267882860
H	59	9030	8697752806
H	60	9339	9350470241
H	61	9652	8572495480
H	62	9972	9162256216
H	63	10296	8936961192
H	64	10625	8744221097
H	65	10960	9089413875
H	66	11300	4311671548
H	66	12395	4403413337
H	67	11916	9525889183
H	68	12274	8527951418
H	69	12638	9307073631
H	70	13006	8665593838
H	71	13381	9090675202
H	72	13760	8957329583
H	73	14145	8920970131
H	74	14535	9212283845
H	75	14931	8635969080
H	76	15332	9089892861
H	77	15738	8414648137
H	78	16149	9006085056
H	79	16566	8455011246
H	80	16988	9126745321
H	81	17415	8663283128
H	82	17848	8672181997
H	83	18286	8587544060
H	84	18729	8731074063
H	85	19178	9013089009
H	86	19632	8609961177
H	87	20091	9152341885
H	88	20556	8493938679
H	89	21025	9349199241
H	90	21501	8489801479
H	91	21981	9293712471
H	92	20424	6680660220
H	92	22467	1261091710
H	93	20871	3167176314
H	93	22958	5539960356
H	94	21322	5016735723
H	94	23454	3749930679
H	95	21778	7716738064
H	96	22239	8582830167
H	97	22705	8054439046
H	98	23175	8316299964
H	99	23651	8185653172
H	100	24131	8015094369
H	101	24616	8836934880
H	102	25106	8669768428
H	103	23040	2315572018
H	103	25600	6444354706
H	104	23490	7141686471
H	105	23944	2582598252
H	105	26604	6220433184
H	106	24402	8048960969
H	107	24865	7560174944
H	108	25332	8472825872
H	109	25803	7681633340
H	110	26278	8630995637
H	111	26758	7746180641
H	112	26758	8310923676
H	113	26278	8122449884
H	114	25803	7766907350
H	115	25332	7798427046
H	116	24865	6982489254
H	117	24402	6968477721
H	118	23944	243353362
H	118	26604	7495690449
H	119	23490	2643580072
H	119	26100	4852605728
H	120	25600	7283069540
H	121	25106	7268170434
H	122	24616	6995956286
H	123	24131	6968901385
H	124	23651	6763803152
H	125	23175	6602421136
H	126	22705	6411318320
H	127	22239	5950272473
H	128	21778	53712280
H	128	23956	6785862500
H	129	23454	6759079360
H	130	22958	6320798349
H	131	20424	1381674664
H	131	22467	4895227436
H	132	21981	5948713485
H	133	21501	6110643601
H	134	21025	5896314466
H	135	20556	5959716489
H	136	20091	5683325672
H	137	19632	5684659999
H	138	19178	5557421864
H	139	18729	5396287643
H	140	18286	5114241331
H	141	17848	5135982705
H	142	17415	5057315374
H	143	16988	4871343504
H	144	16566	4857488911
H	145	16149	4566678282
H	146	15738	4624742724
H	147	15332	4500819555
H	148	14931	4301029780
H	149	14535	4480365566
H	150	14145	3957934807
H	151	13760	4294851458
H	152	13381	4004236982
H	153	13006	3951352571
H	154	12638	4148594679
H	155	12274	3445148422
H	156	11916	4317242762
H	157	11300	3152698734
H	158	10960	4033411903
H	159	10625	3355574722
H	160	10296	3625872492
H	161	9972	3530727371
H	162	9652	3199295070
H	163	9339	3508523179
H	164	9030	3005920764
H	165	8726	3378878651
H	166	8428	3066373476
H	167	8135	3111075831
H	168	7847	3047629508
H	169	7564	2901762979
H	170	7287	3019867113
H	171	7014	2717420320
H	172	6747	2922661472
H	173	6485	2629075884
H	174	6228	2773033679
H	175	5977	2634687530
H	176	5242	480353950
H	176	5730	2109943996
H	177	5021	2489098618
H	178	4805	2290488420
H	179	4594	2450444173
H	180	4387	2124892772
H	181	4186	2343572530
H	182	3989	2005299225
H	183	3797	2123273015
H	184	3609	1957829290
H	185	3426	1936904774
H	186	3248	1878635653
H	187	3075	883304604
H	187	3362	986728205
H	188	2907	1153432037
H	188	3178	738849104
H	189	2999	1790099181
H	190	2584	1042476769
H	190	2825	751658078
H	191	2430	1652912116
H	192	2280	1024440437
H	192	2493	673741099
H	193	2136	1623279805
H	194	1996	1563675035
H	195	1860	1543401647
H	196	1730	1445167061
H	197	1604	1452867571
H	198	1483	1311354583
H	199	1367	1328683080
H	200	1255	1250796395
H	201	1148	1135904850
H	202	1046	1208430215
H	203	949	972512244
H	204	755	648873897
H	204	857	447129731
H	205	678	316653304
H	205	769	531141822
H	206	604	404065544
H	206	686	566629789
H	207	535	780319615
H	208	471	173860850
H	208	534	599798118
H	209	410	361600867
H	209	508	491167901
H	210	3	1847483
H	210	353	576075332
H	211	7	7485286
H	211	301	273141699
H	211	342	507871049
H	212	3	7617357
H	212	287	491712457
H	213	7	22969391
H	213	209	592100245
H	214	3	11316614
H	214	7	10367233
H	214	174	223480046
H	214	200	176419867
H	215	3	9172680
H	215	12	48983153
H	215	138	378965603
H	216	3	4624367
H	216	7	46442240
H	216	121	333862415
H	217	3	18587398
H	217	12	68583583
H	217	77	194311876
H	218	7	97966102
H	218	70	219538635
H	219	7	108676044
H	219	53	73410728
H	220	3	18684249
H	220	12	147231665
H	220	35	31908072
H	221	5	93196598
H	222	6	72118332
I	1	1	74961608
I	1	6	5122352038
I	1	7	7557532237
I	1	670	113932436
I	1	3008	671153044
I	1	4962	307549686
I	1	36747	1686964780
I	1	60619	1652118330
C	1	3	678269828
C	1	4	134526491
C	1	5	63769676
C	1	6	14907890
C	1	7	5590587
C	1	8	6063185
C	1	9	4581909
C	1	10	6566850
C	1	11	1860313
C	1	12	400176
C	2	4	111048000
C	14	0	351033
C	14	28	357480
C	15	30	761585
C	16	0	72310
C	16	32	219182
C	26	52	47662
C	28	56	119160
C	34	0	131967
C	34	68	43261
C	35	70	304584
C	36	72	326506
C	37	0	300540
C	38	0	216866
C	39	78	99262
C	45	0	142854
C	46	0	319869
C	47	0	197583
C	47	94	155080
C	48	96	427041
C	49	98	372060
C	50	100	273756
C	51	102	114044
C	52	104	565
C	58	116	158040
C	59	0	238736
C	60	0	367900
C	61	0	417015
C	62	0	419665
C	63	0	468052
C	64	0	363071
C	65	0	370190
C	66	0	216864
C	67	0	107807
C	74	0	76781
C	75	0	257714
C	76	0	380302
C	77	0	416379
C	78	0	526159
C	79	0	323630
C	80	0	137027
C	84	0	70928
C	85	0	123926
C	86	0	145583
C	87	0	304513
C	88	0	379469
C	89	0	372998
C	90	0	353367
C	91	0	234220
C	92	0	96263
C	96	0	21316
C	107	0	49330
C	108	0	141282
C	109	0	265283
C	110	0	303477
C	111	0	277780
C	112	0	179830
C	113	0	228782
C	114	0	270461
C	115	0	231801
C	116	0	278424
"""


def main():
    parser = argparse.ArgumentParser(description="Verify the finite bounds in Exact Euclidean CVP.")
    parser.add_argument("--geometry", action="store_true",
                        help="also run the slower numerical checks for the two inputs in (2)")
    args = parser.parse_args()
    check_cvp()
    check_primes()
    if args.geometry:
        check_transport()
        check_cover()
    print("PASS")


if __name__ == "__main__":
    main()
