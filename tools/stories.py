"""tools/tr/stories.txt → src/stories.json и репликите в src/tr.json"""
import json,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;L=[];TR={}
for l in (R/'tools/tr/stories.txt').read_text().split('\n'):
    if not l or l[0]=='#':continue
    k,v=l.split(' ',1)
    if k in '123':L.append([int(k),v,[],[]])
    elif k=='S':p=v.split('|');assert len(p)==3,l;L[-1][2].append(p);TR[p[0]]=p[1:]
    elif k=='Q':p=v.split('|');assert len(p)==4,l;L[-1][3].append([p[:3],int(p[3])-1]);TR[p[0]]=p[1:3]
    else:a=[x.split(';') for x in v.split('/')];assert len(a)==3 and all(len(x)==3 for x in a),l;L[-1][3][-1].append(a)
for s in L:assert (len(s[2]),len(s[3]))==[(3,2),(4,3),(6,3)][s[0]-1],s;assert all(q[1]<len(s[2]) for q in s[3])
O=[[s[1:] for s in L if s[0]==i] for i in(1,2,3)];print([len(x) for x in O],len(TR))
(R/'src/stories.json').write_text(json.dumps(O,ensure_ascii=False,separators=(',',':')))
for p in[R/'src/tr.json']+[pathlib.Path(a) for a in sys.argv[1:]]:
    t=json.loads(p.read_text())
    for k,v in TR.items():
        if k in t and t[k]!=v:print('разлика',k,t[k])
    t.update(TR);p.write_text(json.dumps(t,ensure_ascii=False,separators=(',',':')))
