# Draws the illustrative labels (logo + product name + simple line motif). No sizes, ingredients or claims.
from PIL import Image,ImageDraw,ImageFont
import math,os
R=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(R)
logo=Image.open(S+'/logo_t.png')
def F(sz,w=600):
    f=ImageFont.truetype(S+'/assets/f/DMSans.ttf',sz); f.set_variation_by_axes([min(40,max(9,sz/4)),w]); return f
def motif(d,k,cx,cy,s,c,w):
    L=lambda p:d.line([(cx+x*s,cy+y*s) for x,y in p],fill=c,width=w,joint='curve')
    if k=='floor':
        for i in range(-2,3):
            for j in(-1,0,1):
                x,y=i*.5,j*.5; L([(x-.25,y),(x,y-.25),(x+.25,y),(x,y+.25),(x-.25,y)])
    if k=='toilet':
        for i in range(4):
            L([(-1.2+t*.04,-.6+i*.4+.13*math.sin(t*.04*5.2+i*.0)) for t in range(61)])
    if k=='dish':
        for r in(.95,.62,.3): d.ellipse((cx-r*s,cy-r*s,cx+r*s,cy+r*s),outline=c,width=w)
    if k=='glass':
        d.rounded_rectangle((cx-.8*s,cy-.9*s,cx+.8*s,cy+.9*s),radius=int(.12*s),outline=c,width=w)
        L([(0,-.9),(0,.9)]);L([(-.8,0),(.8,0)]);L([(.2,-.35),(.5,-.65)]);L([(-.6,.65),(-.3,.35)])
    if k=='hand':
        for x,y,r in((-.5,.2,.5),(.35,-.2,.65),(.45,.7,.25),(-.35,-.65,.25)): d.ellipse((cx+(x-r)*s,cy+(y-r)*s,cx+(x+r)*s,cy+(y+r)*s),outline=c,width=w)
def label(k,l1,l2,acc,w,h,paper='#fbfaf5',name=None):
    W=1400;H=int(W*h/w);im=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(im)
    lw=int(W*.66);lg=logo.resize((lw,int(lw*logo.height/logo.width)),Image.LANCZOS)
    y=int(H*.07);im.paste(lg,((W-lw)//2,y),lg);y+=lg.height+int(H*.045)
    ink='#17402a'
    for t,sz,wt in((l1,int(W*.085),400),(l2,int(W*.15),650)):
        f=F(sz,wt)
        while d.textlength(t,font=f)>W*.86: sz-=4;f=F(sz,wt)
        d.text((W/2,y),t,font=f,fill=ink,anchor='ma');y+=int(sz*1.16)
    b0=int(y+H*.045);d.rectangle((0,b0,W,H),fill=acc)
    ch=H-b0; motif(d,k,W/2,b0+ch*.46,min(ch*.27,W*.2),'#fbfaf5',7)
    d.text((W/2,H-ch*.07),'Illustrative packaging',font=F(34,500),fill='#fbfaf5',anchor='md')
    im.save(f'{R}/labels/{name or k}.png')
LAB={'floor':(.078,.112),'toilet':(.066,.1),'dish':(.062,.095),'glass':(.06,.092),'hand':(.07,.085)}
ACC={'floor':'#4f7a4a','toilet':'#1d4d33','dish':'#7fa32e','glass':'#6f9a93','hand':'#a98a62'}
if __name__=='__main__':
    for k,l2 in(('floor','Floor Cleaner'),('toilet','Toilet Cleaner'),('dish','Dishwash Liquid'),('glass','Glass Cleaner'),('hand','Hand Wash')):
        label(k,'Natural',l2,ACC[k],*LAB[k])
