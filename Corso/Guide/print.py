"""Build the English handouts from the web data. See README.md."""
from io import BytesIO
import json
import os
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
COMMON = HERE.parent / '10/Sorgenti/comune'
SITE = 'https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'
for key, name in [('P','ibm-plex-sans-400'),('B','ibm-plex-sans-600'),('H','chakra-petch-700'),('M','ibm-plex-mono-500')]:
    pm.registerFont(TTFont(key, str(COMMON / 'fonts' / (name+'.ttf'))))
pm.registerFont(TTFont('D', os.getenv('AMM_FALLBACK','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')))
logo = fitz.open(COMMON / 'marchio.pdf')
W,H = A4
L,R = 43, W-43
width = R-L
ink,blue,muted,rule,amber,pale = map(HexColor, ['#122D40','#006B9D','#435E70','#C5D8E0','#9A460D','#EDF5F9'])


def read(name):
    return json.loads((HERE / name).read_text(encoding='utf-8').split(' = ',1)[1].strip()[:-1])


def text(x,y,value,size=10,font='M',color=ink,url=None):
    value=str(value)
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawString(x,H-y,value)
    w=pm.stringWidth(value,font,size)
    if url:
        c.linkURL(SITE+url,(x,H-y-3,x+w,H-y+size),relative=0,thickness=0)
    return x+w


def para(y,value,size=11,lead=15,x=L,maxw=width,font='P',color=ink):
    available=pm.getFont(font).face.charWidths
    markup=''.join(escape(ch) if ord(ch) in available else '<font name="D">'+escape(ch)+'</font>' for ch in value)
    p=Paragraph(markup,ParagraphStyle('copy',fontName=font,fontSize=size,leading=lead,textColor=color))
    w,h=p.wrap(maxw,900)
    p.drawOn(c,x,H-y-h)
    return y+h


def line(y):
    c.setLineWidth(.55)
    c.setStrokeColor(rule)
    c.line(L,H-y,R,H-y)


def box(y,h):
    c.setFillColor(pale)
    c.rect(L,H-y-h,width,h,fill=1,stroke=0)


def heading(label,title,page,link):
    text(L+35,42,'ARS MODELLANDI MATHEMATICA',11,'H')
    text(R-pm.stringWidth(label,'M',8.5),42,label,8.5,'M',blue)
    line(60)
    c.bookmarkPage('page'+str(page))
    c.addOutlineEntry(title,'page'+str(page))
    end=para(76,title,23,27,font='H')
    line(791)
    text(L,812,'UNICATT   /   M. DE CORATO',8.5,'M',muted)
    text(255,812,'ONLINE MATERIAL',8.5,'M',blue,link)
    text(R-27,812,f'/  {page:02}',8.5,'M')
    return end+13


def finish(y):
    assert y<786, (c.getPageNumber(),y)
    c.showPage()


def save(name,figures=None):
    c.save()
    doc=fitz.open(stream=buf.getvalue(),filetype='pdf')
    for page in doc:
        page.show_pdf_page(fitz.Rect(L,24,L+25,51),logo,0)
        if figures:
            insert_diagram(page, figures[page.number])
        assert page.get_links() and not page.get_images()
    doc.save(HERE / (name+'.pdf'),garbage=4,deflate=True)
    print(name,len(doc),'pages')


def new(title):
    global buf,c
    buf=BytesIO()
    c=canvas.Canvas(buf,pagesize=A4,pageCompression=1,invariant=1)
    c.setAuthor('Ars Modellandi Mathematica · UNICATT')
    c.setTitle(title)


def kind(i):
    return 'Demonstration' if i>11 else 'Lecture' if i%2 else 'Problem class'


def time(i):
    return '13:30–15:30' if i in (1,3,5,7,9,11,13) else '11:30–14:30'


plans=read('meetings.js')
new('Differential Equations and Mathematical Modelling | Teaching guide')
y=heading('TEACHING GUIDE   /   38 HOURS','Differential Equations and Mathematical Modelling',1,'#calendar')
y=para(y,'Ask for a prediction before working through each plan. Blue text links to the course materials. Two-hour meetings take place in G.052 and three-hour meetings in SA.115 Paolo VI.',11,15)+24
for i,s in enumerate(plans,1):
    line(y-12)
    text(L,y+3,f'{i:02}',9,'M',amber)
    text(L+25,y+3,s['date'],9,'M')
    text(L+69,y+3,time(i),8.6,'M',muted)
    text(L+139,y+3,'M%02d'%s['m'],8.6,'M',muted)
    x=text(L+169,y+3,s['title'],10.25,'B',blue,'#session/'+str(i))
    assert x < R-77, (s['title'],x)
    text(R-75,y+3,kind(i),9,'P',muted)
    y+=32
