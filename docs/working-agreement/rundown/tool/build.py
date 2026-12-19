"""Build a standalone, offline discussion board from the editable Markdown cards and orders."""
from __future__ import annotations
import base64, hashlib, html, json, os, re, sys
from pathlib import Path

TOOL = Path(__file__).resolve().parent
ROOT = TOOL.parent
AGENTS = ROOT.parents[2]
SLUGS = ('table', 'story', 'needs', 'homes', 'skills')
QUESTION = re.compile(r'\[Discussion ([A-Z]\d+)\]\(([^)]+)\)')
CARD = re.compile(r'^# ([A-Z]{2}\d{2}) · (.+)$', re.M)
SOURCE = re.compile(r'\[([^\]]+) · L(\d+)(?:–(\d+))?\]\(([^)]+)#L(\d+)\)\n\n> ([^\n]+)')
LINK = re.compile(r'\[([A-Z]{2}\d{2}) · ([^\]]+)\]\(([^)]+)\)')
SECTIONS = {'FR':'Working together','GL':'Working goal','AT':'Attention','EV':'Evidence','CH':'Decisions','CM':'Communication','CT':'Integrity','ST':'Continuity','OP':'Authority','WK':'Practice','DL':'Placement','DN':'Completion'}

def local(link, start):
    return Path(os.path.relpath(start/link, ROOT)).as_posix()

def digest(value):
    return hashlib.sha256(value).hexdigest()

def text_only(text):
    text = html.unescape(text).strip()
    text = re.sub(r'^\s*(?:[-*] |\d+\. )','',text)
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',text)
    return re.sub(r'\s+', ' ', re.sub(r'[*`]', '',text)).strip()

def read_card(file):
    body = file.read_text()
    key, title = CARD.search(body).groups()
    assert file.stem.startswith(key.lower()+'-'), file
    question, topic = QUESTION.search(body).groups()
    topic_text = (file.parent/topic).read_text()
    fields = dict(re.findall(r'^## ([^\n]+)\n\n(.+?)(?=\n\n## |\Z)',body,re.M|re.S))
    prompt = fields['Open question'].strip()
    assert any(line.startswith('| '+question+' | '+prompt+' |') for line in topic_text.splitlines()), (file,question)
    label, first, last, source, anchor, excerpt = SOURCE.fullmatch(fields['Source'].strip()).groups()
    assert first==anchor
    src=file.parent/source
    if src.is_file():
        exact=' '.join(x.strip() for x in src.read_text().splitlines()[int(first)-1:int(last or first)] if x.strip())
        if excerpt not in exact:
            raise ValueError(f'{key} · Recheck changed evidence at {src}:{first}. The recorded excerpt was not found.')
    elif '--allow-missing-sources' not in sys.argv:
        raise ValueError(f'{key} · Missing local reference {src}. Use --allow-missing-sources only away from the source checkout.')
    else:
        print('Unverified local source', key, source)
    refs = LINK.findall(fields['Builds on'])
    for card, name, path in refs:
        assert (file.parent/path).read_text().splitlines()[0] == f'# {card} · {name}', (key,card)
    assert len(set(x[0] for x in refs)) == len(refs)
    label_line=label+' · L'+first+('–'+last if last else '')
    if label.startswith('V2'):origin='V2'
    elif label.startswith('James'):origin='James'
    elif label.startswith('Current'):origin='Guide'
    elif label.startswith('Assistant'):origin='Draft'
    elif label.startswith('Veracity'):origin='Veracity'
    else:origin='V1'
    return dict(id=key, title=title, part=SECTIONS[key[:2]], question=question, prompt=prompt,
                topic=local(topic,file.parent), forIt=fields['What this could help with'].strip(),
                against=fields['Tradeoff to examine'].strip(), origin=origin, label=label_line,
                source=local(source,file.parent)+'#L'+anchor, quote=text_only(excerpt),
                path=file.relative_to(ROOT).as_posix(), needs=[x[0] for x in refs])

def read_order(name, cards):
    path=ROOT/'orders'/(name+'.md')
    intro,*blocks=path.read_text().split('\n## ')
    seen=set()
    groups=[]
    for n,block in enumerate(blocks,1):
        head,description,links=block.strip().split('\n\n',2)
        ids=[]
        for line in links.splitlines():
            key,title,link=LINK.fullmatch(line.removeprefix('- ')).groups()
            assert key not in seen and cards[key]['title']==title and local(link,path.parent)==cards[key]['path'], (name,line)
            ids.append(key)
            seen.add(key)
        groups.append(dict(key=name+str(n),title=head,tip=description,ids=ids))
    if name in ('story','needs','homes'):
        assert seen==set(cards), (name,seen^set(cards))
    return dict(name=intro.splitlines()[0][2:],lead=intro.splitlines()[2],groups=groups)

def read_exercise():
    text=(ROOT/'critical-reading.md').read_text()
    claim=re.search(r'Suppose someone says, “([^”]+)”',text).group(1)
    rows=[[cell.strip() for cell in row.strip('|').split('|')] for row in text.splitlines() if row.startswith('| ') and not row.startswith(('| Given ', '| Evidence available '))]
    sources=[row for row in rows if len(row)==3]
    cases=[row for row in rows if len(row)==4]
    assert len(sources)==4 and len(cases)==2
    return dict(claim=claim,sources=sources,cases=cases)

