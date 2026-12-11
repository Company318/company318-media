from PIL import Image, ImageDraw
import numpy as np, sys
o=Image.open('orig.png').convert('RGB')
W,H,BAND,BS,PS,PAD,BANDS=[float(x) if '.' in x else int(x) for x in sys.argv[2:9]]
bg=(47,51,33); cream=(243,234,216)
c=Image.new('RGB',(W,H),bg)
def rs(im,s): return im if s==1 else im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def paste(im,xy,sides,r):
    w,h=im.size; a=np.ones((h,w)); ramp=np.linspace(0,1,r)
    if 'l' in sides: a[:,:r]*=ramp[None,:]
    if 'r' in sides: a[:,w-r:]*=ramp[::-1][None,:]
    if 't' in sides: a[:r,:]*=ramp[:,None]
    if 'b' in sides: a[h-r:,:]*=ramp[::-1][:,None]
    c.paste(im,xy,Image.fromarray((a*255).astype('uint8')))
clean=o.copy(); d=ImageDraw.Draw(clean)
d.rectangle((470,330,560,485),fill=bg); d.rectangle((1120,330,1195,485),fill=bg)
d.rectangle((539,688,560,748),fill=bg)
# text block
X0,X1=470,1195
blk=Image.new('RGB',(X1-X0,725),bg)
blk.paste(o.crop((X0,20,X1,482)),(0,0)); blk.paste(o.crop((540,482,1125,745)),(70,462))
blk=rs(blk,BS); paste(blk,((W-blk.width)//2,18),'lrtb',14)
# portraits: full head and shoulders down to band, like the original
ch=rs(clean.crop((0,100,548,795)),PS); le=rs(clean.crop((1132,100,1672,795)),PS)
y0=H-BAND-ch.height
paste(ch,(PAD,y0),'lrt' if PAD else 'rt',40); paste(le,(W-le.width-PAD,y0),'lrt' if PAD else 'lt',40)
c.paste(cream,(0,H-BAND,W,H))
band=rs(o.crop((340,800,1332,941)),BANDS); paste(band,((W-band.width)//2,H-BAND+(BAND-band.height)//2),'lr',40)
c.save(sys.argv[1]); print('block bottom',18+blk.height,'portrait top',y0)
