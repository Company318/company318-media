"""From Groaning to Glory (Romans 5-8 Week 11) Company 318 night-sky carousel + pull quote. Leah's text verbatim."""
from playwright.sync_api import sync_playwright
S7=open('/home/claude/c318art/build_aa7.py').read()
exec(S7[:S7.index("carousel = [")])
exec(S7[S7.index("def card"):S7.index("cards = {")])
TAG='Behold School · Romans 5–8'
ATT='Leah Ramirez · Behold School · Romans 5–8, Week 11'
N=6
def ex(text,size,seed,n,ref=None,src=None):
    r=f'<div class="eyebrow ref">{ref}</div>' if ref else ''
    s=f'<div class="src">{src}</div>' if src else ''
    return page(f'<div class="body"><div class="ex {size}">{text}</div>{r}{s}</div>', seed, f'{n} / {N}', TAG)
s1=page('<div class="body"><div class="serif" style="font-size:96px;line-height:1.1">“We do not know.”</div>'
        '<div class="serif g" style="font-size:96px;line-height:1.1;margin-top:90px">“And we know.”</div>'
        '<div class="ex e2" style="margin-top:110px">Paul says both within two verses.</div>'
        '<div class="eyebrow ref">Romans 8:26–28</div></div>',141,f'1 / {N}',TAG)
car=[s1,
 ex('We do not know how to pray as we should. <span class="g">Sometimes we can feel the weight of what we’re carrying and can hardly say what we’re asking for.</span>','e1',142,2),
 ex('“The Spirit Himself intercedes for us <span class="g">with groanings too deep for words.</span>”','e1',143,3,'Romans 8:26'),
 ex('A mother carrying a child knows there is life within her. She can feel the child move before she has ever seen its face. I think of that when I read Romans 8. <span class="g">We know Christ is our life, and we’re still discovering what His life will look like as it comes forth in us.</span>','e2',144,4),
 ex('Then Paul says, “And we know.” God is working toward a good Paul names in the very next verse. <span class="g">He is conforming us to the image of His Son.</span>','e1',145,5,'Romans 8:28–29'),
 ex('You can come to prayer with the longing you have and the words you have. <span class="g">The Spirit already knows the Father’s heart, and He’s praying right there with you.</span>','e1',146,6,None,ATT),
]
quote=page('<div class="body"><div class="ex e1">Prayer, then, becomes an invitation <span class="g">to participate in what is already moving in the heart of God.</span></div>'
           f'<div class="src">{ATT}</div></div>',147)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1080,'height':1350})
    for name,h in [(f'groaning_{i}',x) for i,x in enumerate(car,1)]+[('groaning_quote',quote)]:
        open(f'{D}/{name}.html','w').write(h); pg.goto(f'file://{D}/{name}.html'); pg.wait_for_timeout(450); pg.screenshot(path=f'{D}/out/{name}.png')
    b.close()
from PIL import Image
ims=[Image.open(f'{D}/out/groaning_{i}.png').resize((300,375)) for i in [*range(1,7),'quote']]
sh=Image.new('RGB',(7*310-10,375),'white')
for i,im in enumerate(ims): sh.paste(im,(i*310,0))
sh.save(f'{D}/out/groaning_sheet.png'); print('ok')