y=para(y,'Five lectures each have a problem class. The Euler lecture closes the differential equations course on 15 March. Four lectures with worked examples follow.',10.6,14,color=muted)
text(L,y+25,'OPENING PROBLEM',9,'M',blue,'#lake')
text(L+145,y+25,'ECONOMIC APPLICATIONS',9,'M',blue,'#economics')
text(L+333,y+25,'FINAL PROBLEMS',9,'M',blue,'#assessment')
finish(y+26)
for i,s in enumerate(plans,1):
    n=s['m']
    base=f'Corso/{n:02d}/Slide/Modulo_{n:02d}/'
    def pdf(p,notes=False):
        return base+f'Modulo_{n:02d}'+('_notes' if notes else '')+f'_en.pdf#page={p}'
    y=heading(f'MEETING {i:02}   /   MODULE {n:02}   /   {s["date"].upper()}   {time(i)}',s['title'],i+1,'#session/'+str(i))
    text(L,y+5,kind(i).upper()+'    /    OPENING QUESTION',9,'M',amber)
    y=para(y+14,s['question'],13,17,font='B')+25
    for mins,task,slides,ex in s['blocks']:
        line(y-4)
        text(L,y+14,str(mins)+' min',10,'M',blue)
        y=para(y+3,task,11,15,L+70,width-70)+15
        x=text(L+70,y,'SLIDES',8.4,'M',muted)+10
        for p in slides:
            x=text(x,y,p,9,'M',blue,pdf(p))+12
        text(x+10,y,'NOTES',8.4,'M',blue,pdf(slides[0],True))
        if ex:
            y+=17
            x=text(L+70,y,'EXERCISES',8.4,'M',muted)+10
            for number in ex:
                path=base+f'AMM_{n:02d}_Practice.pdf#page={3+(number-1)//2}'
                x=text(x,y,number,9,'M',blue,path)+12
            x=text(x+10,y,'SOLUTIONS',8.4,'M',muted)+10
            for number in ex:
                path=base+f'AMM_{n:02d}_Solutions.pdf#page={3+(number-1)//2}'
                x=text(x,y,number,9,'M',blue,path)+12
            assert x-12 < R, (i,ex,x)
        y+=22
    text(L,y+7,'FINAL CHECK',9,'M',amber)
    y=para(y+16,s['check'],11.5,15,font='B')
    y=para(y+7,s['answer'],11,15)+20
    line(y)
    y=para(y+12,s['bridge'],10.6,14,color=muted)+21
    x=text(L,y,'FURTHER READING',8.5,'M',muted)+12
    for p in s['more']:
        if x + pm.stringWidth(str(p),'M',9) > R-149:
            y+=16
            x=L
        x=text(x,y,p,9,'M',blue,pdf(p))+12
    text(R-137,y,'MODULE '+str(n).zfill(2)+' LABORATORY',9,'M',blue,f'Corso/{n:02d}/index.html#laboratory')
    finish(y)
save('Teaching_guide')
for answers in (False,True):
    label='Marking guide' if answers else 'Problems'
    new('Quantitative finance | '+label)
    for i,a in enumerate(read('problems.js'),1):
        y=heading(f'{label.upper()}   /   CASE {chr(64+i)}   /   10 POINTS',a['title'],i,'#assessment')
        y=para(y,a['brief'],11.5,15.5)+16
        for j,(points,q,solution,rubric) in enumerate(a['items'],1):
            line(y)
            path=f'#assessment/{chr(64+i)}/{j}'
            text(L,y+19,f'{j:02}',11,'M',blue,path)
            text(L,y+48,'Online',8,'M',blue,path)
            text(L,y+34,f'{points} pts',8.5,'M',amber)
            y=para(y+9,q,11,14,L+49,width-49,'B')+7
            if answers:
                y=para(y,solution,10.6,14,L+49,width-49)+6
                y=para(y,rubric,9.6,12.5,L+49,width-49,'P',muted)+14
            else:
                for k in range(3):
                    y+=22
                    c.setStrokeColor(rule)
                    c.setLineWidth(.35)
                    c.line(L+49,H-y,R,H-y)
                y+=20
        finish(y)
    save('Marking_guide' if answers else 'Problems')


