from PIL import Image, ImageDraw
import numpy as np, sys
o=Image.open('orig.png').convert('RGB')
W,H=1080,1080
bg=(47,51,33); cream=(243,234,216)
c=Image.new('RGB',(W,H),bg)
def paste(im,xy,sides,r):
    w,h=im.size; a=np.ones((h,w))
    ramp=np.linspace(0,1,r)
    if 'l' in sides: a[:,:r]*=ramp[None,:]
    if 'r' in sides: a[:,w-r:]*=ramp[::-1][None,:]
    if 't' in sides: a[:r,:]*=ramp[:,None]
    if 'b' in sides: a[h-r:,:]*=ramp[::-1][:,None]
    c.paste(im,xy,Image.fromarray((a*255).astype('uint8')))
# clean copy of original with title letters removed from portrait zones
clean=o.copy(); d=ImageDraw.Draw(clean)
d.rectangle((470,330,560,485),fill=bg); d.rectangle((1120,330,1195,485),fill=bg)
BAND=124; PH=372; y0=H-BAND-PH; PT=112
PS=.8; ch=clean.crop((0,PT,548,PT+440)); ch=ch.resize((round(548*PS),round(440*PS)),Image.LANCZOS); y0=H-BAND-ch.height; paste(ch,(60,y0),'lrt',30)
le=clean.crop((1132,PT,1672,PT+440)); le=le.resize((round(540*PS),round(440*PS)),Image.LANCZOS); paste(le,(W-le.width-60,y0),'lrt',30)
# text block assembled from two row crops
X0,X1=470,1195
blk=Image.new('RGB',(X1-X0,745-20),bg)
blk.paste(o.crop((X0,20,X1,482)),(0,0))
blk.paste(o.crop((540,482,1125,745)),(540-X0,462))
blk=blk.resize((round(blk.width*.8),round(blk.height*.8)),Image.LANCZOS); paste(blk,((W-blk.width)//2,14),'lrtb',14)
c.paste(cream,(0,H-BAND,W,H))
band=o.crop((420,800,1252,941)); band=band.resize((round(band.width*.88),round(band.height*.88)),Image.LANCZOS); c.paste(band,((W-band.width)//2,H-BAND))
c.save(sys.argv[1] if len(sys.argv)>1 else 'seated_45.png')
