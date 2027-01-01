/* One investigation for each meeting. All quantities are calculated locally.
   Rows are [label, value, ...]. Keep the unrounded quantities for decisions. */
'use strict';
window.AMM_PRACTICALS = (() => {
  const {exp,log,sqrt,abs,hypot,sin,cos,PI}=Math;
  const f=(x,n=2)=>(abs(x)<.5*10**(-n)?0:x).toFixed(n).replace('-','−');
  const cmp=(x,eps=1e-10)=>abs(x)<eps?0:Math.sign(x);
  const fraction=x=>1/(1+exp(-x));
  const stock=t=>600*fraction(t-log(3));
  const model=(title,page,question,controls,presets,run,reason)=>
    ({title,page,question,controls,presets,run,reason});
  const result=(headers,rows,conclusion)=>({headers,rows,conclusion});
  const pair=(rows,msg)=>result(['Quantity','Value'],rows,msg);
  return [
    model('Rotating a unit square',7,
      'Multiply each vertex by a + bi. What happens to the area when you change the sign of b? Try setting both components to zero.',
      [['Real part a',-5,5,1,3],['Imaginary part b',-5,5,1,4]],
      [['Conjugate',3,-4],['Quarter turn',0,1],['Zero',0,0]],
      (a,b)=>{
        const area=a*a+b*b;
        return pair([['Image of 1','('+a+', '+b+')'],['Image of i','('+(-b)+', '+a+')'],['Side length',f(hypot(a,b))],['Area',area]],
          area?'The sides are perpendicular. The inverse multiplier has coordinates ('+f(a/area,4)+', '+f(-b/area,4)+').':'All four vertices coincide. There is no inverse.');
      },
      'The two side vectors are (a, b) and (−b, a). Their determinant is a² + b². Conjugation of the multiplier reverses the angle of rotation and preserves this determinant.'),
    model('When is escape certain?',61,
      'Start at zero and iterate z ↦ z² + c on the real axis. Does reaching 2 in absolute value settle the question?',
      [['Parameter c',-2,2,.01,-2],['Maximum steps',1,40,1,8]],
      [['Other boundary',2,8],['Two-cycle',-1,8],['Slow escape',.26,40]],
      (c,k)=>{
        const rows=[[0,'0.0000']];
        let z=0;
        for(let j=1;j<=k;j++){
          z=z*z+c;
          rows.push([j,f(z,4)]);
          if(abs(z)>2)break;
        }
        const msg=abs(z)>2?'Escape at step '+(rows.length-1)+'. The modulus is strictly greater than 2.':
          c===-2&&k>=3?'The exact orbit reaches 2 and stays there.':
          c===-1&&k>=2?'The orbit returns to zero after two steps. The pair repeats.':
          c===0?'Zero is a fixed point.':'The test has found no escape in this many steps. The finite record alone is inconclusive.';
        return result(['Step','Iterate'],rows,msg);
      },
      'For |c| ≤ 2 and r = |z| > 2, the next modulus exceeds 2 by at least (r − 2)(r + 2). The bound gives no growth guarantee at equality. Calculations use unrounded floating-point iterates.'),
    model('Two models, one initial slope',3,
      'Both populations start at 150. Compare N′ = 0.75N with N′ = N(1 − N/600). When can one census distinguish them if each reading has a known error bound?',
      [['Time in years',0,2,.05,1],['Error bound in fish',0,35,1,16]],
      [['At the start',0,16],['Half a year',.5,16],['Less precision',1,17]],
      (t,e)=>{
        const a=150*exp(.75*t),b=stock(t);
        return result(['Law','Fish','Possible reading'],[['Exponential',f(a),f(a-e)+' to '+f(a+e)],['Logistic',f(b),f(b-e)+' to '+f(b+e)]],
          'The gap is '+f(abs(a-b))+' fish. '+(cmp(abs(a-b)-2*e)>0?'The two ranges are disjoint.':'The ranges overlap or touch. Some readings fit both models.'));
      },
      'Both slopes initially equal 112.5 fish per year. The logistic rate then falls relative to the exponential rate. Guaranteed separation requires a gap strictly greater than twice the error bound.'),
    model('Changing the initial fraction',92,
      'For u′ = u(1 − u), vary u(0). Which starting fractions allow a future crossing of 3/4? Check the two equilibria separately.',
      [['Initial fraction',0,1,.01,.25],['Time in years',0,5,.05,2]],
      [['Empty',0,2],['At the target',.75,2],['Full',1,2]],
      (u,t)=>{
        const y=u/(u+(1-u)*exp(-t));
        const msg=u===0?'Zero remains an equilibrium. The reciprocal is undefined.':
          u===1?'The full population stays full. Its reciprocal is 1.':
          u>.75?'The stock starts above the target and continues to grow.':
          u===.75?'The initial stock is already at the target.':'The first crossing occurs at year '+f(log(3*(1-u)/u),4)+'.';
        return pair([['Fraction at selected time',f(y,5)],['Reciprocal',u?f(1/y,4):'Undefined'],['Growth per year',f(y*(1-y),5)]],msg);
      },
      'The direct formula u(t) = u₀/[u₀ + (1 − u₀) exp(−t)] works even at zero. For 0 < u₀ < 3/4, the initial odds must grow to 3.'),
    model('A change in the harvest quota',22,
      'The stock fraction obeys u′ = u(1 − u) − h. Begin at u = 1/4 and h = 3/16. Which side of the lower equilibrium leads to recovery?',
      [['Harvest h',0,.3,.0025,.1875],['Initial stock fraction',.01,1,.01,.25]],
      [['Just below',.1875,.24],['Just above',.1875,.26],['Critical quota',.25,.6],['Over the limit',.26,.6]],
      (h,u)=>{
        const slope=u*(1-u)-h,d=1-4*h,r=sqrt(Math.max(0,d));
        const roots=cmp(d)<0?'None':cmp(d)===0?'0.5000 (double)':f((1-r)/2,4)+' and '+f((1+r)/2,4);
        const msg=!cmp(slope)?'The initial stock is stationary.':cmp(d)<0||cmp(u-(1-r)/2)<0?
          'The stock falls to zero. Stop harvesting when the population is depleted.':
          'The stock '+(slope>0?'rises':'falls')+' toward '+f((1+r)/2,4)+'.';
        return pair([['Equilibrium fractions',roots],['Initial net growth',f(slope,5)],['Peak growth before harvest','0.2500']],msg);
      },
      'The growth parabola peaks at u = 1/2. Below the critical quota the smaller root repels and the larger attracts. At h = 1/4 the two roots coincide and stocks recover toward the equilibrium only from above.'),
    model('A sensor out of phase',93,
      'A spring obeys x″ + 4x = cos(2t) with x(0) = x′(0) = 0. Sample every π/2 units of time. Can shifting the first reading reveal resonance?',
      [['First sample in units of π/8',0,4,1,0]],
      [['Shift by π/8',1],['Shift by π/4',2],['Shift by π/2',4]],
      k=>{
        const rows=Array.from({length:6},(_,n)=>{
          const t=(k+4*n)*PI/8;
          return [n,f(t,3),f(t*sin(2*t)/4,4),f(sin(2*t)/4+t*cos(2*t)/2,4)];
        });
        return result(['Sample','Time','Position','Velocity'],rows,k%4===0?
          'Every sampled position is zero. The speed grows at successive readings.':
          'The displacement alternates in sign. Its magnitude increases by '+f(PI*abs(sin(k*PI/4))/8,4)+' per sample.');
      },
      'The displacement is t sin(2t)/4. Sampling at t = nπ/2 always hits a zero. Shift every sample by π/4. The sine then alternates between 1 and −1, so the displacement has magnitude t/4.'),
    model('A small departure from the stable line',41,
      'For x′ = x + 2y and y′ = 2x + y, start at (1, −1 + ε). Does a small displacement stay small? Compare the growing and decaying components.',
      [['Initial displacement ε',-.02,.02,.001,.01],['Time',0,3,.05,1.5]],
      [['On the line',0,2],['Across the line',-.01,2],['Ten times closer',.001,2]],
      (e,t)=>{
        const s=e*exp(3*t),d=(2-e)*exp(-t);
        return pair([['Sum x + y',f(s,5)],['Difference x − y',f(d,5)],['Position','('+f((s+d)/2,4)+', '+f((s-d)/2,4)+')']],
          e?'The magnitude of the sum first reaches 1 at t = '+f(-log(abs(e))/3,4)+'.':'The sum stays zero. The trajectory approaches the origin along the stable line.');
      },
      'The sum satisfies s′ = 3s and the difference d′ = −d. Reducing the perturbation by a factor of ten delays the crossing by ln(10)/3.'),
    model('An initial peak or a later peak?',125,
      'In the closed SIR model the initial infectious fraction is 0.02. The daily coefficients are β = 0.6 and γ = 0.2. Vary the susceptible fraction, assigning the remainder to the removed group.',
      [['Initially susceptible',.05,.98,.01,.98]],
      [['Below threshold',.3],['Just below',.33],['Just above',.34]],
      s=>{
        const threshold=1/3,flow=.6*s*.02,peak=s<=threshold ? .02 : .02+s-threshold-threshold*log(s/threshold);
        return pair([['Initial s′ per day',f(-flow,6)],['Initial i′ per day',f(flow-.004,6)],['Initial r′ per day',f(.004,6)],['Peak infectious fraction',f(peak,6)]],
          s<=threshold?'The infectious fraction is largest at the start.':'The peak occurs as s falls through 1/3. The sum of the three derivatives is zero.');
      },
      'Divide i′ by s′ to obtain di/ds = −1 + (γ/β)/s. Integrate from the initial s to γ/β only if the susceptible fraction starts above the threshold.'),
    model('Free and forced motion',59,
      'For x″ + 4x = cos(2t), set x′(0) = 0 and vary x(0). Can the initial displacement cancel the resonant response for all time?',
      [['Initial displacement',-2,2,.25,1],['Time in units of π/8',0,32,1,6]],
      [['From rest at zero',0,6],['Free term vanishes',1,10],['Forced term vanishes',1,12]],
      (a,k)=>{
        const t=k*PI/8,free=a*cos(2*t),forced=t*sin(2*t)/4;
        return pair([['Time',f(t,4)],['Free contribution',f(free,5)],['Forced contribution',f(forced,5)],['Total displacement',f(free+forced,5)]],
          'The response at this instant is the sum of the two terms. The free component stays within ±'+f(abs(a))+'. The envelope of the forced term reaches '+f(t/4,4)+'.');
      },
      'The transform is X(s) = x(0)s/(s² + 4) + s/(s² + 4)². Changing the first coefficient cannot remove the double poles of the second term.'),
    model('The transfer rate from one account',78,
      'Two accounts exchange funds symmetrically at a constant rate k ≥ 0. The total is 100. Choose a starting balance and a year-two reading for the first account. Which pairs can this model explain?',
      [['First balance at year 0',0,100,1,80],['First balance at year 2',0,100,1,65]],
      [['Equal balances',50,50],['Crossed equilibrium',80,45],['No transfer',80,80]],
      (x,y)=>{
        const a=2*x-100,b=2*y-100,rows=[['Initial difference',a],['Year-two difference',b]];
        if(!a)return pair(rows,!b?'Both accounts stay at 50 for every rate. The observations cannot identify k.':'Equal initial balances stay equal. This pair is inconsistent with the model.');
        const ratio=b/a;
        if(ratio<=0||ratio>1)return pair(rows,'No finite nonnegative rate fits. A nonzero difference keeps its sign and cannot grow in magnitude.');
        const rate=-log(ratio)/4;
        return pair([...rows,['Rate per year',f(rate,6)],['First balance at year 4',f(50+b*ratio/2)]],
          'The difference retains '+f(100*ratio,1)+'% of its magnitude every two years. The total stays at 100.');
      },
      'Subtract the balance equations. The difference d(t) is d(0) exp(−2kt). At year two the ratio is exp(−4k). When the initial difference vanishes the ratio is undefined.'),
    model('Step size and signed error',22,
      'From 100 fish, integrate N′ = 120 − 0.4N over four years. Predict whether the first step crosses 300, then compare the signed and absolute errors at year four.',
      [['Number of equal steps',1,64,1,1]],
      [['Annual steps',4],['Quarterly steps',16],['Two-year steps',2]],
      n=>{
        const h=4/n,q=1-.4*h,approx=300-200*q**n,exact=300-200*exp(-1.6);
        return pair([['Step in years',f(h,5)],['Gap multiplier',f(q,5)],['Euler estimate',f(approx,4)],['Exact count',f(exact,4)],['Computed − exact',f(approx-exact,4)],['Absolute error',f(Math.abs(approx-exact),4)]],
          q<0?'The first step overshoots. Subsequent steps of the same size would alternate about 300.':'The computed stock stays below 300. Its signed error relative to the exact solution is positive.');
      },
      'Each Euler step multiplies the difference from 300 by 1 − 0.4h. Slide 37 and the laboratory CSV subtract the exact stock from the computed stock. A positive signed error means an overestimate.'),
    model('When a finer grid still misses the error',45,
      'To the exact annual fraction add 0.02 sin²(10πt). Test the midpoints of equal subintervals of years 0–4. Will doubling the number of tests always help?',
      [['Number of midpoint tests',5,100,1,20]],
      [['Half as many',10],['One extra',21],['Double the grid',40],['Eighty tests',80]],
      n=>{
        let peak=0,residual=0;
        for(let j=0;j<n;j++){
          const t=4*(j+.5)/n,u=stock(t)/600,w=.02*sin(10*PI*t)**2;
          peak=Math.max(peak,600*w);
          residual=Math.max(residual,abs(.2*PI*sin(20*PI*t)-w*(1-2*u-w)));
        }
        return pair([['First midpoint in years',f(2/n,5)],['Largest sampled error in fish',f(peak,5)],['Largest sampled |residual| per year',f(residual,6)],['True peak error in fish','12.00000']],
          peak<1e-8?'All chosen dates miss the oscillation. Try adding a single point to the grid size.':'The grid detects '+f(100*peak/12,1)+'% of the true peak error. Compare 40 tests with 80.');
      },
      'The midpoints are tⱼ = 4(j + 1/2)/n. At n = 20 every midpoint hits a zero of the perturbation and its derivative. At n = 40 each hits a maximum. At n = 80 the samples see half the peak. The separate 400-date check in Module 07 sees 11.70634 fish.'),
    model('Should the fit pass through year zero?',26,
      'Keep the counts at years 1 and 3 fixed at 282 and 518. Change the assumed starting count in a lake of capacity 600. Which prediction of year 2 will move?',
      [['Initial count in fish',120,180,1,150]],
      [['Lower starting count',130],['Higher starting count',170]],
      start=>{
        const odds=n=>log(n/(600-n)),a=odds(282),b=odds(518),v=odds(start);
        const slope=(a-v+3*(b-v))/10,outer=600*fraction((a+b)/2),fixed=600*fraction(v+2*slope);
        return result(['Log odds','Year 2 (fish)','Prediction − 432 (fish)'],[['Free intercept',f(outer),f(outer-432)],['Fixed intercept',f(fixed),f(fixed-432)]],
          'The withheld census was 432 fish. Only the fixed-intercept fit uses the starting count. Its fitted rate is '+f(slope,6)+' per year. Signed error is prediction minus census.');
      },
      'Write L(t) = ln[N/(600 − N)]. Interpolation uses the mean of L(1) and L(3). Fixing the intercept instead gives the least-squares slope [L(1) − L(0) + 3(L(3) − L(0))]/10. Use the original count of 150 to compare with the saved PINN runs.'),
    model('Interference with occasional measurements',54,
      'Prepare ket zero afresh on each run. Apply H, shift the phase of the lower amplitude and finish with H. On a fraction q of runs, measure just before the last H and discard the bit. Compare P(1) at 0° and 180° for q = 0, 0.5 and 1.',
      [['Relative phase in degrees',0,360,15,180],['Runs with a measurement (%)',0,100,5,0]],
      [['Two Hadamards',0,0],['Half measured',180,50],['Always measured',180,100]],
      (degrees,pct)=>{
        const q=pct/100,coherent=sin(degrees*PI/360)**2,p=(1-q)*coherent+q/2;
        return pair([['Probability without measurement',f(coherent,5)],['Probability after measurement','0.50000'],['Combined probability of one',f(p,5)],['Expected ones in 1,000 trials',f(p*1000,1)]],
          pct===100?'The phase no longer affects the final probabilities.':'Across a full phase sweep the peak-to-trough difference in probability is '+f(1-q,2)+'.');
      },
      'Without a measurement the final probability is sin²(φ/2). Either measured branch gives 1/2 after H. Weight the two experiments by their frequencies. The expected count need not be an integer.'),
    model('A census between scheduled counts',83,
      'The constant and seasonal laws agree at years 0, 2 and 4. Choose one additional date and a counting error bound. Would every admissible reading separate the two predictions?',
      [['Census date in years',0,4,.05,1],['Error bound in fish',0,30,1,15]],
      [['Year one',1,15],['Scheduled date',2,15],['Deadline',2.25,15],['Year three',3,15],['More precision',3,8]],
      (t,e)=>{
        const a=stock(t),b=stock(t+.8/PI*sin(PI*t/2)),gap=abs(a-b);
        const row=(name,n)=>[name,f(n),f(n-e)+' to '+f(n+e)];
        return result(['Law','Fish','Reading range'],[row('Constant',a),row('Seasonal',b)],
          'The gap is '+f(gap)+' fish. '+(cmp(gap-2*e)>0?'The ranges are disjoint. A reading outside both ranges would challenge both models.':'The ranges overlap or touch. A reading in the overlap would fit both laws.'));
      },
      'A bound of ±e around each prediction gives disjoint intervals only if the gap exceeds 2e. The seasonal cumulative growth is t + (0.8/π) sin(πt/2). The target of 450 fish requires cumulative growth ln 9. The constant law reaches it at year 2.197 and the seasonal law at year 2.320. The deadline stays at year 2.25 as you move the census date.')
  ];
})();
