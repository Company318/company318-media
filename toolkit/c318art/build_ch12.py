"""AA Chapter 12 'Sent From Union': C318 night-sky carousels, Gathering green singles, Leah personal singles, Stories."""
import re
from playwright.sync_api import sync_playwright
S7=open('/home/claude/c318art/build_aa7.py').read()
exec(S7[:S7.index("carousel = [")])
F=re.search(r'F="""(.*?)"""',open('/home/claude/leah/build_stories.py').read(),re.S).group(0); exec(F)
OUT='/home/claude/ch12'; import os; os.makedirs(OUT,exist_ok=True)
TAG='Apostolic Architecture · Chapter 12'
CR='From <i>Sent From Union</i> · <i>Apostolic Architecture</i><br>Leah Ramirez &amp; Chris Berglund'
def ex(text,size,seed,n,ref=None,src=None):
    r=f'<div class="eyebrow ref">{ref}</div>' if ref else ''
    s=f'<div class="src">{src}</div>' if src else ''
    return page(f'<div class="body"><div class="ex {size}">{text}</div>{r}{s}</div>', seed, f'{n} / 4', TAG)
def big(text,seed,ref=None):
    r=f'<div class="eyebrow ref">{ref}</div>' if ref else ''
    return page(f'<div class="body"><div class="serif" style="font-size:104px;line-height:1.1">{text}</div>{r}</div>', seed, '1 / 4', TAG)
G='<span class="g">'
SETS={
 'altar':[big(f'Prayer begins<br>{G}with hearing.</span>',151),
  ex(f'In a dream, Chris Berglund passed two prayer tents. {G}Crowds entered one. Only a handful went into the other.</span>','e1',152,2),
  ex(f'The smaller tent was the golden altar prayer tent. {G}Incense rose as the people came into agreement with what they had heard from the Lord.</span>','e1',153,3),
  ex(f'What might we hear if we took time to listen {G}before we decided what to ask for?</span>','e1',154,4,None,CR)],
 'dwelling':[big(f'“Built together {G}into a dwelling place for God”</span>',161,'Ephesians 2:22'),
  ex(f'Paul was writing about Jews and Gentiles, people with a long history of hostility. {G}Jesus brought them near through His blood.</span>','e1',162,2),
  ex(f'Through Jesus, both have access {G}to the same Father in one Spirit.</span>','e1',163,3),
  ex(f'The next time you sit beside someone whose life looks different from yours, {G}remember that God is making His home among you both.</span>','e1',164,4,None,CR)],
 'sent':[big(f'His life will produce {G}His life.</span>',171),
  ex(f'Jesus promised His disciples the Holy Spirit {G}and sent them to be His witnesses.</span>','e1',172,2,'Acts 1:8'),
  ex(f'The life they were speaking about {G}would be at work in them as they went.</span>','e1',173,3),
  ex(f'Across an ocean or across the street, there’s someone the Father loves. {G}You get to tell them what you’ve come to know of Jesus.</span>','e1',174,4,None,CR)],
}
GTXT={'altar':('Prayer begins<br><span style="color:#c49a5a">with hearing.</span>',None,116),
      'dwelling':('“Built together<br><span style="color:#c49a5a">into a dwelling<br>place for God”</span>','EPHESIANS 2:22',104),
      'sent':('His life<br>will produce<br><span style="color:#c49a5a">His life.</span>',None,116)}
