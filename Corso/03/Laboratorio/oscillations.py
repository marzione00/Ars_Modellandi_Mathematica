"""Module 03. Exact formulas for the two lakes, cohorts and oscillators."""
from math import atan, cos, exp, expm1, hypot, inf, isclose, log, pi, sin, sqrt

def net(n):
    return .001*(n-200)*(400-n)

def depletion(n):
    if n < 0:
        raise ValueError('Use a nonnegative initial stock.')
    if n >= 200:
        return inf
    return 5*log((400-n)/(2*(200-n)))

def fixed(t,n=250):
    """Stop when the stock first reaches zero. No recruitment or fishing afterwards."""
    if t<0 or n<0:
        raise ValueError('Use nonnegative time and stock.')
    if t>=depletion(n):
        return 0.
    if n in (200,400):
        return float(n)
    # Multiply numerator and denominator by exp(-0.2t) for large time.
    a,b=n-200,(400-n)*exp(-.2*t)
    return (400*a+200*b)/(a+b)

def proportional(t,n=250):
    if min(t,n)<0:
        raise ValueError('Use nonnegative time and stock.')
    return 280*n/(n+(280-n)*exp(-.28*t)) if n else 0.

def slow_passage(excess):
    if excess<=0:
        return inf
    return 2*atan(50*sqrt(.001/excess))/sqrt(.001*excess)

def seedlings(t,delta=0):
    """Difference between the two loss rates, in inverse months."""
    if t<0 or delta<-.4:
        raise ValueError('Use nonnegative rates and time.')
    if delta<-.01:
        return 300*(exp(-.4*t)-exp(-(.4+delta)*t))/delta
    return 300*exp(-.4*t)*(t if delta==0 else -expm1(-delta*t)/delta)

def sinc(x):
    return sin(x)/x if x else 1.

def driven(t,nu=2):
    """Displacement, velocity and energy from rest for x'' + 4x = cos(nu*t)."""
    if nu<0:
        raise ValueError('Use nonnegative angular frequency.')
    a=(nu+2)/2
    b=(nu-2)/2
    slow=t*sinc(b*t)
    x=sin(a*t)*slow/(nu+2)
    v=(a*cos(a*t)*slow+sin(a*t)*cos(b*t))/(nu+2)
    return x,v,.5*v*v+2*x*x

def amplitude(gamma,nu):
    if gamma<=0 or nu<0:
        raise ValueError('Use positive damping and nonnegative angular frequency.')
    return 1/hypot(4-nu**2,2*gamma*nu)

def peak_frequency(gamma):
    if gamma<=0:
        raise ValueError('No bounded resonant response at zero damping.')
    return sqrt(max(0.,4-2*gamma**2))

def check():
    def close(x,y):
        assert isclose(x,y,abs_tol=2e-7,rel_tol=1e-7),(x,y)
    print("THE LAKES   /   Time in years and stock in fish")
    print("time       fixed 150   fixed 250   proportional 250")
    for t in (0,1,depletion(150),5,10,5*log(9),15):
        print(f"{t:6.3f} {fixed(t,150):12.3f} {fixed(t):11.3f} {proportional(t):18.3f}")
    print("Depletion from 150, years",round(depletion(150),6))
    print("First arrival at 350 from 250, years",round(5*log(9),6))
    print("Passage from 350 to 250 at a quota of 91, years",round(slow_passage(1),5))
    close(depletion(150),5*log(2.5))
    close(fixed(5*log(9)),350)
    close(fixed(depletion(150),150),0)
    assert depletion(200)==inf and fixed(0,0)==0 and fixed(1e4,200)==200
    h=1e-5
    for n in (150,200,250,400,480):
        for j in range(1,101):
            t=.04*j
            close((fixed(t+h,n)-fixed(t-h,n))/(2*h),net(fixed(t,n)))
    print("\nLIFE STAGES")
    t=log(3)/.4
    adults=600*(exp(-.2*t)-exp(-.6*t))
    close(adults,1200*exp(-.6*t))
    print(f"Adult maximum {adults:.3f} at {t:.4f} years")
    close(seedlings(2.5),750/exp(1))
    print(f"Seedling peak {seedlings(2.5):.3f} at 2.5 months")
    for delta in (-.15,0,1e-12,.2):
        t=2.5
        close((seedlings(t+h,delta)-seedlings(t-h,delta))/(2*h)+(.4+delta)*seedlings(t,delta),300*exp(-.4*t))
    print("\nOSCILLATOR   /   Position, velocity and energy after ten periods")
    for nu in (1,1.8,1.98,1.999999999,2,2.1):
        x,v,E=driven(10*pi,nu)
        print(f"{nu:12.9f} {x:12.6f} {v:12.6f} {E:12.6f}")
        assert driven(0,nu)==(0,0,0)
        for j in range(101):
            t=j*pi/10
            a,b=driven(t+h,nu),driven(t-h,nu)
            x,v,E=driven(t,nu)
            close((a[0]-b[0])/(2*h),v)
            close((a[1]-b[1])/(2*h)+4*x,cos(nu*t))
            close((a[2]-b[2])/(2*h),v*cos(nu*t))
            if abs(nu-2)>.0001:
                close(x,(cos(nu*t)-cos(2*t))/(4-nu**2))
            if nu==2:
                close(x,t*sin(2*t)/4)
    for n in range(11):
        close(driven(n*pi)[2],(n*pi)**2/8)
    close(driven(10*pi,1.8)[2],0)
    close(driven(10*pi)[1],5*pi)
    print("\nFREQUENCY SWEEP   /   Damping, peak frequency and peak amplitude")
    for gamma in (.1,.4,1,sqrt(2),1.6,2):
        peak=peak_frequency(gamma)
        gain=amplitude(gamma,peak)
        assert all(gain+1e-11>=amplitude(gamma,k/1000) for k in range(4001))
        print(f"{gamma:6.3f} {peak:9.5f} {gain:9.5f}")
    close(amplitude(1,peak_frequency(1)),1/sqrt(12))
    w=pi/6
    print("Seasonal delay in months",round(atan(2*w)/w,4))
    print("All checks passed.")

if __name__=='__main__':
    check()
