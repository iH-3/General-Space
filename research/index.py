"""从逐题记录刷新总表，或用 --check 仅校验。仅依赖 Python 标准库。"""
from collections import Counter
from pathlib import Path
import argparse
import re

root = Path(__file__).resolve().parents[1]
records = root / 'research/records.md'
index = root / 'QUESTIONS.md'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
states = ['部分', '待研究', '已证', '反例']


def require(test, message):
    if not test:
        raise SystemExit(message)


text = records.read_text(encoding='utf-8')
groups, entries = {}, {}
group = None
for block in re.split(r'(?=^##{1,2} )', text, flags=re.M):
    if block.startswith('## '):
        group, name = block.splitlines()[0][3:].split('　', 1)
        require(group not in groups, '重复主题 ' + group)
        groups[group] = name
    if not block.startswith('### '):
        continue
    lines = block.splitlines()
    key, title = lines[0][4:].split('　', 1)
    require(re.fullmatch('[A-Z][0-9]{2,}', key) and key[0] == group, '题号或分组错误 ' + key)
    require(key not in entries and title.strip(), '题号重复或标题空缺 ' + key)
    marker = f'<a id="{key.lower()}"></a>'
    require(text.count(marker) == 1 and marker+'\n\n'+lines[0] in text, '锚点不匹配 ' + key)
    state = lines[2].split('**')[1]
    require(state in states and '](' in lines[2], '状态或出处错误 ' + key)
    require(any(l.startswith('关联　') for l in lines) and lines[4].strip(), '缺正文或关联 ' + key)
    entries[key] = (state, title)
old = (root/'reading/v4/RESEARCH.md').read_text(encoding='utf-8')
legacy = set(re.findall(r'^### ([A-F]\d\d)　', old, re.M))
require(not (legacy - entries.keys()), '旧题缺失 '+str(legacy - entries.keys()))
counts = Counter(v[0] for v in entries.values())
prefix, marker, _ = index.read_text(encoding='utf-8').partition('<!-- index -->')
require(marker, '缺少总表标记')
out = ['## 按状态查找', '', f'共 **{len(entries)}** 项，其中 **{counts["部分"]+counts["待研究"]}** 项仍有待完成的工作。', '',
       '| 主题 | '+' | '.join(states)+' | 合计 |', '| --- | ---: | ---: | ---: | ---: | ---: |']
for group, name in groups.items():
    keys = [k for k in entries if k.startswith(group)]
    n = Counter(entries[k][0] for k in keys)
    out.append(f'| [{group}　{name}](research/records.md#{keys[0].lower()}) | '+
               ' | '.join(str(n[s]) for s in states)+f' | {len(keys)} |')
out.append('| **合计** | '+' | '.join(str(counts[s]) for s in states)+f' | {len(entries)} |')
for state in states:
    out += ['', f'### {state}（{counts[state]}）', '']
    for k, (s, title) in sorted(entries.items()):
        if state == s:
            out.append(f'- [{k}](research/records.md#{k.lower()})　{title}')
result = prefix+marker+'\n\n'+'\n'.join(out)+'\n'
for file, body in [(records,text),(index,result),(root/'research/README.md',(root/'research/README.md').read_text(encoding='utf-8'))]:
    for label, href in re.findall(r'\[([^\]\n]+)\]\(([^)\n]+)\)', body):
        if '://' in href:
            continue
        target, _, frag = href.partition('#')
        path = (file.parent/target).resolve() if target else file
        require(path.is_file(), f'{file.name} 缺文件 {href}')
        if path == records and frag:
            require(frag.upper() in entries and frag == frag.lower(), '未知题号 '+href)
            if re.fullmatch('[A-Z][0-9]{2,}',label):
                require(label == frag.upper(), '题号与链接不符 '+label)
        if re.fullmatch('L[0-9]+',frag):
            require(0 < int(frag[1:]) <= len(path.read_bytes().splitlines()), '行号越界 '+href)
if args.check:
    require(index.read_text(encoding='utf-8') == result, '总表过期，请运行 python3 research/index.py')
else:
    index.write_text(result,encoding='utf-8')
print(len(entries), dict(counts), '旧编号',len(legacy))