def gath(key,w,h,top):
    t,ref,sz=GTXT[key]; r=f'<div style="margin-top:44px;font-family:InterM;font-size:20px;letter-spacing:0.28em;color:#c49a5a">{ref}</div>' if ref else ''
    return f"""<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:radial-gradient(ellipse 90% 70% at 50% 35%,#2c3d30 0%,#1f2c23 70%,#18221b 100%);color:#f2ead9">
<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:InterM;font-size:20px;letter-spacing:0.34em;color:#c49a5a">THE GATHERING</div>
<div style="position:absolute;left:50%;top:{top+70}px;width:1px;height:110px;background:linear-gradient(180deg,rgba(196,154,90,0),#c49a5a)"></div>
<div style="position:absolute;left:100px;right:100px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;text-align:center;font-family:Bask">
<div style="font-size:{sz}px;line-height:1.1">{t}</div>{r}</div>
<div style="position:absolute;left:0;right:0;bottom:{int(top*0.9)}px;text-align:center;font-family:InterM;font-size:17px;letter-spacing:0.22em;line-height:1.9;color:rgba(242,234,217,0.62)">FROM <i>SENT FROM UNION</i> · <i>APOSTOLIC ARCHITECTURE</i><br>LEAH RAMIREZ &amp; CHRIS BERGLUND</div></div>"""
LT={'mother':'“I’ve carried these words all my life: <span style="color:#9a6a3c">‘You are a mother of Israel.’</span>”',
    'fruit':'“I want to be as willing <span style="color:#9a6a3c">to bear fruit as I’ve become willing to rest.</span>”'}
def leah(key,w,h,top,sz):
    return f"""<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:radial-gradient(ellipse 90% 70% at 50% 35%,#fbf6ec 0%,#f6efe3 60%,#ede3d2 100%);color:#2f3324">
<div style="position:absolute;left:120px;right:120px;top:0;bottom:{int(top*1.4)}px;display:flex;flex-direction:column;justify-content:center;font-family:Bask">
<div style="width:90px;height:1px;background:#9a6a3c;margin-bottom:56px"></div>
<div style="font-size:{sz}px;line-height:1.22">{LT[key]}</div></div>
<div style="position:absolute;left:0;right:0;bottom:{top}px;display:flex;align-items:center;justify-content:center;gap:26px">
 <div style="width:124px;height:124px;border-radius:50%;background:#2f3324 url(/home/claude/leah/leah_color.png) 50% 6%/165%;box-shadow:0 0 0 2px #9a6a3c,0 0 0 9px rgba(154,106,60,0.15)"></div>
 <div style="font-family:Bask;font-size:44px">— Leah Ramirez</div></div></div>"""
def c318story(key):
    first=SETS[key][0]
    return first
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,sl in SETS.items():
        for i,h in enumerate(sl,1):
            open(f'{D}/ch12_{k}_{i}.html','w').write(h); pg.goto(f'file://{D}/ch12_{k}_{i}.html'); pg.wait_for_timeout(400); pg.screenshot(path=f'{OUT}/c318_{k}_{i}.png')
    def r(name,html,w,h):
        pg.set_viewport_size({'width':w,'height':h})
        open(f'{OUT}/{name}.html','w').write('<!doctype html><html><head><meta charset="utf-8">'+F+'</head><body>'+html+'</body></html>')
        pg.goto(f'file://{OUT}/{name}.html'); pg.wait_for_timeout(400); pg.screenshot(path=f'{OUT}/{name}.png')
    for k in SETS:
        r(f'gath_{k}',gath(k,1080,1350,110),1080,1350); r(f'story_gath_{k}',gath(k,1080,1920,260),1080,1920)
    for k in LT:
        r(f'leah_{k}',leah(k,1080,1350,120,90),1080,1350); r(f'story_leah_{k}',leah(k,1080,1920,280,96),1080,1920)
    b.close()
from PIL import Image
# C318 story: pad slide 1 (stretch edge rows)
for k in SETS:
    c=Image.open(f'{OUT}/c318_{k}_1.png').convert('RGB'); st=Image.new('RGB',(1080,1920))
    st.paste(c.crop((0,0,1080,2)).resize((1080,285)),(0,0)); st.paste(c,(0,285)); st.paste(c.crop((0,1348,1080,1350)).resize((1080,285)),(0,1635)); st.save(f'{OUT}/story_c318_{k}.png')
rows=[[f'c318_{k}_{i}' for i in range(1,5)]+[f'gath_{k}'] for k in SETS]+[['leah_mother','leah_fruit']]
sh=Image.new('RGB',(5*250,4*322),'white')
for y,row in enumerate(rows):
    for x,n in enumerate(row): sh.paste(Image.open(f'{OUT}/{n}.png').resize((240,300)),(x*250,y*322))
sh.save(f'{OUT}/ch12_sheet.png'); print('ok')
