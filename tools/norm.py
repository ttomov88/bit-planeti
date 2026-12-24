import re
U=['нула','едно','две','три','четири','пет','шест','седем','осем','девет','десет','единадесет','дванадесет','тринадесет','четиринадесет','петнадесет','шестнадесет','седемнадесет','осемнадесет','деветнадесет']
T=['','','двадесет','тридесет','четиридесет','петдесет','шестдесет','седемдесет','осемдесет','деветдесет']
def num(n,m=False):
    if n==100:return 'сто'
    if n<20: return {1:'един',2:'два'}.get(n,U[n]) if m else U[n]
    return T[n//10]+(' и '+num(n%10,m) if n%10 else '')
LET={'а':'а','ъ':'ъ','о':'о','у':'у','е':'е','и':'и','ю':'ю','я':'я','й':'и кратко','ь':'ер малък','щ':'щъ','кс':'ксъ'}
let=lambda c:LET.get(c,c+'ъ')
def spoken(k):
    l,t=k.split('|',1)
    if l!='bg':
        return l,(t if re.search(r'[.!?]$',t) else t+'.')
    if t=='до' or len(t)>2: pass
    elif len(t)==1: return l,let(t)+'.'
    t=re.sub(r'[„“"]','',t)
    t=t.replace('9,99 €','девет евро и деветдесет и девет цента.')
    t=re.sub(r'[^\w\s.,!?:;…\-]','',t).replace('ѝ','и').strip()
    t=re.sub(r'^Тук буквата звучи (\w+)\.$',lambda m:'Тук буквата звучи '+let(m[1])+'.',t)
    t=re.sub(r'^Следващата започва с (\w)…$',lambda m:'Следващата започва с '+let(m[1].lower())+'.',t)
    YR={'1969 година':'хиляда деветстотин шестдесет и девета година','1961 година':'хиляда деветстотин шестдесет и първа година','1979 година':'хиляда деветстотин седемдесет и девета година','1903 година':'хиляда деветстотин и трета година','2925 метра':'две хиляди деветстотин двадесет и пет метра'}
    for a,b in YR.items():t=t.replace(a,b)
    t=re.sub(r'\d+',lambda m:num(int(m[0]),bool(re.match(r'\s*(кристал|час|ключ|диаман)',t[m.end():])) or t.startswith('Сега')),t)
    t=re.sub(r'\b[А-Я]{3,}\b',lambda m:m[0].capitalize(),t)
    t=t[0].upper()+t[1:]
    t=t.rstrip(' :,…')
    return l,(t if re.search(r'[.!?]$',t) else t+'.')

import json as _j
S_=_j.load(open('/home/claude/tts/stress.json'))
def stressed(k):
    """Текст за озвучаване със знак за ударение след ударената гласна."""
    l,s=spoken(k)
    if l!='bg': return l,s
    def f(m):
        w=m[0];v=S_.get(w.lower())
        if w.lower()=='часа' and 'показва' in s: v='часА'
        if not v or len(re.findall('[аъоуеиюя]',w.lower()))<2: return w
        return ''.join(c+('\u0301' if q.isupper() else '') for c,q in zip(w,v))
    return l,re.sub('[А-Яа-яѝ]+',f,s)
