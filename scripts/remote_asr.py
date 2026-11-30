"""Remote ASR hypotheses only; never silently promotes to verified alignment."""
import argparse,hashlib,json,math,os,time,unicodedata
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel

p=argparse.ArgumentParser();p.add_argument('--audio',required=True);p.add_argument('--mode',choices=['sample','full'],default='sample');p.add_argument('--out',default='results');args=p.parse_args()
out=Path(args.out);out.mkdir(exist_ok=True,parents=True)
expected='e59eba178ac928c8ef67c944ea34c8cd94d6baeb60ca8c12848347c90102c42a'
sha=hashlib.file_digest(open(args.audio,'rb'),'sha256').hexdigest()
if sha!=expected:raise RuntimeError('Original audio checksum mismatch; refusing ASR')
started=time.time();model_id='Systran/faster-whisper-large-v3'
print('Loading',model_id,'CPU int8; this is ASR, not forced alignment.',flush=True)
model=WhisperModel(model_id,device='cpu',compute_type='int8',cpu_threads=min(os.cpu_count() or 2,4),num_workers=1)
rows=[];metadata={'status':'UNVERIFIED_ASR_HYPOTHESIS','mode':args.mode,'model':model_id,'audio_sha256':sha,'language':'bn','initial_prompt':'মিঠু, রেহানা খালা, মৌ, নাঈম, সুমন।','limitations':['Not forced alignment.','Not speaker diarization.','ASR words and timestamps require script comparison and listening review.','Chunk boundary words may be omitted, repeated or truncated.','Resampling for inference only; original audio unchanged.']}
with sf.SoundFile(args.audio) as f,(out/'segments.jsonl').open('w') as stream:
 sr=f.samplerate;duration=len(f)/sr;limit=min(60,duration) if args.mode=='sample' else duration
 metadata.update(original_duration=duration,analysed_limit=limit)
 offset=0
 while offset<limit:
  f.seek(round(offset*sr));pcm=f.read(min(round(60*sr),round((limit-offset)*sr)),dtype='float32')
  if pcm.ndim>1:pcm=pcm.mean(axis=1)
  g=math.gcd(sr,16000);samples=resample_poly(pcm,16000//g,sr//g).astype(np.float32)
  segments,_=model.transcribe(samples,language='bn',task='transcribe',beam_size=5,temperature=0,word_timestamps=True,vad_filter=False,condition_on_previous_text=False,initial_prompt=metadata['initial_prompt'])
  low=offset+(2 if offset else 0);high=min(offset+58,limit) if offset+60<limit else limit
  for s in segments:
   start=offset+s.start;end=offset+s.end
   if not low<=(start+end)/2<=high:continue
   r={'id':len(rows),'start':round(start,3),'end':round(end,3),'text':s.text.strip(),'chunk_offset':offset,'avg_logprob':s.avg_logprob,'no_speech_prob':s.no_speech_prob,'words':[{'start':round(offset+w.start,3),'end':round(offset+w.end,3),'text':w.word,'probability':w.probability} for w in (s.words or [])]}
   rows.append(r);stream.write(json.dumps(r,ensure_ascii=False)+'\n');stream.flush()
   print(f'{start:.2f}–{end:.2f} | {s.text}',flush=True)
  offset+=56
metadata['elapsed_seconds']=round(time.time()-started,2)
letters=[c for r in rows for c in r['text'] if unicodedata.category(c).startswith('L')]
bn=sum('\u0980'<=c<='\u09ff' for c in letters)
checks={'bengali_letter_share':bn/max(1,len(letters)),'bengali_letter_count':bn,'segment_count':len(rows),'last_hypothesis_end':max((r['end'] for r in rows),default=0),'human_verified':False}
checks['sanity_pass_only']=checks['bengali_letter_share']>=.8 and bn>=100 and checks['last_hypothesis_end']>=limit-12
checks['meaning']='Automated script/coverage sanity only; NOT transcription accuracy or timing approval.'
(out/'asr.json').write_text(json.dumps({'metadata':metadata,'checks':checks,'segments':rows},ensure_ascii=False,indent=2))
def tc(t):
 ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
(out/'hypothesis.srt').write_text('\n\n'.join(f'{i+1}\n{tc(r["start"])} --> {tc(r["end"])}\n{r["text"]}' for i,r in enumerate(rows))+'\n')
(out/'review.md').write_text('# UNVERIFIED remote ASR\n\n'+json.dumps(checks,ensure_ascii=False,indent=2)+'\n\nNo word-perfect alignment, voice-count, speaker or playback verification is claimed.\n')
print(json.dumps(checks),flush=True)
if not checks['sanity_pass_only']:raise SystemExit(2)
