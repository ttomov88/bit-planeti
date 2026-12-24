import sherpa_onnx as so,re,time,numpy as np
from difflib import SequenceMatcher as SM
D='/home/claude/tts/dl/x_sherpa-onnx-supertonic-3-tts-int8-2026-05-11/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
W='/home/claude/tts/dl/x_sherpa-onnx-whisper-small/sherpa-onnx-whisper-small/small-'
def sup():
    m=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin')
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
def gen(t,text,l='bg',sid=0,speed=1.0,steps=8):
    g=so.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':l}
    a=t.generate(text,g);return np.array(a.samples,dtype=np.float32),a.sample_rate
def asr(l): return so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language=l,task='transcribe',num_threads=2)
def hear(r,x,sr):
    s=r.create_stream();s.set_option('max_tokens_per_second','25');x=np.concatenate([np.zeros(sr//3,np.float32),x,np.zeros(sr//2,np.float32)]);s.accept_waveform(sr,x);r.decode_stream(s);return s.result.text
nz=lambda s:re.sub(r'[^\w]+',' ',s.lower()).strip()
sim=lambda a,b:SM(None,nz(a),nz(b)).ratio()
