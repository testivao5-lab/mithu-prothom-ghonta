> HISTORICAL INITIAL REPORT. Current status is in STATUS.md; source publication was later approved and the latest skill supersedes the old repository timing/authentication rules.

# প্রথম ঘণ্টা — Skill ingestion ও প্রাথমিক production brief

## বর্তমান অবস্থা

সংযুক্ত `SKILL_UPGRADED.md` পুরো পড়া হয়েছে। Drive ফোল্ডারের script ও storyboard পুরো পড়া হয়েছে; মূল audio ডাউনলোড করে WAV metadata পরীক্ষা করা হয়েছে। **অডিও শুনে বা speech alignment দিয়ে যাচাই এখনও হয়নি।** কোনো অ্যানিমেশন, design approval, GitHub publication বা render সম্পন্ন হয়নি।

## পাওয়া উপকরণ

| উপকরণ | তথ্য |
|---|---|
| Skill | Audio-First Remotion 2D Story Production |
| Script | স্কুলে দেরি করে আসা ছেলেটা অলস ছিল না — প্রথম ঘণ্টা; 27,163 bytes |
| Storyboard | 179,096 bytes; 14 sequence, 105 proposed shot |
| Audio | WAV PCM, mono, 24 kHz, 16-bit; 42,575,564 bytes |
| মাপা audio duration | **14 মিনিট 46.990 সেকেন্ড** |

## বাধ্যতামূলক production specification

- 1920×1080, 16:9, 30 fps; final H.264 MP4-তে supplied audio synchronized থাকবে।
- Audio হবে timing authority; script হবে অর্থ/সংলাপ/তথ্যের authority; storyboard হবে visual reference।
- Final artwork সম্পূর্ণ code-built Remotion/SVG/CSS/canvas; generative-AI image বা photograph final asset নয়।
- বাস্তব photographic reference খুঁজে দেখে original design তৈরি করতে হবে।
- Character → environment → key-scene: তিনটি explicit approval gate পার না হয়ে full animation নয়।
- অনুমোদনের পরে public GitHub repository; validation, preview ও final render standard GitHub Actions runner-এ। Paid runner অনুমোদিত নয়।
- Original audio বদলানো বা স্থানীয়ভাবে final render করা হবে না।

## গল্পের brief

মিঠু ক্লাস সিক্সের মেধাবী শিক্ষার্থী। স্কুলের আগে মায়ের চায়ের দোকানের কাজ তাকে দেরি ও অনুপস্থিতির দিকে ঠেলে দেয়। সহপাঠী narrator ও শিক্ষক ধীরে ধীরে পরিস্থিতি বোঝেন। সমাজ মিলে মজুরিভিত্তিক সাহায্যের ব্যবস্থা করে, ফলে মিঠু নিয়মিত স্কুলে ফিরতে পারে। পরের বছর সে সুমনের ক্ষেত্রেও আগে কারণ জানতে বলে। সমাপ্তি সব দুঃখ বা দেনা মিটে যাওয়ার গল্প নয়; দায়িত্ব ভাগ করা ও সহমর্মিতার গল্প।

## Audio-led sequence outline — এখনো timecode ছাড়া

1. দেরি ও হাজিরার লাল কালি — shots 01–05।
2. অংকের মেধা ও দোকানের হিসাব — 06–10।
3. পরিবার, ঋণ, বাসস্ট্যান্ডের দোকান — 11–15।
4. ভোর চারটা থেকে সকালের কাজ — 16–24।
5. পড়া, ঘুম, মায়ের বিশ্রামের স্বপ্ন — 25–32।
6. ফলাফল, missed exam, ভুল বিচার — 33–39।
7. বৃষ্টি, অসুস্থতা, ফোসকা, খাতার শেষ পাতা — 40–51।
8. অভিভাবক সভায় মায়ের প্রশ্ন — 52–59।
9. শিক্ষক দোকানে এসে শোনেন — 60–65।
10. দান নয়, কাজের বাস্তব ব্যবস্থা — 66–74।
11. প্রথম ঘণ্টার আগেই ফিরে আসা — 75–81।
12. ফলাফল, নতুন routine, স্যান্ডেল — 82–89।
13. সুমনের পাশে মিঠু — 90–96।
14. পরিবর্তিত সকাল ও দর্শকের প্রতি প্রশ্ন — 97–105।

এগুলি storyboard-এর প্রস্তাব; অডিও align হওয়ার পরে shot ভাগ/একত্র/retime করা যাবে। এই তালিকা থেকে runtime অনুমান করা হয়নি।

## Source conflicts ও সিদ্ধান্ত