# The same meeting number opens the worksheet online and on paper.
worksheets = read('workbook.js')
assert [row['meeting'] for row in worksheets] == list(range(1,16))
new('Differential Equations and Mathematical Modelling | Student workbook')
for a,s in zip(worksheets,plans):
    i=a['meeting']
    y=heading(f'STUDENT WORKBOOK    /    MEETING {i:02} OF 15',a['title'],i,'#workbook/'+str(i))
    text(L,y+3,f'MODULE {s["m"]:02}    /    {s["date"].upper()}    /    {kind(i).upper()}',9,'M',blue)
    y=para(y+14,a['given'],11.6,15.3)+15
    for j,(question,_) in enumerate(a['tasks'],1):
        line(y)
        text(L,y+21,f'{j:02}',12,'M',blue)
        y=para(y+9,question,11.4,15.6,L+37,width-37,'B')+4
        c.setStrokeColor(rule)
        c.setLineWidth(.38)
        for k in range(6):
            y+=21
            c.line(L+37,H-y,R,H-y)
        y+=17
    text(L,y+6,'CHECK    /    CHOOSE ONE ANSWER AND JUSTIFY IT',9,'M',amber)
    y=para(y+13,a['check'],11.4,15.2,font='B')+7
    for j,option_id in enumerate(a['order']):
        option = a['options'][option_id][0]
        text(L+4,y+11,chr(65+j),10,'M',blue)
        y=para(y,option,10.8,14.4,L+26,width-26)+4
    for _ in range(2):
        y+=19
        line(y)
    assert y<751,(i,y)
    text(L,771,'ALL WORKSHEETS',9,'M',blue,'#workbook')
    text(L+182,771,'MEETING PLAN',9,'M',blue,'#session/'+str(i))
    text(R-111,771,'CHECK YOUR WORK',9,'M',blue,'#workbook/'+str(i))
    finish(771)
save('Student_workbook')

new('Differential Equations and Mathematical Modelling | Workbook solutions')
for group in range(5):
    rows = worksheets[3*group:3*group+3]
    y=heading('WORKBOOK    /    SOLUTIONS','Meetings %02d–%02d'%(3*group+1,3*group+3),group+1,'#workbook')
    for a in rows:
        i=a['meeting']
        s=plans[i-1]
        line(y)
        text(L,y+19,f'{i:02}',11,'M',blue,'#workbook/'+str(i))
        x=text(L+33,y+19,a['title'],13,'H',ink)
        assert x<R-95, (i,x)
        text(R-92,y+18,'MEETING PLAN',8.5,'M',blue,'#session/'+str(i))
        y+=27
        for j,(_,solution) in enumerate(a['tasks'],1):
            text(L+3,y+10,f'{j:02}',9,'M',muted)
            y=para(y,solution,10.8,14.2,L+33,width-33)+5
        j=a['correct']
        y=para(y+1,a['check'],10.8,14.2,L+33,width-33,'B')+4
        text(L+4,y+10,chr(65+a['order'].index(j)),10,'M',amber)
        y=para(y,a['options'][j][1],10.8,14.2,L+33,width-33,'P',muted)+18
    finish(y)
save('Workbook_key')


# The same three topics occupy each facing pair of practice and solution pages.
practice=list(read('revision.js').items())
sources={f'W{w["meeting"]:02}':w for w in worksheets}
sources.update(read('review.js'))
modules=read('../catalogo.js')
groups=['Maps, iteration and growth','Equilibria and resonance','Modes, peaks and forcing',
        'Rates, steps and residuals','Inference, phase and observations','A price adjustment model',
        'Parameters and observations','Errors in time, counts and slopes','Circuits and forecasts']
assert len(practice)==3*len(groups)
for answers in (False,True):
    label='Worked solutions' if answers else 'Practice sheets'
    new('Revision | '+label)
    for group,title in enumerate(groups):
        block=practice[3*group:3*group+3]
        y=heading('REVISION   /   '+label.upper(),title,group+1,'#revision')
        instruction=('Keep full precision in the calculation. The results below are rounded to two decimal places where needed.'
                     if answers else 'Show your steps and give units. Round only the final result to two decimal places. Select a blue link to practise online.')
        y=para(y,instruction,10.5,14,color=muted)
        assert y<150
        for position,(code,task) in enumerate(block):
            top=153+position*208
            line(top)
            path='#revision/'+code
            text(L,top+20,code,10,'M',blue,path)
            x=text(L+39,top+21,task['title'],13,'H')
            assert x<R-146,(code,x)
            source=sources[code]
            module=plans[source['meeting']-1]['m']
            page=source['page']
            text(R-138,top+20,f'M{module:02} · SLIDE {page}',8.5,'M',blue,
                 modules[module-1]['pdf']+'#page='+str(page))
            text(R-57,top+20,'OPEN ONLINE',8.5,'M',blue,path)
            y=para(top+30,task['setup'],10.8,14,L+39,width-39)+7
            for j,part in enumerate(task['parts'],1):
                text(L+7,y+11,str(j),9,'M',amber)
                if answers:
                    value=f"{part['value']:.2f}".rstrip('0').rstrip('.').replace('-','−')
                    sign=' = ' if part['value']==round(part['value'],2) else ' ≈ '
                    y=para(y,part['quantity']+sign+value,10.8,14,L+39,width-39,'B',blue)
                    y=para(y+2,part['solution'],10.4,13.6,L+39,width-39)+8
                else:
                    y=para(y,part['question'],10.7,14,L+39,width-39,'B')
                    for _ in range(2):
                        y+=16.5
                        c.setLineWidth(.38)
                        c.setStrokeColor(rule)
                        c.line(L+39,H-y,R,H-y)
                    y+=8
            assert y<=top+206,(code,y-top)
        finish(y)
    save('Revision_key' if answers else 'Revision')


