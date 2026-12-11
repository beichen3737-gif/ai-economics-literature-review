"""按 DOI 复核版本去重，核对 vault 中所有反向链接。"""
import argparse
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
VAULT=ROOT/'vault'
LINK=re.compile(r'\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]')

def key(value):
    return value.strip().lower().removeprefix('https://doi.org/').rstrip('/')

def register(path, doi):
    index=VAULT/'索引.md'
    existing=[p for p in VAULT.glob('*.md') if any(key(v)==key(doi) for v in
              re.findall(r'https://doi\.org/([^)\s]+)',p.read_text(encoding='utf8')))]
    if len(existing)>1:
        raise ValueError(f'同一 DOI 对应多篇笔记：{existing}')
    if existing:
        assert f'[[{existing[0].stem}]]' in index.read_text(encoding='utf8')
        return '已有记录，复用 '+existing[0].name
    if not path or not Path(path).is_file():
        raise ValueError('首次归档须提供经过精读的 Markdown 笔记')
    source=Path(path)
    destination=VAULT/source.name
    if destination.exists():
        raise FileExistsError(destination)
    content=source.read_text(encoding='utf8')
    if key(doi) not in content.lower():
        raise ValueError('输入笔记缺少对应 DOI')
    destination.write_text(content,encoding='utf8')
    with index.open('a',encoding='utf8') as f:
        f.write(f'\n- [[{destination.stem}]]　{content.splitlines()[0].lstrip("# ")}\n')
    return '归档 '+destination.name

def audit(target):
    pages={p.stem:p.read_text(encoding='utf8') for p in VAULT.glob('*.md')}
    links={name:set(LINK.findall(body)) for name,body in pages.items()}
    assert not set.union(*links.values()).difference(pages)
    papers=[name for name,body in pages.items() if 'https://doi.org/' in body]
    indexed=links['索引'].intersection(papers)
    assert set(papers)==indexed
    incoming=sorted(name for name,dest in links.items() if target in dest)
    print(f'论文笔记 {len(papers)}，论文索引项 {len(indexed)}。{target} 的来源：'+ '、'.join(incoming))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--doi',required=True)
    p.add_argument('--note')
    p.add_argument('--target',default='Egami-Yamauchi')
    a=p.parse_args()
    audit(a.target)
    print(register(a.note,a.doi))
    audit(a.target)
