"""Limited user-authorized, memory-bounded local ASR. NOT verified alignment.
Original WAV is read-only. Derived 16kHz chunks exist in memory only.
"""
import json,time,traceback,hashlib,os
from pathlib import Path
import soundfile as sf
import numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
ROOT=Path('/home/user/mithu-production');OUT=ROOT/'production/asr';OUT.mkdir(exist_ok=True)
AUDIO=Path('/home/user/google_drive/Generated Audio November 30, 2026 - 12_04PM.wav')
status={'state':'starting','model':'Systran/faster-whisper-small','language':'bn','device':'cpu','compute_type':'int8','cpu_threads':2,'beam_size':3,'word_timestamps':True,'method':'chunked Whisper ASR, NOT transcript forced alignment','verification':'UNVERIFIED_MACHINE_OUTPUT','started_at':time.time(),'chunk_seconds':60,'overlap_seconds':4,'previous_attempts':['small: PyAV metadata_errors incompatible; bypassed using soundfile','small full-duration: killed exit 137, likely memory limit'],'limitations':['Chunk-boundary words may be incomplete, missing or duplicated.','No speaker diarization or actual listening verification.','Small model Bengali recognition may be inaccurate.']}
def save():(OUT/'status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2))
save()
try:
 print('Loading small multilingual int8; bounded 60s chunks, 4s overlap.',flush=True)
 model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2,num_workers=1,download_root='/home/user/.cache/mithu-asr')
 status['state']='transcribing';save();records=[]
 with sf.SoundFile(str(AUDIO)) as audio,(OUT/'segments.partial.jsonl').open('w') as f:
  sr=audio.samplerate;duration=len(audio)/sr;status['duration']=duration;save()
  offset=0.;idx=0
  while offset<duration:
   audio.seek(round(offset*sr));pcm=audio.read(round(60*sr),dtype='float32')
   if pcm.ndim>1:pcm=pcm.mean(axis=1)
   from math import gcd
   g=gcd(sr,16000);samples=resample_poly(pcm,16000//g,sr//g).astype(np.float32)
   segs,_=model.transcribe(samples,language='bn',beam_size=3,word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
   lower=offset+(2 if offset>0 else 0);upper=min(offset+58,duration) if offset+60<duration else duration
   for s in segs:
    start=offset+s.start;end=offset+s.end
    if not lower<=(start+end)/2<upper:continue
    r={'id':idx,'chunk_offset':offset,'start':start,'end':end,'text':s.text,'avg_logprob':s.avg_logprob,'no_speech_prob':s.no_speech_prob,'compression_ratio':s.compression_ratio,'words':[{'start':offset+w.start,'end':offset+w.end,'word':w.word,'probability':w.probability} for w in s.words or []]}
    records.append(r);f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();idx+=1
    print(f'{start:.2f}–{end:.2f}s | {s.text}',flush=True)
   status.update(last_chunk_offset=offset,last_audio_end=min(offset+60,duration),segments=len(records));save()
   offset+=56
   if os.environ.get('ASR_SAMPLE_ONLY')=='1':break
 result={'status':'UNVERIFIED_MACHINE_TRANSCRIPT','method':status.copy(),'audio_sha256':hashlib.sha256(AUDIO.read_bytes()).hexdigest(),'duration':duration,'segments':records}
 (OUT/'raw_transcript.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 def tc(t):
  ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
 (OUT/'raw_transcript.srt').write_text('\n\n'.join(f'{i+1}\n{tc(x["start"])} --> {tc(x["end"])}\n{x["text"].strip()}' for i,x in enumerate(records))+'\n')
 status.update(state='sample_completed_unverified' if os.environ.get('ASR_SAMPLE_ONLY')=='1' else 'completed_unverified',elapsed_seconds=time.time()-status['started_at']);save();print(status['state'],flush=True)
except Exception as e:
 status.update(state='failed',error=str(e));save();traceback.print_exc();raise
