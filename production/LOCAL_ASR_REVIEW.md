# Local ASR review — বাংলা timing-এর জন্য গ্রহণযোগ্য নয়

Date: 2026-11-30

## ফলাফল

**Local ASR চেষ্টা করা হয়েছে; audio alignment সম্পন্ন হয়নি।** ব্যবহারকারীর `local_asr_exception` অনুমোদন মেনেই model inference চালানো হয়েছে। কোনো video render বা বাইরের transcription service-এ audio upload করা হয়নি।

### পরীক্ষা

1. `faster-whisper` multilingual **small**, CPU int8: PyAV decoder compatibility error (`metadata_errors`)। PCM WAV-টি soundfile দিয়ে পড়ে সমাধান করা হয়।
2. একই model দিয়ে full-duration input: process exit **137**। RAM সীমা সম্ভাব্য কারণ; OS-level OOM diagnosis নিশ্চিত করা হয়নি।
3. Memory-bounded **base** model: প্রথম 60 s sample, প্রায় **54.3 s** processing। বাংলা ভাষা explicit করা হলেও output-এ অন্য লিপি, romanized শব্দ ও corrupted text। **Rejected.**
4. Memory-bounded **small** model: একই প্রথম 60 s sample, প্রায় **243.9 s** processing। mixed-script/corrupted output; কিছু phonetic মিল আছে, কিন্তু নির্ভরযোগ্য transcript নয়। শেষ emitted hypothesis 50.94 s-এ শেষ; বাকি অংশের coverage প্রতিষ্ঠিত নয়। **Rejected.**

দুই sample-এর output-এ letter হিসেবে গণ্য character-এর Bengali-block share 0%। এটি accuracy metric/WER নয়; কেবল স্পষ্ট script failure-এর diagnostic। Script দেখে ভুল ASR শব্দ বদলে timestamp ঠিক আছে দাবি করা হয়নি। Forced alignment এবং ASR এক নয়।

**পুরো 14:46.990 অডিও এই নিম্নমানের fallback দিয়ে চালানো হয়নি।** এতে অকারণে compute খরচ এবং ভুয়া timing তৈরির ঝুঁকি এড়ানো হয়েছে।

## Original media অক্ষত

Original WAV read-only ব্যবহৃত হয়েছে। কেবল ASR-এর memory input mono float32 16 kHz-এ resample করা হয়েছে; supplied 24 kHz WAV বদলানো হয়নি। মূল SHA-256: `e59eba178ac928c8ef67c944ea34c8cd94d6baeb60ca8c12848347c90102c42a`।

## অতিরিক্ত signal-only checks

সম্পূর্ণ WAV-এ PCM amplitude analysis করা হয়েছে:

- duration: **886.99 s**
- peak: **−0.584 dBFS**
- overall RMS: **−20.217 dBFS**
- exactly full-scale PCM samples: **0 / 21,287,760**
- 20 ms window RMS < −45 dBFS: মোট প্রায় **381.64 s**; 0.30 s বা বেশি এমন 413টি run। এগুলো **low-energy candidates**, confirmed silence নয়।

কোনো full-scale sample না থাকা মানে perceptual distortion/clipping অনুপস্থিত প্রমাণ নয়। Amplitude windows থেকে কোন কথা, speaker, breath, pause বা emotion নিশ্চিত করা যায় না। `signal_qa.json`-এ পদ্ধতি ও run positions আছে।

## এখনো অসম্পূর্ণ

- Audio শোনার verification, actual voice count এবং script fidelity।
- বিশ্বস্ত sentence/word alignment, dialogue attribution timestamps ও shot frames।
- Lip-sync এবং narrative/emotional beats।

তাই `sentence_times.json`, `shot_timing.json`-এর unaligned status অপরিবর্তিত। Character/environment/key-scene/full animation approval-ও হয়নি।

## সংরক্ষিত evidence

- `asr/base-sample/` এবং `asr/small-sample/`: rejected raw machine hypotheses; final captions নয়।
- `asr/validation.json`: test runtime, output diagnosis ও rejection।
- `../scripts/transcribe_audio.py`: bounded ASR attempt, reproducible within a compatible environment।

## কার্যকর recovery

এই sandbox-এ আরও বড় model চাপিয়ে চালানো যুক্তিসংগত নয়। পরবর্তী পথ: পর্যাপ্ত RAM-সহ remote runner-এ উন্নত Bengali ASR/সঠিক forced alignment এবং review, অথবা supplied audio-এর সঙ্গে তৈরি timestamped SRT/VTT/JSON গ্রহণ করে যাচাই। GitHub authentication এখনো প্রতিষ্ঠিত হয়নি; তাই remote job চালু হয়েছে বলা যাবে না। Local video rendering-এর অনুমতি নেই এবং করা হবে না।
