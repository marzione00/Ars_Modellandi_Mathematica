"""Module 03. Exact formulas for the two lakes, cohorts and oscillators."""
from math import atan, cos, exp, expm1, hypot, inf, isclose, isfinite, log, log1p, pi, sin, sqrt

def finite(*values):
    if not all(map(isfinite,values)):
        raise ValueError('Use finite inputs.')

def net(n):
    """Fixed quota while stock remains. At depletion fishing stops."""
    finite(n)
    if n < 0:
        raise ValueError('Use a nonnegative stock.')
    return .001*(n-200)*(400-n) if n else 0.

def depletion(n):
    finite(n)
    if n < 0:
        raise ValueError('Use a nonnegative initial stock.')
    return 5*log1p(.5*n/(200-n)) if n<200 else inf

def fixed(t,n=250):
    """Stock in fish after t years, stopped at the first zero."""
    finite(t,n)
    if t<0 or n<0:
        raise ValueError('Use nonnegative time and stock.')
    if t==0 or n in (200,400):
        return float(n)
    if n<200:
        # Count back from depletion to avoid subtracting nearly equal stocks.
        remaining=depletion(n)-t
        if remaining<=0:
            return 0.
        gain=-expm1(-.2*remaining)
        return 400*gain/(1+gain)
    gain=-expm1(-.2*t)
    scaled=(1-400/n)*gain
    return (1+scaled)/(1/n+scaled/200)

def proportional(t,n=250):
    finite(t,n)
    if t<0 or n<0:
        raise ValueError('Use nonnegative time and stock.')
    if t==0 or not n:
        return float(n)
    # Work in log odds for very small stocks at long horizons.
    if n<140:
        z=log(280-n)-log(n)-.28*t
        return 280/(1+exp(z)) if z<=0 else 280*exp(-z)/(1+exp(-z))
    return 280/(-expm1(-.28*t)+(280/n)*exp(-.28*t))

def assess_survey(count, bound):
    """Fixed and proportional policies at five years from 250 fish."""
    finite(count,bound)
    if min(count,bound)<0:
        raise ValueError('Use a nonnegative reading and bound.')
    return abs(fixed(5)-count)<=bound, abs(proportional(5)-count)<=bound

def slow_passage(excess):
    finite(excess)
    if excess<=0:
        return inf
    scale=sqrt(.001)*sqrt(excess)
    return 2*atan(.05/scale)/scale

def seedlings(t,delta=0):
    """Seedling count at t months with loss rate 0.4 + delta per month."""
    finite(t,delta)
    if t<0 or delta<-.4:
        raise ValueError('Use nonnegative rates and time.')
    # Factor out the slower exponential, whichever rate is smaller.
    factor=-expm1(-abs(delta)*t)/abs(delta) if delta else t
    return 300*exp(-(.4+min(delta,0))*t)*factor

def seedling_peak(delta=0):
    """Time in months. With no losses the supremum is never attained."""
    finite(delta)
    if delta<-.4:
        raise ValueError('Use a nonnegative loss rate.')
    if delta==-.4:
        return inf
    return log1p(delta/.4)/delta if delta else 2.5

def sinc(x):
    return sin(x)/x if x else 1.

def driven(t,nu=2):
    """Displacement, velocity and energy from rest for x'' + 4x = cos(nu*t)."""
    finite(t,nu)
    if nu<0:
        raise ValueError('Use nonnegative angular frequency.')
    a=(nu+2)/2
    b=(nu-2)/2
    slow=t*sinc(b*t)
    x=sin(a*t)*slow/(nu+2)
    v=(a*cos(a*t)*slow+sin(a*t)*cos(b*t))/(nu+2)
    return x,v,.5*v*v+2*x*x

def amplitude(gamma,nu):
    finite(gamma,nu)
    if gamma<=0 or nu<0:
        raise ValueError('Use positive damping and nonnegative angular frequency.')
    return 1/hypot(4-nu**2,2*gamma*nu)

def peak_frequency(gamma):
    finite(gamma)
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
    print("Year-five reading and bound   Fixed fits   Proportional fits")
    for reading,bound in ((280,10),(284,12),(284,13),(284,10)):
        a,b=assess_survey(reading,bound)
        print(f"{reading} +/- {bound}                    {str(a):12s} {b}")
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
    assert net(0)==0 and fixed(10,150)==0
    assert fixed(0,1e20)==1e20 and depletion(1e-14)>0
    assert seedlings(1e6,-.001)==0 and seedling_peak(-.4)==inf
    close(seedlings(2.5),750/exp(1))
    print(f"Seedling peak {seedlings(2.5):.3f} at 2.5 months")
    for delta in (-.15,0,1e-12,.2):
        t=seedling_peak(delta)
        print(f"Exit rate {.4+delta:.13g} per month, peak {seedlings(t,delta):.3f} at {t:.5f} months, arrivals {300*exp(-.4*t):.3f} and exits {(.4+delta)*seedlings(t,delta):.3f} per month")
        close((.4+delta)*seedlings(t,delta),300*exp(-.4*t))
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
    print("After a further quarter period, positions at 41 pi/4")
    for nu in (1.8,2):
        print(f"Frequency {nu:.1f}   position {driven(41*pi/4,nu)[0]:.6f}")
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
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    check()
