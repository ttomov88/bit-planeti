import hashlib,json,re
from eng import *
import soundfile as sf
md=lambda s:hashlib.md5(s.encode()).hexdigest()+'.wav'
R={'de':['Laika flog im Jahr 1957.','Wann jagen die meisten Eulen?','Warum niesen wir?','Acht Bits sind ein Byte.','Wo ist Weliko Tarnowo?','Das ist Weliko Tarnowo.','Wo ist Dobritsch?','Wir suchen Wraza.','Wo lebt der Gorilla?','Wo lebt der Blaue Pfau?','Polen.','Kirschen.','Baden im Meer.','die Schulter','der Ellbogen','der Hals'],'en':['Laika flew in 1957.','What did Diplodocus eat?','What was an ichthyosaur?','the shoulder','the elbow','the neck']}
R['en']+=[l.split(' | ')[1] for l in open('/tmp/chk.log') if re.match(r'0\.\d+ en',l) and float(l[:4])<.8 and not re.search('hundred|thousand',l)]
SAY={'Laika flog im Jahr 1957.':'Laika flog im Jahr neunzehnhundertsiebenundfünfzig.','Laika flew in 1957.':'Laika flew in nineteen fifty-seven.'}
t=sup()
for l,L in R.items():
    r=asr(l)
    for x in dict.fromkeys(L):
        b=None
        for st in(8,14,20):
            for sp in(.95,.88,1.02):
                y=SAY.get(x,x);y=y if y[-1] in'.?!' else y+'.'
                a,sr=gen(t,y,l,sid=2,speed=sp,steps=st);h=hear(r,a,sr);q=sim(h,x)
                if b is None or q>b[0]:b=(q,h,a,sr)
                if q>.97:break
            if b[0]>.97:break
        print(f'RR {b[0]:.2f} {l} {x} | {b[1]}',flush=True);sf.write('outt/'+md(l+':'+x),b[2],b[3],subtype='PCM_16')
k='de|der Hase';r=asr('de');b=max(((sim(hear(r,a,sr),'der Hase'),a,sr) for sp in(.8,.9,1,1.1) for st in(8,16) for a,sr in[gen(t,'der Hase.','de',sid=2,speed=sp,steps=st)]),key=lambda z:z[0]);print('RR',b[0],k);sf.write('out/'+md(k),b[1],b[2],subtype='PCM_16')
