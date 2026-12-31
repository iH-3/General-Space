"""Rebuild the TeX source and question map from the project ledger."""
from collections import Counter
from pathlib import Path
import argparse, re

base = Path(__file__).resolve().parent
root = base.parents[1]
raw = sorted(root.glob('raw/[0-9][0-9]-*/*.tex'))
records = (root/'research/records.md').read_text(encoding='utf-8')
rows = re.findall(r'^### ([A-K]\d\d)　(.+)\n\n\*\*(.+?)\*\*', records, re.M)
volumes = {
    '01': 'B07 B12-14 F01-24',
    '02': 'A01-05 A07-11 A13-14',
    '03': 'B01-06 B08-11 B15-20 J11-16',
    '04': 'A06 A12 A15-21 E12 G01-11 H01-10 I05-06',
    '05': 'C01-03 C08-10 C13-29 I01-04',
    '06': 'C04-07 C11-12 D01-02 J01-10',
    '07': 'D03-11',
    '08': 'E01-11',
    '09': 'K01-25'
}
def keys(spec):
    for part in spec.split():
        first, _, last = part[1:].partition('-')
        for n in range(int(first),int(last or first)+1):
            yield f'{part[0]}{n:02d}'
def generate():
    assigned = [k for spec in volumes.values() for k in keys(spec)]
    if Counter(assigned) != Counter(r[0] for r in rows):
        raise ValueError('各题必须恰有一个主卷，请检查分卷与题录')
    if [f.parent.name[:2] for f in raw] != [f'{n:02d}' for n in range(1,47)]:
        raise ValueError('请核对原稿快照 01–46')
    out = ['% Generated with catalog.py from research/records.md.']
    for f in raw:
        out.append(r'\expandafter\def\csname gsraw'+f.parent.name[:2]+r'\endcsname{'+f.relative_to(root).as_posix()+'}')
    for k,_,_ in rows:
        out.append(r'\expandafter\def\csname gskey'+k+r'\endcsname{'+k.lower()+'}')
    for vol, spec in volumes.items():
        subset = set(keys(spec))
        out.append(r'\expandafter\def\csname gslist'+vol+r'\endcsname{%')
        for k,title,state in rows:
            if k in subset:
                out.append(r'\gsentry{'+k+'}{'+state+'}{'+title+'}%')
        out.append('}')
    return '\n'.join(out)+'\n'

def check_sources():
    for vol in volumes:
        tex, = base.glob(vol+'-*.tex')
        audit = base/('audit-'+vol+'.md')
        body = tex.read_text(encoding='utf-8')
        if not audit.is_file() or r'\volume{'+vol+'}' not in body:
            raise ValueError(f'缺审计或卷号不一致 {vol}')
        for k in re.findall(r'\\qref\{([^{}]+)\}',body):
            if k not in {r[0] for r in rows}:
                raise ValueError(f'{tex.name} 题号错误 {k}')
        for num,ln in re.findall(r'\\src\{([^{}]+)\}\{([^{}]+)\}',body):
            f, = root.glob(f'raw/{num}-*/*.tex')
            if not 1 <= int(ln) <= len(f.read_bytes().splitlines()):
                raise ValueError(f'{tex.name} 原稿 {num} 行号错误 {ln}')
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    opts = parser.parse_args()
    path = base/'catalog.tex'
    data = generate()
    if opts.check:
        if path.read_text(encoding='utf-8') != data:
            raise SystemExit('索引有变动，请检查版本范围后运行 catalog.py')
        check_sources()
    else:
        path.write_text(data,encoding='utf-8')
    print(len(raw),'篇原稿', len(rows),'项问题', {vol:len(list(keys(s))) for vol,s in volumes.items()})
