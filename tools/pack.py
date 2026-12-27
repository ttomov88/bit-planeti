"""Пакети: 0 = немски/английски думи (в страницата), следват немските и английските реплики (отделни файлове voice-de-N.js, voice-en-N.js)."""
import json,hashlib,subprocess,numpy as np,os,base64,glob
import soundfile as sf
from concurrent.futures import ThreadPoolExecutor as P
A='/home/claude/bit-planeti/';h=lambda s:hashlib.md5(s.encode()).hexdigest()+'.wav'
d=json.load(open('phr.json'));T=json.load(open(A+'src/tr.json'));J=[(k,'out/'+h(k),0) for k in d if not k.startswith('bg')]
for w,l in enumerate(('de','en')):J+=[(l+':'+k,'outt/'+h(l+':'+v[w]),w+1) for k,v in T.items()]
def enc(j):
    x,sr=sf.read(j[1],dtype='float32');i=np.where(np.abs(x)>.012)[0];x=x[max(0,i[0]-int(.03*sr)):i[-1]+int(.1*sr)]
    r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=np.clip(x*min(.12/r,.97/np.abs(x).max()),-1,1);n=int(.02*sr);x[-n:]*=np.linspace(1,0,n)
    return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','24000','-b:a',j[2],'-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=x.astype('float32').tobytes(),capture_output=True,check=True).stdout
F=sorted({j[1] for j in J})
EN={f for k,f,w in J if w==2}
with P(3) as p:B=dict(zip(F,p.map(lambda f:enc((0,f,'32k')),F)))
packs=[];I={};ext={};seen={}
for g in range(3):
    packs.append(bytearray())
    for k,f,w in J:
        if w!=g:continue
        if f in seen and seen[f][3]==g:I[k]=seen[f][:3];continue
        if len(packs[-1])>1_000_000:packs.append(bytearray())
        I[k]=[len(packs)-1,len(packs[-1]),len(B[f])];seen[f]=I[k]+[g];packs[-1]+=B[f]
        if g:ext[len(packs)-1]=('','de','en')[g]
for f in glob.glob(A+'voice-??-*.js'):os.remove(f)
b64=[base64.b64encode(bytes(b)).decode() for b in packs];E={}
for i in sorted(ext):E[i]=f'voice-{ext[i]}-{sum(ext[q]==ext[i] for q in ext if q<i)}.js';open(A+E[i],'w').write(f'VOICE_PACKS.h{i}="{hashlib.md5(bytes(packs[i])).hexdigest()[:8]}";VOICE_PACKS[{i}]="{b64[i]}";\n')
S=lambda i,s:f'<script type="text/plain" id="{i}">{s}</script>\n'
open(A+'voice/voice.html','w').write(S('voice-index',json.dumps({'n':len(packs),'k':I,'ext':E,'h':{i:hashlib.md5(bytes(packs[i])).hexdigest()[:8] for i in ext}},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))+''.join(S(f'voice-{i}',b) for i,b in enumerate(b64) if i not in ext)+'<i hidden></i>\n')
print(len(I),[len(b)//1000 for b in packs],E)
