"""Read the complete teaching text from each handout, including the printed answers."""
from pathlib import Path
import json
import sys
import unicodedata
import fitz

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
guide = root/'Corso/Guide'


def data(name):
    value = (guide/(name+'.js')).read_text(encoding='utf-8')
    return json.loads(value.split(' = ',1)[1].strip()[:-1])


def normal(text):
    # Preserve minus signs, primes, decimal points, powers and subscripts.
    return ''.join(unicodedata.normalize('NFC',text).split())


pages,errors,totals = {},[],{}
counts = {'Course_map':7, 'Teaching_guide':16, 'Student_workbook':15, 'Workbook_key':5,
          'Problems':3, 'Marking_guide':3, 'Revision':9, 'Revision_key':9}
for name,n in counts.items():
    with fitz.open(guide/(name+'.pdf')) as doc:
        if len(doc)!=n:
            raise AssertionError((name,len(doc),n))
        pages[name] = []
        totals[name] = 0
        for page in doc:
            content = page.get_text('text')
            if '\ufffd' in content or '\x00' in content:
                errors.append((name,page.number+1,'unmapped character'))
            # The text layer can retain a string whose final letters are clipped.
            # Check the boxes before the renderer crops them to the media box.
            boundary = page.rect + (-.5,-.5,.5,.5)
            for span in page.get_texttrace():
                if not boundary.contains(fitz.Rect(span["bbox"])):
                    errors.append((name,page.number+1,'outside the page',span['bbox']))
            pages[name].append(normal(content))


def need(name,i,*texts):
    for text in texts:
        q = normal(text)
        if not q or q not in pages[name][i]:
            errors.append((name,i+1,'missing',text))
        totals[name]+=1


def hide(name,i,*texts):
    for text in texts:
        if len(normal(text))>=30 and normal(text) in pages[name][i]:
            errors.append((name,i+1,'answer visible',text))


duration = 0
for i,plan in enumerate(data('meetings'),1):
    minutes = sum(b[0] for b in plan['blocks'])
    duration += minutes
    clock = {120:'13:30–15:30',180:'11:30–14:30'}[minutes]
    kind = ('Demonstration' if i>11 else 'Lecture' if i%2 else 'Problem class')
    line = f"{i:02} {plan['date']} {clock} M{plan['m']:02} {plan['title']} {kind}"
    need('Teaching_guide',0,line)
    need('Teaching_guide',i,plan['title'],plan['question'],plan['check'],plan['answer'],plan['bridge'])
    for minutes,task,_,_ in plan['blocks']:
        need('Teaching_guide',i,str(minutes)+' min',task)
if duration!=38*60:
    raise AssertionError(('minutes',duration))
for i,path in enumerate(data('paths')):
    need('Course_map',i,path['title'],path['question'],path['task'])
    need('Course_map',i,*(item[-1] for item in path['steps']))
    hide('Course_map',i,path['answer'])
for i,item in enumerate(data('workbook')):
    key = i//3
    need('Student_workbook',i,item['title'],item['given'],item['check'])
    need('Workbook_key',key,item['title'],item['check'])
    for question,explanation in item['tasks']:
        need('Student_workbook',i,question)
        need('Workbook_key',key,explanation)
        hide('Student_workbook',i,explanation)
    for j,option_id in enumerate(item['order']):
        choice,feedback = item['options'][option_id]
        letter = chr(65+j)
        need('Student_workbook',i,letter+choice)
        hide('Student_workbook',i,feedback)
        if option_id==item['correct']:
            need('Workbook_key',key,letter+feedback)
for i,case in enumerate(data('problems')):
    for name in ('Problems','Marking_guide'):
        need(name,i,case['title'],case['brief'])
        for j,(marks,question,solution,rubric) in enumerate(case['items'],1):
            need(name,i,f'{j:02}Online{marks} pts',question)
            if name=='Marking_guide':
                need(name,i,solution,rubric)
            else:
                hide(name,i,solution,rubric)
for i,(code,item) in enumerate(data('revision').items()):
    p = i//3
    for name in ('Revision','Revision_key'):
        need(name,p,code+item['title'],item['setup'])
    for part in item['parts']:
        need('Revision',p,part['question'])
        hide('Revision',p,part['solution'])
        v = part['value']
        rendered = format(v,'.2f').rstrip('0').rstrip('.').replace('-','−')
        sign = '=' if v==float(rendered.replace('−','-')) else '≈'
        need('Revision_key',p,part['quantity']+sign+rendered,part['solution'])
if errors:
    for finding in errors[:20]:
        print(str(finding)[:160])
    raise AssertionError(f'{len(errors)} mismatches')
print(totals)
print(f'{sum(totals.values())} text checks on {sum(counts.values())} pages. Answer separation passed.')
