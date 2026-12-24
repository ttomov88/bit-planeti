import json,re
from num2words import num2words as nw
C=json.load(open('../cap2.json'));T={}
for l in open('t.txt'):
    if l.strip():
        a,b,c=l.rstrip('\n').split('|');T[a]=(b,c)
D=lambda n:nw(n,lang='de');E=lambda n:nw(n,lang='en')
PL={'Мер':('Mer','Mer'),'М':('M','M'),'Вен':('Ven','Ven'),'В':('V','V'),'Зем':('Erd','Ear'),'З':('E','E'),'Мар':('Mar','Mar'),'Юпи':('Jup','Jup'),'Ю':('J','J'),'Сат':('Sat','Sat'),'С':('S','S'),'Ура':('Ura','Ura'),'У':('U','U'),'Неп':('Nep','Nep'),'Н':('N','N')}
for k,(a,b) in PL.items():T[f'Следващата започва с {k}…']=(f'Der nächste beginnt mit {a}.',f'The next one starts with {b}.')
BO={'глава':('der Kopf','the head'),'око':('das Auge','the eye'),'нос':('die Nase','the nose'),'уста':('der Mund','the mouth'),'ухо':('das Ohr','the ear'),'корем':('der Bauch','the tummy'),'ръка':('die Hand','the hand'),'коляно':('das Knie','the knee'),'стъпало':('der Fuß','the foot')}
ac=lambda s:s.replace('der ','den ',1) if s.startswith('der ') else s
for k,(a,b) in BO.items():T[k]=(a,b);T[f'Това е {k}.']=(f'Das ist {a}.',f'This is {b}.');T[f'Търсим {k}.']=(f'Wir suchen {ac(a)}.',f'We are looking for {b}.')
Q={15:('viertel nach','quarter past'),30:(None,'half past'),45:('viertel vor','quarter to')}
def num(k):
    n=[int(x) for x in re.findall(r'\d+',k)];f=re.sub(r'\d+','N',k);a=n[0]
    one=lambda x,e:('ein' if x==1 else D(x),)[0]
    if f=='N кристала.':return f'{D(a).capitalize()} Kristalle.',f'{E(a).capitalize()} crystals.'
    if f=='Да, N!':return f'Ja, {D(a)}!',f'Yes, {E(a)}!'
    if f=='Да, N часа.':return f'Ja, {D(a)} Uhr.',f"Yes, {E(a)} o'clock."
    if f in('Да, N час и N минути.','Да, N часа и N минути.'):
        h,m=n;g='ein' if h==1 else D(h);x=h%12+1;return f'Ja, {g} Uhr {D(m)}.',f"Yes, {Q[m][1]} {E(x if m==45 else h)}."
    if f=='Дал си N евро.':return f'Du hast {"einen" if a==1 else D(a)} Euro gegeben.',f'You gave {E(a)} euro{"" if a==1 else "s"}.'
    if f=='Колко е N':return f'Wie viel ist {D(a)}',f'How much is {E(a)}'
    if f in('Сега е N.','Сега са N.'):return (f'Jetzt ist es einer.' if a==1 else f'Jetzt sind es {D(a)}.'),(f'There is one now.' if a==1 else f'There are {E(a)} now.')
    if f=='Сложи N кристала в ракетата.':return f'Leg {D(a)} Kristalle in die Rakete.',f'Put {E(a)} crystals in the rocket.'
    if f=='Сложи N плюс N кристала в ракетата.':return f'Leg {D(a)} plus {D(n[1])} Kristalle in die Rakete.',f'Put {E(a)} plus {E(n[1])} crystals in the rocket.'
    if f=='Това струва N евро.':return f'Das kostet {D(a)} Euro.',f'This costs {E(a)} euros.'
    if f=='минус N?':return f'minus {D(a)}?',f'minus {E(a)}?'
    if f=='плюс N?':return f'plus {D(a)}?',f'plus {E(a)}?'
miss=[]
for k in C:
    if k in T:continue
    r=num(k) if re.search(r'\d',k) else None
    if r:T[k]=r
    else:miss.append(k)
print(len(T),'без превод:',miss);print([ (k,T[k]) for k in list(T)[-300::23]])
json.dump(T,open('tr.json','w'),ensure_ascii=False,indent=0)
