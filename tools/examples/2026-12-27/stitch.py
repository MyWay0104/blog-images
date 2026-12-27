# 캡처 여러 조각을 위아래로 이어 붙이기: python3 stitch.py <out.png> <src:top:bottom> [<src:top:bottom> ...]
# 조각 사이에는 생략 표시(점 세 개)가 들어간 얇은 띠를 넣는다. 오른쪽 스크롤바 15px는 잘라 낸다.
import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; parts=[]
for a in sys.argv[2:]:
    src,top,bot=a.rsplit(':',2); im=Image.open(src).convert('RGB'); w,h=im.size
    parts.append(im.crop((0,int(top),w-15,int(bot))))
W=max(p.width for p in parts); gap=26
H=sum(p.height for p in parts)+gap*(len(parts)-1)
bg=parts[0].getpixel((5,5))
sheet=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(sheet); y=0
for i,p in enumerate(parts):
    sheet.paste(p,(0,y)); y+=p.height
    if i<len(parts)-1:
        d.rectangle((0,y,W,y+gap),fill=bg)
        for k in (-14,0,14): d.ellipse((W//2+k-3,y+gap//2-3,W//2+k+3,y+gap//2+3),fill=(160,160,160))
        y+=gap
sheet.save(out); print(out,sheet.size)
