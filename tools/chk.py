import json,hashlib,subprocess,os
from eng import *
import soundfile as sf
new=json.load(open('/home/claude/bit-planeti/src/tr.json'));old=json.loads(subprocess.check_output(['git','-C','/home/claude/bit-planeti','show','HEAD:src/tr.json']))
for w,l in enumerate(('de','en')):
    r=asr(l)
    for k,v in new.items():
        if k in old and old[k]==v:continue
        f='outt/'+hashlib.md5((l+':'+v[w]).encode()).hexdigest()+'.wav'
        if not os.path.exists(f):print('MISSING',l,v[w],flush=True);continue
        x,sr=sf.read(f,dtype='float32');h=hear(r,x,sr);q=sim(h,v[w])
        if q<.88:print(f'{q:.2f} {l} | {v[w]} | {h}',flush=True)
print('CHK OK')