1. **পুরোনো audio status:** storyboard বলে অডিও নেই। এখন অডিও পাওয়া গেছে; পুরোনো নোট superseded।
2. **Shot 37 copy error:** narration anchor স্যারের “পড়াশোনা করতে হইলে সময় বের করতে হয়”; animation bullet ভুল করে shot 36-এর মিঠুর সংলাপ বলে। সঠিক teacher dialogue অনুযায়ী sync করতে হবে।
3. **খাতার পরিচয়:** script-এ দেওয়া school math notebook-এর শেষ পাতায় পারিবারিক হিসাব। Shot 50-এর আলাদা personal ledger staging তার সঙ্গে বিরোধী। একই math notebook-এর শেষ পাতা রাখব; দোকানের customer-credit ledger আলাদা।
4. **খাতা আগে খোলা:** shot 06-এ notebook খোলা অথচ script/shot 09 বলে খাতা না খুলেই উত্তর। প্রশ্নের মুহূর্তে বন্ধ খাতা নিশ্চিত করতে হবে; আগে খোলা staging বাধ্যতামূলক নয়।
5. **পোড়া হাত:** ডান হাতের দুই আঙুল। কোন দুই আঙুল script বলে না; design proposal হিসেবে নির্বাচন ও approval প্রয়োজন, source fact হিসেবে ঘোষণা নয়।
6. **পরিষ্কার শার্ট:** ফিরে আসার সময় script স্পষ্ট পরিষ্কার সাদা শার্ট বলে। নতুন শার্টে পুরোনো দাগ জোর করে বহাল নয়; নীল কলম motif রাখা যায়।
7. **অসুস্থ মৌয়ের অবস্থান:** script দোকানের পেছনে ঘর নির্দিষ্ট করে না। Shot 45-এর adjoining sickroom source fact নয়; প্রয়োজন হলে home cutaway, fabricated দোকান-বাড়ি geography নয়।
8. **নাঈমের সময়:** নির্দিষ্ট নিয়মিত shift 04:00–08:30; পরে script-এ স্কুল ছুটির পরও তাকে চা বানাতে দেখা যায়। সেই explicit scene রাখা যাবে, কিন্তু অতিরিক্ত shift/wage amount উদ্ভাবন নয়।
9. **রচনার লেখা:** “আমি বড় হইয়া…” খাতায় লিখিত স্বপ্ন। Source cue sheet মিঠুকে visual speaker বললেও এটিকে স্বয়ংক্রিয়ভাবে in-scene spoken dialogue ধরে lip-sync করা যাবে না; audio ও shot direction মিলিয়ে written-text insert/voice-over বা dialogue treatment নির্ধারণ করতে হবে।
10. **শেষ hold:** storyboard-এর optional 1–2 second hold এখনই যোগ নয়; audio tail ও final timing review-এর পরে সিদ্ধান্ত।

## Continuity ও source fidelity

- তিনটি অ্যালুমিনিয়ামের কেটলি; একই jar, bench, counter geography।
- Narrator-এর নির্দিষ্ট চেহারা/লিঙ্গ উদ্ভাবন নয়; POV treatment প্রস্তাবিত।
- Narrator-এর মা ও customer-দেরও visible speaking role হলে design approval pack-এ অন্তর্ভুক্ত করতে হবে।
- বিশুদ্ধ narration-এ কোনো mouth-sync নয়; direct dialogue-এ শুধু প্রকৃত visual speaker।
- গণিত: 250×5=1250; 2000−1250=750। পরীক্ষায় 92, পরে 96; overall তৃতীয়।
- হিসাব: হাসপাতাল 6,500; দোকানের মাল 1,800; মৌয়ের ওষুধ 220; স্যান্ডেল 150 টাকা।
- নাঈমের নির্দিষ্ট মজুরি, দোকানের বিক্রি, সুমনের সমস্যা, জেলার নাম বা সব দেনা শোধের ঘটনা বানানো নয়।

## প্রস্তুত working files

`production/audio_metadata.json`, `audio_analysis.md`, `transcript.md`, `sentence_times.json`, `dialogue_map.json`, `shot_timing.json`। অসম্পূর্ণ timing data-তে স্পষ্ট NOT_ALIGNED/UNALIGNED status এবং null frame আছে। এগুলি final production timing নয়।

## Security ও remote-production সীমা

চ্যাটে পাঠানো GitHub credential কোনো project file, shell command, source বা log-এ কপি করা হয়নি এবং ব্যবহারও করা হয়নি। সেটি revoke/rotate করা উচিত। এই session-এ GitHub connector unsupported; authenticated CLI/environment credential পাওয়া যায়নি। Secure GitHub authentication ছাড়া remote analysis/render infrastructure চালু করা যায়নি। কোনো repository তৈরি হয়নি।

Public repository প্রয়োজন হলেও supplied source media প্রকাশের অনুমতি আলাদা করে প্রয়োজন। বর্তমানে script/storyboard/audio শুধু workspace-এ আছে; public GitHub, release বা unauthenticated media URL-এ তোলা হয়নি।

## পরবর্তী কাজ

1. Source publication/privacy অনুমতি এবং নিরাপদ remote execution access নিশ্চিত করা।
2. মূল audio শুনে transcript যাচাই, measured sentence/dialogue/shot alignment।
3. বাস্তব photographic research ও source log/contact sheet।
4. Character design pack দেখিয়ে explicit approval।
5. Environment pack ও key-scene board-এর পৃথক approval।
6. তারপর GitHub production setup, short remote previews, পূর্ণ animation, QA, remote final render ও verified delivery।
