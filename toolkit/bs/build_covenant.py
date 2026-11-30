"""AA Chapter 11 'Covenant People' (Behold School). Leah's text verbatim; ESV. Behold parchment; band: Behold School / From the upcoming book Apostolic Architecture."""
from playwright.sync_api import sync_playwright
src=open('/home/claude/bs/build_parch_covers.py').read()
exec(src[:src.index("jobs={")])
BAND='<div class="band" style="letter-spacing:0.18em;font-size:15px"><span>BEHOLD SCHOOL</span><span class="sep"></span><span>FROM THE UPCOMING BOOK <i>APOSTOLIC ARCHITECTURE</i></span></div>'
fix=lambda h: h.replace(BAND_OLD,BAND)
N=6
car=[
 s('The king’s son went into the wilderness <span class="r">to encourage the man who would take the throne.</span>','q1',1,N,'Covenant People'),
 s('David was hiding from Saul when Jonathan came to find him. Scripture says Jonathan <span class="r">“strengthened his hand in God.”</span>','q2',2,N,None,'1 Samuel 23:16'),
 s('Jonathan told David he would be king over Israel. <span class="r">He could see what God was doing in his friend’s life, and he wanted David to have the courage to believe it.</span>','q2',3,N),
 s('We know how tender it can be to watch someone else step into an opportunity we hoped would be ours. <span class="r">We can be genuinely glad for them and still go home wondering what God has for us.</span>','q3',4,N),
 s('Paul says that when one member is honored, all rejoice together. <span class="r">We belong to one another in Christ, so the good that comes to someone else is good coming to a body we’re part of.</span>','q3',5,N,None,'1 Corinthians 12:26'),
 s('Who comes to mind when you read that Jonathan went to find David? <span class="r">There may be someone who could use a friend to help them remember what God has spoken.</span>','q2',6,N),
]
single=s('Jonathan went into the wilderness to strengthen David <span class="r">for the very calling he could have seen as a threat to his own.</span>','q2',1,1,'Covenant People','1 Samuel 23:16–18').replace('1 / 1','')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1080,'height':1350})
    for name,h in [(f'covenant_{i}',x) for i,x in enumerate(car,1)]+[('covenant_single',single)]:
        open(f'{D}/{name}.html','w').write(fix(h)); pg.goto(f'file://{D}/{name}.html'); pg.wait_for_timeout(450); pg.screenshot(path=f'{D}/{name}.png')
    b.close()
from PIL import Image
ims=[Image.open(f'{D}/covenant_{i}.png').resize((300,375)) for i in [*range(1,7),'single']]
sh=Image.new('RGB',(7*310-10,375),'white')
for i,im in enumerate(ims): sh.paste(im,(i*310,0))
sh.save(f'{D}/covenant_sheet.png'); print('ok')
