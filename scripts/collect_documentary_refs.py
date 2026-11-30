"""Private research cache only. Never include this cache in public production assets."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request,json,hashlib
from PIL import Image,ImageDraw
root=Path('/home/user/mithu-production/research/round2/documentary');root.mkdir(exist_ok=True)
refs=[]
def add(id,topic,url,page,credit,scope):
 refs.append(dict(id=id,topic=topic,image_url=url,source_url=page,credit=credit,use_scope=scope,rights='No reuse license verified; private reference only; not for public repo or final frames.'))
add('D01','woman / tea work','https://cdn.jugantor.com/assets/news_photos/2021/12/06/image-495159-1638773335.jpg','https://www.jugantor.com/todays-paper/features/suranjona/495159/চা-বিক্রিতে-শেফালির-বাজিমাত','Jugantor / Indrajit Roy article, 6 Dec 2021','Observed tea preparation and work posture; do not copy identity or biography.')
add('D02','woman / tea work','https://thefe-bd.sgp1.cdn.digitaloceanspaces.com/posts/63980/uj.jpg','https://thefinancialexpress.com.bd/national/du-tea-stall-becomes-a-beacon-of-hope-for-a-transgender-woman','Financial Express / Tahmid Shakib, 18 Oct 2024','Working stall arrangement; do not transfer real identity to fictional character.')
add('D03','stall / jars / kettle','https://globalvoices.org/wp-content/uploads/2024/05/Biplob-1200x675.jpeg','https://globalvoices.org/2024/05/17/tea-is-a-daily-delight-for-bangladeshis-yet-plantation-workers-face-immense-hardships/','Biplab Sarkar; article says used with permission','Stall equipment and functional grouping; permission is not transferable.')
p='https://www.tbsnews.net/bangla/ফিচার/ছবিতে-স্কুল-কলেজ-খোলার-চিত্র'
for i,name in enumerate(['school_mumitm-7214.jpg','school_mumitm-7289.jpg','school_mumitm-7479.jpg','school_mumitm-7573_0.jpg','school_mumitm-7590_0.jpg','school_mumitm-7822.jpg'],4):
 add(f'D{i:02}','school / uniform / furniture','https://www.tbsnews.net/bangla/sites/default/files/styles/infograph/public/images/2021/09/12/'+name,p,'Mumit M / TBS, 12 Sept 2021','School geometry and furniture only as visible. Pandemic masks and distancing are not story requirements.')
p='https://www.bbc.com/bengali/news-48118858'
for i,path in enumerate(['16E58/production/_106748739_gettyimages-812233908.jpg.webp','50FF/production/_106753702_gettyimages-682850156.jpg.webp','13911/production/_106754108_gettyimages-1062199162.jpg.webp','5299/production/_106754112_gettyimages-1083361322.jpg.webp'],10):
 add(f'D{i:02}','woman / practical clothing','https://ichef.bbci.co.uk/ace/ws/640/cpsprodpb/'+path,p,'BBC Bangla gallery, 2 May 2019; Getty Images or NurPhoto per caption','Practical fabric drape and work gesture only, not occupational costume or identity transfer.')
p='https://bangla.bdnews24.com/media_bn/image/vr1opnhrfp'
for i,path in enumerate(['dab40n72/pedal-rickshaw-061126-027.jpg','9osko89y/pedal-rickshaw-061126-005.jpg','zki5brrb/pedal-rickshaw-061126-026.jpg'],14):
 add(f'D{i:02}','pedal rickshaw','https://media.assettype.com/bdnews24/2026-11-06/'+path+'?w=800',p,'Abdullah Al Momin / bdnews24, 6 Nov 2026','Pedal, wheel, canopy and seat geometry; do not copy plate or artwork.')
add('D17','local bus','https://www.banglaedition.com/assets/news_images/2024/11/19/Untitled-1-Recovered3.jpg','https://www.banglaedition.com/country/2024/11/19/232238','Bangla Edition, 19 Nov 2024','Body proportions only; no route or brand transfer.')
add('D18','school uniform','https://thumbs.dreamstime.com/b/discipline-indiscipline-white-uniformed-boys-different-ages-bangladesh-picture-was-taken-motijheel-govt-high-school-113579208.jpg','https://www.dreamstime.com/discipline-indiscipline-white-uniformed-boys-different-ages-bangladesh-picture-was-taken-motijheel-govt-high-school-image113579208','Shojibbhuiyan / Dreamstime editorial preview','White-shirt reference; stock watermark retained; no paid license purchased.')
def download(r):
 try:
  req=urllib.request.Request(r['image_url'],headers={'User-Agent':'Mozilla/5.0'})
  data=urllib.request.urlopen(req,timeout=25).read();p=root/(r['id']+'.jpg');p.write_bytes(data)
  im=Image.open(p);r.update(local_path=str(p),dimensions=list(im.size),sha256=hashlib.sha256(data).hexdigest(),status='downloaded; awaiting visual inspection')
 except Exception as e:r.update(status='download_failed',error=str(e))
with ThreadPoolExecutor(max_workers=6) as pool:list(pool.map(download,refs))
(root/'manifest.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2))
for n in range(0,len(refs),9):
 sheet=Image.new('RGB',(1500,1140),'#eeeae1');d=ImageDraw.Draw(sheet)
 for k,r in enumerate(refs[n:n+9]):
  x=k%3*500;y=k//3*380
  if 'local_path' in r:
   im=Image.open(r['local_path']).convert('RGB');im.thumbnail((484,330));sheet.paste(im,(x+(500-im.width)//2,y))
  d.text((x+8,y+338),r['id']+' | '+r['topic'],fill='#172c34')
  d.text((x+8,y+356),'PRIVATE REFERENCE / NOT PRODUCTION ART',fill='#744634')
 sheet.save(root/f'board-{n//9+1}.jpg')
print(json.dumps([{k:r[k] for k in ['id','status']} for r in refs],indent=2))
