"""Romans 5-8 Week 11 (Behold School). Leah's text verbatim. Behold parchment, default band."""
from playwright.sync_api import sync_playwright
src=open('/home/claude/bs/build_parch_covers.py').read()
exec(src[:src.index("jobs={")])
ATT='Leah Ramirez · Behold School · Romans 5–8, Week 11'
N=6
car=[
 s('At a Thanksgiving lunch, a friend told us <span class="r">someone had started asking her about Jesus in a restaurant.</span>','q1',1,N,'A note from Leah · Week 11'),
 s('She’d felt prompted to go in. While she was there, <span class="r">someone turned to her and began asking questions about knowing the Lord.</span>','q2',2,N),
 s('I’d been asking God to bring me into agreement with what He sees for Colorado Springs. <span class="r">Sitting at that table, I got to hear what was already happening in someone else’s ordinary week.</span>','q2',3,N),
 s('In Romans 8, Paul says we don’t know how to pray as we should. <span class="r">The Spirit Himself intercedes for us according to the will of God.</span>','q2',4,N,None,'Romans 8:26–27'),
 s('I’m learning to pray from there. The Spirit is already interceding, and I get to listen for where He’s inviting me to participate. <span class="r">Sometimes that’s as ordinary as going into a restaurant and being available for a conversation.</span>','q3',5,N),
 s('What would you begin to expect for your city <span class="r">if you prayed with the Spirit about the people He already loves?</span>','q2',6,N,None,ATT),
]
single=s('What would it look like <span class="r">to agree with what Jesus sees?</span>','q1',1,1,None,ATT).replace('1 / 1','')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1080,'height':1350})
    for name,h in [(f'note11_{i}',x) for i,x in enumerate(car,1)]+[('note11_single',single)]:
        open(f'{D}/{name}.html','w').write(h); pg.goto(f'file://{D}/{name}.html'); pg.wait_for_timeout(450); pg.screenshot(path=f'{D}/{name}.png')
    b.close()
from PIL import Image
ims=[Image.open(f'{D}/note11_{i}.png').resize((300,375)) for i in [*range(1,7),'single']]
sh=Image.new('RGB',(7*310-10,375),'white')
for i,im in enumerate(ims): sh.paste(im,(i*310,0))
sh.save(f'{D}/note11_sheet.png')
for srcf,dst in [('note11_single.png','story_note11a.png'),('note11_1.png','story_note11b.png')]:
    c=Image.open(srcf).convert('RGB')
    by=next(y for y in range(1100,1350) if sum(c.getpixel((540,y)))<200)
    st=Image.new('RGB',(1080,1920)); extra=570; tp=extra//2; bp=extra-tp
    st.paste(c.crop((0,0,1080,2)).resize((1080,tp)),(0,0)); st.paste(c.crop((0,0,1080,by)),(0,tp))
    st.paste(c.crop((0,by-2,1080,by)).resize((1080,bp)),(0,tp+by)); st.paste(c.crop((0,by,1080,1350)),(0,1920-(1350-by)))
    st.save(dst)
print('ok')
