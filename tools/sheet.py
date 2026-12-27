# 검토용 모아 보기: python3 sheet.py <out.png> <타일 폭> <열 수> <그림...>
import sys
from PIL import Image
out,tw,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); h=int(im.height*tw/im.width); ims.append(im.resize((tw,h)))
rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
H=sum(max(i.height for i in r)+12 for r in rows); W=cols*(tw+12)
sh=Image.new('RGB',(W,H),(120,120,120)); y=0
for r in rows:
    x=0
    for i in r: sh.paste(i,(x,y)); x+=tw+12
    y+=max(i.height for i in r)+12
sh.save(out); print(out,sh.size)
