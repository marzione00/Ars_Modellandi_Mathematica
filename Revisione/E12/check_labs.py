"""Replay the source archive, including damaged-input tests in a temporary directory."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def run(script, *args, fail=None, optimise=False):
    result = subprocess.run([sys.executable,'-BO' if optimise else '-B',script,*args],
                            cwd=script.parent,capture_output=True)
    if fail:
        require(result.returncode and fail in result.stderr.decode(), (script,fail,result.stderr))
    else:
        require(result.returncode==0 and not result.stderr,(script,result.stderr))
    return result.stdout


with tempfile.TemporaryDirectory() as work, ZipFile(root/'Sorgenti.zip') as archive:
    folder = Path(work)
    programs = {}
    for i in range(1,11):
        source = root/f'Corso/{i:02}/Laboratorio'
        for file in source.iterdir():
            if file.suffix in ('.csv','.py','.R','.txt'):
                relative = file.relative_to(root)
                data = archive.read(relative.as_posix())
                require(data==file.read_bytes(),relative)
                (folder/relative.parent).mkdir(parents=True,exist_ok=True)
                (folder/relative).write_bytes(data)
        script, = (folder/source.relative_to(root)).glob('*.py')
        programs[i] = script
        result = run(script)
        require(result==(source/'results.txt').read_bytes(),script)
        if i<10:
            run(script,optimise=True,fail='Run with assertions enabled')
        else:
            require(run(script,optimise=True)==result,script)
    lab = lambda n: programs[n].parent
    require((lab(2)/'essex.csv').read_bytes()==(lab(8)/'essex.csv').read_bytes(),'Essex copies')
    print('Ten laboratory programs reproduce the ten reports from the archive.')
    for n,name in [(5,'releases.csv'),(6,'lake.csv')]:
        path = lab(n)/name
        expected = path.read_bytes()
        path.unlink()
        run(programs[n],'--csv')
        require(path.read_bytes()==expected,name)
    export = folder/'tables'
    run(programs[8],'--export',export)
    run(programs[8],'--export',export,fail='FileExistsError')
    run(programs[10],'--csv',export/'comparison.csv')
    for n,name in [(8,'predictions.csv'),(8,'errors.csv'),(10,'comparison.csv')]:
        require((export/name).read_bytes()==(lab(n)/name).read_bytes(),name)
    print('Five regenerated CSV files agree byte for byte. Existing comparison tables are protected.')
    for n,name in [(2,'essex'),(5,'releases'),(6,'lake'),(7,'runs'),
                   (8,'essex'),(8,'runs'),(9,'phase'),(10,'runs')]:
        table = lab(n)/(name+'.csv')
        original = table.read_text()
        lines = original.splitlines(keepends=True)
        for malformed in ['bad_header\n'+''.join(lines[1:]),original+lines[1],''.join(lines[:-1])]:
            table.write_text(malformed)
            run(programs[n],fail='ValueError')
        if name=='runs':
            row = lines[1].strip().split(',')
            row[lines[0].split(',').index('loss')] = '1e-23'
            table.write_text(lines[0]+','.join(row)+'\n'+''.join(lines[2:]))
            run(programs[n],fail='ValueError')
        table.write_text(original)
    print('Rejected 24 header, duplicate and truncation faults and three false losses.')
    guide = folder/'Corso/Guide'
    guide.mkdir()
    for name in ['compare.py','results.js']:
        (guide/name).write_bytes(archive.read('Corso/Guide/'+name))
    run(guide/'compare.py','--check')
    run(guide/'compare.py','--check',optimise=True,fail='Run with assertions enabled')
    output = guide/'results.js'
    original = output.read_text().split(' = ',1)[1].strip()[:-1]
    for fault in ('truncate','boolean','tiny_loss','nan'):
        data = json.loads(original)
        if fault=='truncate':
            data['lake'].pop()
        elif fault=='boolean':
            data['lake'][0]['n'] = True
        else:
            data['starts']['constant']['pinn']['rows'][0]['loss'] = 1e-12 if fault=='tiny_loss' else float('nan')
        output.write_text('window.AMM_RESULTS = '+json.dumps(data)+';\n')
        run(guide/'compare.py','--check',fail='ValueError')
    print('Guide rejected a truncated array, a Boolean, a spurious loss and a non-finite value.')
