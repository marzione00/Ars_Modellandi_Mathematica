"""Build vector contour data for the PGF layer of the TikZ pictures.
Run from the root of the finished project with Python, numpy and contourpy.
The presentation already includes these data and does not run Python.
"""
import numpy as np
from pathlib import Path
import contourpy, sys, re
def traces(counts,x,y,levels,palette):
    """Nested superlevel sets, clipped to the sampled rectangle."""
    contours=contourpy.contour_generator(x=x,y=y,z=counts,fill_type='OuterOffset')
    fragments=[]
    for level,color in zip(levels,palette):
        shapes,edges=contours.filled(float(level)-.5,1.e5)
        for shp,ids in zip(shapes,edges):
            commands=[]
            for ring in np.split(shp,ids[1:-1]):
                if len(ring)<4:continue
                q=ring[:-1]
                before=q-np.roll(q,1,axis=0)
                after=np.roll(before,-1,axis=0)
                q=q[abs(before[:,0]*after[:,1]-before[:,1]*after[:,0])>1.e-10]
                if len(q)<3:continue
                p=['%.2f %.2f %s'%(u,v,'l' if i else 'm') for i,(u,v) in enumerate(q)]
                p.append('h')
                commands+=p
            if commands:
                fragments.append('\\AMMContour{'+color+'}{%\n'+'\n'.join(' '.join(commands[i:i+10]) for i in range(0,len(commands),10))+'}\n')
    return ''.join(fragments)
cm=72/2.54
def plate(mode,center=0j,width=3.6,height=3,c=0j,p=2,side=293,N=80,sz=5.1,dx=0.,dy=0):
    a=sz*.5; b=a*height/width
    x=np.linspace(-a,a,side);y=np.linspace(-b,b,round(side*height/width))
    grid=center+(x[None,:]+1j*y[:,None])*(width/sz)
    X=(x+dx)*cm; Y=(y+dy)*cm
    s=r'\fill[fondoA] (%.5f,%.5f) rectangle (%.5f,%.5f);'%(dx-a,dy-b,dx+a,dy+b)+'\n'
    if mode=='newton':
        z=grid.copy()
        for i in range(N):
            ok=(abs(z)>1.e-12)&(abs(z)<1.e6)&(abs(z**p-1)>1.e-9)
            z[ok]=((p-1)*z[ok]+z[ok]**(1-p))/p
        for k,col in enumerate(('azzurro','pianoTeorico','corsoRosso','ambra')[:p]):
            hit=(abs(z-np.exp(2j*np.pi*k/p))<1.e-6).astype(int)
            s+=traces(hit,X,Y,[1],[col+'!74!sfondo'])
    else:
        z=grid.copy() if mode=='julia' else np.zeros_like(grid)
        C=np.full_like(z,c) if mode=='julia' else grid
        esc=np.full(z.shape,N+1)
        for k in range(1,N+1):
            ok=(esc>N)
            t=z[ok]
            if mode=='ship':t=np.abs(t.real)+1j*np.abs(t.imag)
            z[ok]=t**p+C[ok]
            esc[ok & (abs(z)>2)]=k
        levels=[3,5,8,14,24,N+1] if N>=40 else [3,5,8,N+1]
        colors=['bordo','azzurro!68!bordo','azzurro','pianoTeorico','ambra','sfondo'] if N>=40 else ['bordo','azzurro','pianoTeorico','sfondo']
        s+=traces(esc,X,Y,levels,colors)
    return s+r'\draw[bordo,line width=.35pt] (%.4f,%.4f) rectangle (%.4f,%.4f);'%(dx-a,dy-b,dx+a,dy+b)+'\n'
def fern():
    r=np.random.default_rng(42)
    x,y=0.,0.
    sets=[[],[],[],[]]
    for k in range(23000):
        t=r.random()
        if t<.01:x,y,n=0,.16*y,0
        elif t<.86:x,y,n=.85*x+.04*y,-.04*x+.85*y+1.6,1
        elif t<.93:x,y,n=.20*x-.26*y,.23*x+.22*y+1.6,2
        else:x,y,n=-.15*x+.28*y,.26*x+.24*y+.44,3
        if k>=30:sets[n].append('%.2f %.2f .34 .34 re'%((x-.22)*.42*cm-.17,(y-4.95)*.42*cm-.17))
    s=''
    for pts,col in zip(sets,['ambra','pianoTeorico','azzurro','chiaro']):
        for j in range(0,len(pts),400):
            q=pts[j:j+400]
            s+='\\AMMContour{'+col+'}{%\n'+'\n'.join(' '.join(q[i:i+6]) for i in range(0,len(q),6))+'}\n'
    return s
def datasets():
    return dict(mandel=plate('parameter',-.6+0j,3.35,2.7,side=394),
        jone=plate('julia',c=-.2+.6j),jtwo=plate('julia',c=.3+.6j),
        rabbit=plate('julia',c=-.1225611668766536+.7448617666197442j),
        compare=plate('julia',c=-.4+.6j,sz=2.56,side=166,dx=-1.38)+plate('julia',c=.285+.01j,sz=2.56,side=166,dx=1.38),
        multi=plate('parameter',0j,3.25,2.95,p=3,sz=4.65),
        ship=plate('ship',-.46-.46j,3.65,3.1,sz=4.96),
        cube=plate('newton',p=3,side=235,N=36),quartic=plate('newton',p=4,side=235,N=36),
        fern=fern())
if __name__=='__main__':
    data=datasets()
    if '--stage' in sys.argv:
        for i,x in data.items():Path(i+'.dat').write_text(x)
    else:
        f=Path('Sorgenti/comune/grafici.tex')
        s=f.read_text()
        for name,value in data.items():
            a='% '+name+' start\n'
            b='% '+name+' end\n'
            assert s.count(a)==s.count(b)==1
            s=s.split(a)[0]+a+value+b+s.split(b)[1]
        f.write_text(s)
        print('Updated the embedded PGF paths in',f)
