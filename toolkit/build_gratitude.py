"""Leah, The Gathering, Nov 29 2026: Gratitude: The Language of Faith. Her words; Gathering palette."""
U=open('/home/claude/leah/build_union.py').read()
exec(U[:U.index("CH=[")])
_end_old=endslide
def endslide(n,total,who):
    h=('<!doctype html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="c">'
     f'<div class="top"><span>Leah Ramirez</span><span>{n} / {total}</span></div><div class="rule"></div>'
     '<div class="body" style="text-align:center"><p class="ref" style="color:#9a6a3c">Sunday’s message</p>'
     '<p class="t1" style="margin-top:30px">Gratitude</p><p class="t2" style="font-style:italic;color:#4b4a3c">The Language of Faith</p>'
     '<p class="ref" style="margin-top:60px">Watch the full message · link in the first comment</p>'
     '<p class="ref" style="margin-top:40px">The Gathering · Colorado Springs</p></div>'
     '<div class="foot"><span>@LEAHRAMIREZ247</span><span></span></div></div></body></html>')
    return gsN(h,n,total,who)
_cov=cover
def cover(*a,**k):
    h=_cov(*a,**k)
    h=h.replace('position:absolute;right:0;top:0;width:540px;height:1350px;','position:absolute;right:0;top:0;width:660px;height:1350px;-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.35) 14%,rgba(0,0,0,.8) 30%,#000 45%);')
    h=h.replace('<div style="position:absolute;left:480px;top:0;width:140px;height:1350px;background:linear-gradient(90deg,#1f2c23 15%,rgba(31,44,35,0))"></div>','')
    return h
GR=[
 ('cover', cover('leah_bw.png','50% 30%','THE GATHERING · SUNDAY','Gratitude<br><span style="color:#c49a5a">The Language<br>of Faith</span>','When I remember where God met me, I can believe Him again.','Leah Ramirez','SUNDAY AT THE GATHERING',gray=False)),
 '<p class="t1">I can tell you exactly where I stepped out <span class="c2">and got pushed back.</span></p><p class="t2" style="margin-top:44px">I can tell it in enough detail that by the time I’m done, <span class="c2">it feels like that’s the whole story.</span></p>',
 '<p class="t2">Then I sit with the Lord long enough to remember who called when I felt alone. How a door opened that I couldn’t have opened.</p><p class="t1 c2">How He met me in a season I’d come to think of as wasted.</p>',
 '<p class="t2">In Luke <span class="n">17</span>, a man saw that he was healed and turned back to thank Jesus.</p><p class="t1 c2">Jesus called his response faith.</p><p class="ref">Luke 17:15–19</p>',
 '<p class="t1">Gratitude is a way of seeing.</p><p class="t2 c2">As I remember where God met me, I begin to expect Him to be faithful here, too.</p>',
 '<p class="t2">What have you stopped bringing up with God? You can bring it to Him again with an open hand and ask, <i>Lord, what are You doing with this now?</i></p><p class="t1 c2" style="margin-top:44px">He met you then. He is faithful here, too.</p>',
]
exec(U[U.index('def build('):U.index("build('union_chris'")])
build('gratitude', GR, 'LEAH RAMIREZ')
from playwright.sync_api import sync_playwright
FF=open('/home/claude/leah/build_faith.py').read(); FF=FF[FF.index('F="""'):FF.index('G="""')]; exec(FF)
def single(w,h,top,big,bottom):
    return f"""<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:radial-gradient(ellipse 90% 70% at 50% 35%,#2c3d30 0%,#1f2c23 70%,#18221b 100%);color:#f2ead9">
<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:InterM;font-size:19px;letter-spacing:0.34em;color:#c49a5a">THE GATHERING · SUNDAY</div>
<div style="position:absolute;left:50%;top:{top+80}px;width:1px;height:120px;background:linear-gradient(180deg,rgba(196,154,90,0),#c49a5a)"></div>
<div style="position:absolute;left:110px;right:110px;top:{top+250}px;text-align:center;font-family:Bask">
 <div style="font-size:{big}px;line-height:1.12">When I remember<br>where God met me,<br><span style="color:#c49a5a">I can believe Him again for what’s still unfinished.</span></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:{bottom}px;display:flex;align-items:center;justify-content:center;gap:28px">
 <div style="width:150px;height:150px;border-radius:50%;background:#111 url(leah_bw_close.png) 50% 28%/cover;box-shadow:0 0 0 2px #c49a5a, 0 0 0 10px rgba(196,154,90,0.18)"></div>
 <div style="font-family:Bask;text-align:left">
  <div style="font-size:46px;line-height:1.05">Leah Ramirez</div>
  <div style="margin-top:12px;font-family:InterM;font-size:16px;letter-spacing:0.26em;color:#c49a5a;line-height:1.7">GRATITUDE: THE LANGUAGE OF FAITH<br><span style="color:rgba(242,234,217,0.55)">COLORADO SPRINGS</span></div>
 </div></div></div>"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files'])
    for n,(w,h,top,big,bot) in {'gratitude_single':(1080,1350,110,84,120),'story_gratitude':(1080,1920,420,96,300)}.items():
        pg=b.new_page(viewport={'width':w,'height':h})
        open(f'{D}/{n}.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+F+'</style></head><body>'+single(w,h,top,big,bot)+'</body></html>')
        pg.goto(f'file://{D}/{n}.html'); pg.wait_for_timeout(500); pg.screenshot(path=f'{D}/{n}.png')
    b.close()
print('done')
