"""tools/tr/wordp.txt → src/wordp.json и репликите в src/tr.json"""
import json,sys,re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;L=[];TR={}
def add(v):
    p=v.split('|');assert len(p)==3,v;N=[sorted(re.findall(r'\d+',x)) for x in p];assert N[0]==N[1]==N[2],('числата се различават',v)
    assert TR.get(p[0],p[1:])==p[1:],p;TR[p[0]]=p[1:];return p
for l in(R/'tools/tr/wordp.txt').read_text().split('\n'):
    if not l or l[0]=='#':continue
    k,v=l.split(' ',1)
    if k in'123':L.append([int(k),v,[],0,[]])
    elif k=='S':L[-1][2].append(add(v))
    elif k=='Q':L[-1][3]=add(v)
    else:
        for e in v.split(';'):
            a,o,b=re.match(r'(\d+)([-+*:])(\d+)$',e).groups();a,b=int(a),int(b);assert o!=':' or a%b==0;L[-1][4].append([a,o,b,{'+':a+b,'-':a-b,'*':a*b,':':a//b if b else 0}[o]])
for s in L:
    st=s[4];nums=[int(x) for t in s[2] for x in re.findall(r'\d+',t[0])];print(s[0],s[1],' ; '.join(f'{a}{o}{b}={r}' for a,o,b,r in st),nums)
    assert all(0<r<=[10,20,100][s[0]-1] for *_,r in st)
    if len(st)>1:assert st[0][3] in(st[1][0],st[1][2])
O=[[s[1:] for s in L if s[0]==i] for i in(1,2,3)];print([len(x) for x in O],len(TR))
(R/'src/wordp.json').write_text(json.dumps(O,ensure_ascii=False,separators=(',',':')))
for p in[R/'src/tr.json']+[pathlib.Path(a) for a in sys.argv[1:]]:
    t=json.loads(p.read_text())
    for k,v in TR.items():
        if k in t and t[k]!=v:print('разлика',k,t[k],v)
    t.update(TR);p.write_text(json.dumps(t,ensure_ascii=False,separators=(',',':')))
