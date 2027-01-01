"""Compare every file of a staged release with the public course at the time of the check."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
import time
from urllib.parse import quote
from urllib.request import urlopen


def compare(path):
    name = path.relative_to(root).as_posix()
    size = path.stat().st_size
    expected = sha256(path.read_bytes()).digest()
    url = 'https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/' + quote(name)
    for attempt in range(4):
        try:
            with urlopen(f'{url}?rev={args.commit}-{attempt}', timeout=25) as response:
                payload = response.read()
                if response.status == 200 and sha256(payload).digest() == expected:
                    return size
                message = f'HTTP {response.status}, {len(payload)} bytes, content differs'
        except OSError as exc:
            message = str(exc)
        if attempt < 3:
            time.sleep(2**attempt)
    print(name, message, flush=True)
    return None


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', type=Path)
    parser.add_argument('commit', help='Release identifier for cache separation. Pages serves the live site.')
    args = parser.parse_args()
    root = args.stage.resolve()
    if not re.fullmatch('[a-f0-9]{40}',args.commit) or not (root/'Sorgenti.zip').is_file():
        parser.error('Supply a release directory and the full commit hash.')
    files = sorted(p for p in root.rglob('*') if p.is_file())
    count = size = 0
    with ThreadPoolExecutor(10) as pool:
        for i, result in enumerate(pool.map(compare, files),1):
            if result is not None:
                count += 1
                size += result
            if i%100==0:
                print(count, 'matches in', i, 'requests', flush=True)
    print(f'{count}/{len(files)} public files matched, {size} bytes.', flush=True)
    if count!=len(files):
        raise SystemExit(1)
