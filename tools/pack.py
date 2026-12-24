import json,hashlib,subprocess,numpy as np,os
import soundfile as sf
from concurrent.futures import ThreadPoolExecutor as P
d=json.load(open('phr.json'));A='/home/claude/app/'
def enc(k):
    x,sr=sf.read('out/'+hashlib.md5(k.encode()).hexdigest()+'.wav',dtype='float32')
    i=np.where(np.abs(x)>.012)[0];x=x[max(0,i[0]-int(.03*sr)):i[-1]+int(.1*sr)]
    r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=np.clip(x*min(.12/r,.97/np.abs(x).max()),-1,1)
    n=int(.02*sr);x[-n:]*=np.linspace(1,0,n)
    return len(x)/sr,subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','24000','-b:a','32k','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=x.astype('float32').tobytes(),capture_output=True,check=True).stdout
d={k:v for k,v in d.items() if not k.startswith('bg')}
order=['map','comp','lang','math','geo','logic','sci','eye']
ks=sorted(d,key=lambda k:(order.index(d[k]) if d[k] in order else 99,d[k]))
with P(3) as p:R=list(p.map(enc,ks))
packs=[bytearray()];I={}
for k,(s,b) in zip(ks,R):
    if len(packs[-1])>900000:packs.append(bytearray())
    I[k]=[len(packs)-1,len(packs[-1]),len(b)];packs[-1]+=b
import base64,glob
for f in glob.glob(A+'voice*'):os.remove(f)
T=lambda i,s:f'<script type="text/plain" id="{i}">{s}</script>\n'
open(A+'voice.html','w').write(T('voice-index',json.dumps({'n':len(packs),'k':I},ensure_ascii=False,separators=(',',':')))+''.join(T(f'voice-{i}',base64.b64encode(bytes(b)).decode()) for i,b in enumerate(packs))+'<i hidden></i>\n')
print(len(packs),sum(map(len,packs))/1e6,'MB',round(sum(s for s,_ in R)/60,1),'min')