def insert_diagram(page, source):
    """Reuse the paths of the original TikZ preview with ink colours for paper."""
    svg=source.read_text(encoding='utf-8')
    for dark,light in [('090b0d','ffffff'),('0f1418','edf5f9'),('22343f','c5d8e0'),
                       ('35b4ff','006b9d'),('6cdec4','007864'),('f2b648','9a460d'),
                       ('bbc5cb','435e70'),('98a4ab','435e70'),('83919b','435e70'),
                       ('e4ebf0','122d40'),('f4f9fc','122d40')]:
        svg=svg.replace('#'+dark,'#'+light)
    with fitz.open(stream=svg.encode(),filetype='svg') as vector:
        data=vector.convert_to_pdf()
    with fitz.open(stream=data,filetype='pdf') as drawing:
        # Some SVG readers ignore the Beamer footer clip. Use the common plot area.
        page.show_pdf_page(fitz.Rect(R-184,73,R,214),drawing,0,clip=fitz.Rect(0,0,184,141))


paths=read('paths.js')
topics=[{m['slides'][row[0]-1][1]:row for row in idx['topics']}
        for m,idx in zip(modules,read('course_index.js'))]
figures=[]
new('Differential Equations and Mathematical Modelling | Course map')
for i,path in enumerate(paths,1):
    route='#path/'+path['id']
    n,p,_,_=path['steps'][path['figure']]
    m=modules[n-1]
    figpage=topics[n-1][m['slides'][p-1][1]][1]
    figures.append(HERE.parents[1]/m['root']/'sito/figures'/(m['slides'][p-1][1]+'.svg'))
    assert pm.stringWidth(path["title"],"H",23)<width-195,path["title"]
    y=heading(f'COURSE MAP   /   PATH {i:02} OF {len(paths):02}',path['title'],i,route)
    y=para(y,path['question'],12.5,16,maxw=width-200,font='B')
    assert y<186,(path['id'],y)
    text(L,208,f'OPEN FIGURE   /   MODULE {n:02}   ·   SLIDE {figpage}',8.5,'M',blue,m['pdf']+'#page='+str(figpage))
    for j,(n,p,k,action) in enumerate(path['steps']):
        m=modules[n-1]
        _,tid,title=m['slides'][p-1]
        ex=topics[n-1][tid][2]
        top=228+88*j
        line(top)
        text(L,top+19,f'{j+1:02}',10,'M',amber)
        x=text(L+33,top+19,title,12.5,'B')
        assert x<R-120
        text(R-111,top+19,f'M{n:02}   /   MEETING {k:02}',8.7,'M',blue,f'#session/{k}')
        y=para(top+26,action,10.8,14,L+33,width-33)
        assert y<=top+58,(path['id'],action)
        x=L+33
        for label,target in [('Study question',m['root']+'index.html#lezione/'+tid),
                             (f'Slide {p}',m['pdf']+f'#page={p}'),
                             (f'Notes {p}',m['pdf'].replace('_en.','_notes_en.')+f'#page={p}')]:
            x=text(x,top+72,label,9,'M',blue,target)+25
        if ex:
            target=m['root']+f'Slide/Modulo_{n:02}/AMM_{n:02}_Practice.pdf#page={3+(ex-1)//2}'
            text(x,top+72,f'Exercise {ex}',9,'M',blue,target)
    box(580,106)
    text(L+13,601,'TRY IT YOURSELF',9,'M',amber)
    y=para(610,path['task'],11,14.6,L+13,width-26)
    assert y<=678,(path['id'],y)
    for pos in (708,730,752):
        line(pos)
    x=text(L,774,'Compare your reasoning',9,'B',blue,route)+25
    where,label=path['related']
    x=text(x,774,label,9,'B',blue,'#'+where)+25
    if path['practice']:
        x=text(x,774,'Revision '+path['practice'],9,'B',blue,'#revision/'+path['practice'])
    assert x<=R
    finish(774)
save('Course_map',figures)