def make_index(cards, views):
    out=['# Card index','', '[Open the visual board](index.html) · [Reading guide](README.md) · [Source coverage](source-map.md)','',
         'Every link opens the individual Markdown file. Select a stable ID in conversation to discuss a single piece. The sequence below is a proposed narrative.']
    for group in views['story']['groups']:
        out+=['','## '+group['title'],'',group['tip'],'','| Card | Evidence | Question |','|---|---|---|']
        for k in group['ids']:
            c=cards[k]
            out.append(f"| [{k} · {c['title']}]({c['path']}) | [{c['label']}]({c['source']}) | [{c['question']}]({c['topic']}) |")
    return '\n'.join(out)+'\n'

def make_map(cards):
    data=json.loads((AGENTS/'plugins/veracity-actions/catalog.json').read_text())
    rows=re.findall(r'^\| ([A-G0-9][0-9.]*) \|',(AGENTS/'plugins/veracity-actions/docs/ACTION-MAP.md').read_text(),re.M)
    assert len(rows)==len(set(rows))==45
    assert len(data['skills'])==16
    out=['# From source to discussion card','','[Board](index.html) · [Card index](card-index.md) · [Original action map](../../../plugins/veracity-actions/docs/ACTION-MAP.md) · [Catalog](../../working-agreement.md)','',
         'This is an index of evidence and relationships. The section match identifies where to start reading. The older skeleton proposed the actions. A link establishes no implementation, dependency guarantee or decision.',
         '','## V2 labels','','| Source | Directly anchored cards | Related proposed actions |','|---|---|---|']
    for label in rows:
        chosen=[c for c in cards.values() if c['label'].startswith('V2 · '+label+' · L')]
        assert chosen, label
        act=[i['name'] for i in data['skills'] if label in i['source_sections']]
        out.append('| ['+label+']('+chosen[0]['source']+') | '+' · '.join(f"[{c['id']} · {c['title']}]({c['path']})" for c in chosen)+' | '+(', '.join(act) or 'Cross-cutting principle')+' |')
    out+=['','## All sixteen action proposals','','Each action below is a historical stub. The section numbers come from its own catalog entry. The [skill review](skills.md) considers other groupings.','','| Action | Earlier family | V2 references |','|---|---|---|']
    for x in data['skills']:
        out.append('| ['+x['name']+'](../../../plugins/veracity-actions/skills/'+x['name']+'/SKILL.md) | '+x['group']+' | '+', '.join(x['source_sections'])+' |')
    out+=['','## Other sources','','The live guide, James’s words, earlier alternatives and open assistant drafts also supply cases. These entries keep their own status.','',
          '| Basis | Card |','|---|---|']
    for c in cards.values():
        if c['origin']=='V2' and 'Precedence' not in c['label']:continue
        out.append(f"| [{c['label']}]({c['source']}) | [{c['id']} · {c['title']}]({c['path']}) |")
    return '\n'.join(out)+'\n'

def save(path, content):
    if '--check' in sys.argv:
        if not path.exists() or path.read_text()!=content:raise ValueError('Stale output '+path.name)
    else:path.write_text(content)

def main():
    files=sorted((ROOT/'cards').glob('*.md'))
    cards={c['id']:c for c in map(read_card,files)}
    assert len(cards)==len(files)
    def walk(key,visited):
        if key in visited:raise ValueError(f'Cycle at {key} through {visited}')
        for dep in cards[key]['needs']:walk(dep,visited+(key,))
    for key in cards:walk(key,())
    orders={k:read_order(k,cards) for k in SLUGS}
    for name in ('homes','needs','story','skills'):
        for group in orders[name]['groups']:
            for card in group['ids']:cards[card]['purpose' if name=='needs' else name]=group['title']
    bundle={'cards':cards,'views':orders,'exercise':read_exercise()}
    bundle['revision']=digest(json.dumps(bundle,sort_keys=True,ensure_ascii=False).encode())[:12]
    data=json.dumps(bundle,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    if '--data' in sys.argv:
        print(data)
        return
    save(ROOT/'card-index.md',make_index(cards,orders))
    save(ROOT/'source-map.md',make_map(cards))
    if '--index-only' in sys.argv:return
    font_dir=AGENTS/'skills/design/design-print-kits/assets/fonts'
    font=base64.b64encode((font_dir/'Karla-Variable.ttf').read_bytes()).decode()
    page=(TOOL/'shell.html').read_text()
    for name,marker in [('table-columns','BOARD'),('diagram-project','TRACE')]:
        svg,=list((TOOL/'icons'/name).glob('*.svg'))
        assert digest(svg.read_bytes())==json.loads(svg.with_suffix('.svg.json').read_text())['output_sha256']
        page=page.replace('@@'+marker+'@@',svg.read_text())
    page=page.replace('@@DATA@@',data).replace('@@CSS@@',(TOOL/'styles.css').read_text()).replace('@@FONT@@',font)
    license_text=re.sub(r' (?=\n)', '&#32;', html.escape((font_dir/'OFL.txt').read_text()))
    page=page.replace('@@OFL@@',license_text).replace('@@APP@@',(TOOL/'model.js').read_text()+'\n'+(TOOL/'app.js').read_text())
    assert not re.search(r'@@[A-Z]+@@',page)
    save(ROOT/'index.html',page)
    print(f"{len(cards)} cards · {sum(len(c['needs']) for c in cards.values())} dependencies · {len(orders)} views · {bundle['revision']} · {len(page.encode())} bytes")
if __name__=='__main__':main()
