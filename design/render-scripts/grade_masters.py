# grade renders into design/masters; falls back to low-res previews while finals are rendering
import sys,os,glob
from PIL import Image,ImageEnhance
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1]
size={'hero':(2160,1215),'hero_m':(1080,945),'collection':(1800,990),'interior':(1620,1080),'kitchen':(1350,1080),'bathroom':(1350,1080),'botanical':(1620,1080),'water':(1620,900),'pack':(1350,1080),'pack_ad':(1080,1350),'partner':(1440,990)}
for n in ['hero','hero_m','collection','p_floor','p_toilet','p_dish','p_glass','p_hand','interior','kitchen','bathroom','botanical','water','pack','pack_ad','partner']:
    f=f'{S}/final/{n}.png';d=os.path.exists(f)
    im=Image.open(f if d else f'{S}/out/{n}.png').convert('RGB')
    if not d: im=im.resize(size.get(n,(1080,1350)))
    im=ImageEnhance.Color(im).enhance(1.14);im=ImageEnhance.Contrast(im).enhance(1.05);im=ImageEnhance.Brightness(im).enhance(1.05)
    im.save(f'{O}/{n}.jpg',quality=94,subsampling=0)
    if not d: print('preview only:',n)
