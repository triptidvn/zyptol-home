from labels import *
def dash(d,b,c,w=6,n=22):
    x0,y0,x1,y1=b
    for a0,a1,h in((x0,x1,1),(y0,y1,0)):
        p=a0
        while p<a1:
            q=min(p+n*1.4,a1)
            for e in((y0,y1) if h else (x0,x1)): d.line((p,e,q,e) if h else (e,p,e,q),fill=c,width=w)
            p+=n*2.4
def ad(name,w,h,bg,ink,head,sub,logo_top=True):
    W=1200;H=int(W*h/w);im=Image.new('RGB',(W,H),'#fbfaf5');d=ImageDraw.Draw(im);y=int(H*.05)
    if logo_top:
        lw=int(W*.46);lg=logo.resize((lw,int(lw*logo.height/logo.width)),Image.LANCZOS);im.paste(lg,((W-lw)//2,y),lg);y+=lg.height+int(H*.04)
    m=int(W*.07);d.rounded_rectangle((m,y,W-m,H-m),radius=40,fill=bg);dash(d,(m+45,y+45,W-m-45,H-m-45),ink)
    cy=(y+H-m)/2
    for i,t in enumerate(head):d.text((W/2,cy+(i-len(head)/2)*200-30),t,font=F(200 if len(head)>1 else 175,650),fill=ink,anchor='ma')
    d.text((W/2,cy+len(head)*100+15),sub,font=F(72,500),fill=ink,anchor='ma');im.save(f'{R}/labels/{name}.png')
ad('ad_side',.085,.27,'#dfe8cf','#17402a',['Your','brand','here'],'Partner placement')
ad('ad_label',*LAB['floor'],'#17402a','#f1eedf',['Your brand'],'Partner placement',False)
ad('ad_label2',*LAB['dish'],'#e6d8bd','#4b3a22',['Your brand'],'Partner placement',False)
ad('ad_label3',*LAB['hand'],'#a7bf8d','#17402a',['Your brand'],'Partner placement',False)
label('floor','Natural','Floor Cleaner','#4f7a4a',.14,.27,name='carton')
label('hand','Natural','Hand Wash','#a98a62',.12,.2,name='carton2')
