from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
names=['TallGrass','Sedge','Cattail']
labels=['Cỏ lá dài','Cỏ cói','Cỏ nến']
for i,n in enumerate(names):
 im=Image.new('RGB',(1944,2052),'#16251f');dr=ImageDraw.Draw(im)
 for c,(label,root,num) in enumerate([('Poly Haven   /   Medium 02','../',1),(labels[i]+'   /   V3','../V3/',i+3),(labels[i]+'   /   V4','',i+3)]):
  x=6+646*c
  dr.text((x+15,18),label,font=font(34),fill='#c4f0ac' if c==2 else '#f1f0dd')
  for j in range(3):
   im.paste(Image.open(f'{root}lit{num}{j}.png'),(x,83+j*646))
 dr.text((21,2020),'Cùng ánh sáng  /  Căn khung riêng từng bụi  /  Chính diện, góc cao, cận cảnh',font=font(20),fill='#dce3cc')
 im.save(n+'_review.png');im.resize((680,718)).save(n+'_small.png')
 if Path(f'angle{i+3}7.png').exists():
  im=Image.new('RGB',(1440,836))
  for j in range(8):im.paste(Image.open(f'angle{i+3}{j}.png'),(360*(j%4),418*(j//4)))
  im.save(n+'_360.png');im.resize((600,348)).save(n+'_rot.png')
for j in range(3):
 im=Image.new('RGB',(1938,1410),'#16251f');dr=ImageDraw.Draw(im)
 for i,n in enumerate(['Medium 01','Medium 02','Bermuda 01']+labels):
  x=i%3*646;y=i//3*705
  dr.text((x+14,y+10),('Poly Haven   /   ' if i<3 else 'V4   /   ')+n,font=font(30),fill='#d4ecba')
  im.paste(Image.open(('../' if i<3 else '')+f'lit{i}{j}.png'),(x,y+57))
 im.save('All'+str(j)+'.png')
