# Builds the cards and quick rules of each set in dist/ from data/. See README.md.
# python3 print/build.py [set name, such as set-0 or horde-and-hold]
import io,math,os,random,re,subprocess,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,'../tools')
from sets import flavors,load
SETS=['set-0']+flavors()
if len(sys.argv)<2:
    for s in SETS:subprocess.run([sys.executable,'build.py',s],check=True)
    raise SystemExit
SET=sys.argv[1];d=load(SET);TH='base' in d
F=''.join(f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(node_modules/@fontsource/{pk}/files/{pk}-latin-{w}-{st}.woff2)}}" for fam,pk,w,st in [("B","barlow",400,"normal"),("B","barlow",400,"italic"),("B","barlow",600,"normal"),("B","barlow",700,"normal"),("C","barlow-condensed",600,"normal"),("C","barlow-condensed",700,"normal")])
if TH:F=''.join(f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(node_modules/@fontsource/{pk}/files/{pk}-latin-{w}-{st}.woff2)}}" for fam,pk,w,st in [("B",d["fonts"]["body"],400,"normal"),("B",d["fonts"]["body"],400,"italic"),("B",d["fonts"]["body"],600,"normal"),("B",d["fonts"]["body"],700,"normal"),("C",d["fonts"]["title"],700,"normal")])
def icon(name):
    p=re.findall(r'<path[^>]*? d="([^"]+)"',open(f'../assets/icons/{name}.svg').read())
    p=[x for x in p if not x.startswith('M0 0h512v512H0z')];assert p,name
    return '<svg class="art ic" viewBox="-8 -8 528 528">'+''.join(f'<path d="{x}"/>' for x in p)+'</svg>'
credit=lambda c:f"<div class=ic-by>Icon by {d['authors'][c['icon'].split('/')[0]]}, game-icons.net, CC BY 3.0</div>" if TH else ''
REM={"Anchor":"Cannot be targeted by the opponent's effects.","Brace":"Prevent the first N damage to this card in each Conflict.","Echo":"Resolves when this card goes to the Discard from anywhere.","Guard":"If you assign any defenders, this card must be one of them.","Linked":"Attach only to a {L}.","Surge":"Applies if your Integrity is 10 or lower.","Swift":"Can be played as a reaction.","Volatile":"Goes to the Void instead of the Discard."}
def rules(c):
    t=c['text']
    if not t:return ''
    keys=[k for k in REM if re.search(rf'\b{k}\b',t)]
    h=t
    for k in keys:h=re.sub(rf'\b({k}(?: \[[^\]]+\])?)',r'<b>\1</b>',h,count=1)
    h=h.replace('Reaction, Commit this card:','<b>Reaction, Commit:</b>').replace('1 Flow, Commit this card:','<b>1 Flow, Commit:</b>')
    r=[]
    for k in keys:
        s=REM[k]
        if k=='Brace':s=s.replace('first N damage','first 1 damage').replace('the first 1 damage','1 damage')
        if k=='Linked':s=s.replace('{L}',re.search(r'Linked \[(.+?)\]',t)[1])
        r.append(s)
    return f"<p>{h}</p>"+(f"<p class=rem>{' '.join(r)}</p>" if r else '')
W,H=55,27
def art(tr,seed,n):
    R=random.Random(seed);o=[];cx,cy=W/2,H/2
    L=lambda x1,y1,x2,y2,w=.3:o.append(f'<path d="M{x1:.2f},{y1:.2f}L{x2:.2f},{y2:.2f}" stroke-width="{w}"/>')
    if tr=='Runner':
        for i in range(9+n*3):
            y=1.5+i*(H-3)/(8+n*3);a=R.uniform(2,24);b=R.uniform(30,W-2);L(a,y,b,y,R.choice([.2,.3,.6]))
        o.append(f'<path fill="#fff" stroke-width=".6" d="M{cx-4},{cy-7}L{cx+12},{cy}L{cx-4},{cy+7}L{cx+1},{cy}Z"/>')
    elif tr=='Soldier':
        k=n+2;s=min(5,30/k)
        for i in range(k):
            y=cy-(k-1)*s*.36+i*s*.72-3;w=15-abs(i-(k-1)/2)*R.uniform(.6,1.6);o.append(f'<path fill="none" stroke-width="{.3+.12*(i%3)}" d="M{cx-w:.1f},{y:.1f}L{cx},{y+6:.1f}L{cx+w:.1f},{y:.1f}"/>')
    elif tr=='Structure':
        rows=3+n//2;h=22/rows
        for r in range(rows):
            w=16+r*(20/rows)+n;y=2.5+r*h;c=2+r
            o.append(f'<rect x="{cx-w/2:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke-width=".4"/>')
            for j in range(1,c+1):
                x=cx-w/2+w*(j-(.5 if r%2 else 0))/(c+(0 if r%2 else 1));L(x,y,x,y+h,.25)
    elif tr=='Keeper':
        for i in range(n+2):
            s=12.5-i*(10/(n+2));o.append(f'<path fill="none" stroke-width="{.5 if i==0 else .28}" d="M{cx-s},{cy-s*.85:.2f}H{cx+s}V{cy:.2f}Q{cx+s},{cy+s*.75:.2f} {cx},{cy+s:.2f}Q{cx-s},{cy+s*.75:.2f} {cx-s},{cy:.2f}Z"/>')
        for i in range(5):L(3,4+i*4.7,cx-15,4+i*4.7,.2);L(cx+15,4+i*4.7,W-3,4+i*4.7,.2)
    elif tr=='Tactic':
        k=14+R.randrange(4)*4
        for i in range(k):
            a=2*math.pi*i/k+.1;r=R.uniform(8,12.5);L(cx+3.5*math.cos(a),cy+3.5*math.sin(a),cx+r*1.7*math.cos(a),cy+r*math.sin(a),R.choice([.25,.5]))
        o.append(f'<circle cx="{cx}" cy="{cy}" r="2" fill="none" stroke-width=".5"/>')
    elif tr=='Order':
        for j in range(3):
            x=cx-15+j*5;y=2+j*1.5;o.append(f'<rect x="{x}" y="{y}" width="20" height="20" fill="#fff" stroke-width=".4"/>')
        for i in range(6):L(x+2.5,y+3.5+i*2.6,x+R.uniform(9,17.5),y+3.5+i*2.6,.3)
    elif tr=='Gear':
        for q in (12,8.5,4):
            p=[(cx+q*math.cos(math.pi/6+i*math.pi/3),cy+q*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)];o.append('<path fill="none" stroke-width=".4" d="M'+'L'.join(f'{x:.2f},{y:.2f}' for x,y in p)+'Z"/>')
        (L(cx,1,cx,H-1,.6) if seed%2 else L(cx-20,cy,cx+20,cy,.6))
    else:
        k=seed%8+3
        o.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="none" stroke-width=".5"/>')
        p=[(cx+12*math.cos(2*math.pi*i/k-math.pi/2),cy+12*math.sin(2*math.pi*i/k-math.pi/2)) for i in range(k)]
        for i in range(k):
            for j in range(i):L(*p[i],*p[j],.25)
    return f'<svg class=art viewBox="0 0 {W} {H}" stroke="#222" stroke-linejoin="round">{"".join(o)}</svg>'
foot=lambda code,x='':f'<div class=ft><span>{code}{x}</span><span>Design: Roberto Bisceglie. CC BY-SA 4.0</span></div>'
flav=lambda c:f"<p class=fv>{c['flavor']}</p>" if c.get('flavor') else ''
def card(c):
    n=int(c['code'][-3:]);P=c['type']=='Persistent'
    return f'''<div class=card><div class=hd><i class=cost>{c['cost']}</i><b class=nm>{c['name']}</b><i class=fl><em>{c['flow']}</em></i></div>{icon(c['icon']) if TH else art(c['traits'],n,c['cost'])}<div class=ty><span>{c['type']}: {c['traits']}</span><span class=br>Flowhold</span></div><div class=tx>{rules(c)}{flav(c)}</div>{f"<div class=sr><span>{c['strength']}<small>STR</small></span><span>{c['resilience']}<small>RES</small></span></div>" if P else ''}{credit(c)}{foot(c['code'],' '+c['deck'])}</div>'''
AB={"Press":"Once per Conflict, as you declare attackers: Commit a Ready Persistent that is not attacking. Your attackers' total Strength gets +2 in this Conflict.","Fortify":"Reaction, once per Conflict, when a Conflict is declared against you: Discard one card. Reduce damage to your Stronghold in this Conflict by 2.","Insight":"Once per turn, as an action: Commit a Ready Persistent you control. Draw one card.","Flow Surge":"Once per turn, as an action: Commit a Ready Persistent you control. Gain 2 Flow.","Rally":"Once per turn, as an action: Pay 3 Flow. Ready one Committed Persistent you control.","Recall":"Once per turn, as an action: Pay 4 Flow. Return one card from your Discard to your Hand.","Disrupt":"Once per turn, as an action during the opponent's turn: Pay 3 Flow. The opponent discards one card of their choice.","Mend":"Once per turn, as an action: Pay 1 Flow. Remove 1 damage from one Persistent you control."}
def hold(i,c):
    n,a=c['name'],c['ability']
    tr=''.join(f'<i class="{"th" if v in(15,10,5) else ""}">{v}</i>' for v in range(20,-1,-1))
    return f'<div class="card sh"><div class=hd><b class=nm>{n}</b></div>{icon(c["icon"]) if TH else art("S",i+1,1)}<div class=ty><span>Stronghold: 20 Integrity</span><span class=br>Flowhold</span></div><div class=tx><p><b>{a}.</b> {AB[a]}</p></div><div class=tk>{tr}</div>{credit(c)}{foot(f"{d['code']}-{101+i}")}</div>'
esc='<div class="card sh"><div class=hd><b class=nm>Escalation Track</b></div><div class=es>'+''.join(f'<div><b>{3+i}</b><span>{["Start","1 notch","2 notches","3 notches","4 notches (maximum)"][i]}</span></div>' for i in range(5))+'</div><div class=tx><p>The number is the <b>Base Flow</b> of both players.</p><p>Move the marker down one step the first time each Stronghold drops to or below <b>15</b>, <b>10</b>, and <b>5</b>.</p><p class=rem>Applies from each player\'s next Upkeep.</p></div>'+foot(d['code']+'-109')+'</div>'
aid='<div class="card sh aid"><div class=hd><b class=nm>Turn Summary</b></div><div class=tx><h4>Upkeep</h4><p>Ready your Persistents. Lose old Flow, gain Base Flow. Draw 2. Resolve start-of-turn effects.</p><h4>Action Window</h4><p>Alternate one action each: play a card, activate an ability, declare a Conflict (active player only), or pass. Two passes in a row end it.</p><h4>Conflict</h4><p>1. Commit attackers. New Persistents cannot attack.<br>2. Reactions.<br>3. Assign Ready defenders.<br>4. The difference hits the Stronghold.<br>5. Both sides divide their damage.</p><h4>End Phase</h4><p>End-of-turn effects. Discard down to 7.</p></div>'+foot(d['code']+'-110')+'</div>'
cards=[card(c) for c in d['cards'] for _ in range(c['copies'])]+[hold(i,c) for i,c in enumerate(d['strongholds'])]+[esc,aid]
assert len(cards)==90
tick=''.join(f'<u style="left:{10.5+63*i}mm;top:{t}mm;height:7mm;border-left:.2mm solid #000"></u>' for i in range(4) for t in(6,284))+''.join(f'<u style="top:{16.5+88*i}mm;left:{t}mm;width:5mm;border-top:.2mm solid #000"></u>' for i in range(4) for t in(3.5,201.5))
css=F+'''@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:8.6pt/1.22 B;color:#000}
.pg{width:210mm;height:297mm;position:relative;padding:16.5mm 10.5mm;display:grid;grid-template-columns:repeat(3,63mm);grid-template-rows:repeat(3,88mm);break-after:page;overflow:hidden}.pg:last-child{break-after:auto}u{position:absolute}
.card{border:.12mm solid #999;padding:3.5mm 4mm 3mm;display:flex;flex-direction:column;position:relative;overflow:hidden}i,em{font-style:normal}
.hd{display:flex;align-items:center;gap:1.6mm;height:8mm;margin-bottom:1.5mm}.nm{font:700 13pt/1 C;flex:1}.cost{width:7.6mm;height:7.6mm;border:.45mm solid #000;border-radius:50%;font:700 14pt/6.7mm C;text-align:center}
.fl{width:5.6mm;height:5.6mm;border:.3mm solid #000;transform:rotate(45deg);margin-right:1.2mm}.fl em{display:block;transform:rotate(-45deg);font:700 10.5pt/5mm C;text-align:center}
.art{width:55mm;height:27mm;border:.2mm solid #000;flex:none}.br{font-weight:600;font-size:7pt;color:#444}.ft span{white-space:nowrap}.ty{display:flex;justify-content:space-between;align-items:baseline;font:600 9pt/1 C;padding:1.5mm 0;border-bottom:.2mm solid #000;margin-bottom:1.6mm}
.tx{flex:1}.tx p{margin-bottom:1.1mm}.rem{font-style:italic;font-size:7.6pt;color:#333}
.card:not(.sh) .tx{font-size:9.6pt}.card:not(.sh) .rem{font-size:8.4pt}.sr{position:absolute;right:4mm;bottom:7mm;display:flex;border:.35mm solid #000;background:#fff}.sr span{font:700 14pt/1 C;padding:.8mm 1.8mm;text-align:center}.sr span+span{border-left:.2mm solid #000}.sr small{display:block;font:600 5.5pt/1 C}
.ft{display:flex;justify-content:space-between;font:5.4pt/1 B;color:#333}
.tk{display:grid;grid-template-columns:repeat(7,1fr);gap:.6mm;margin-bottom:2mm}.tk i{border:.15mm solid #555;font:600 9pt/4.6mm C;text-align:center}.tk .th{border:.55mm solid #000;line-height:3.8mm}
.es{display:grid;gap:1mm;margin-bottom:2.5mm}.es div{display:flex;align-items:center;gap:3mm;border:.25mm solid #000;padding:.6mm 3mm}.es b{font:700 15pt/1.05 C;width:6mm}.aid h4{font:700 9.5pt/1 C;margin:.6mm 0 .5mm}.aid .tx{font-size:8pt}'''
if TH:css+='''.card{border-color:#999}.card::before{content:"";position:absolute;inset:1.5mm;border:.25mm solid #000;border-radius:2.5mm;pointer-events:none}.nm{font-size:13.5pt}
.art{border-radius:9mm 9mm 0 0}.ic{padding:1mm}.ic path{fill:#ddd;stroke:#000;stroke-width:5;stroke-linejoin:round}.fv{font-style:italic;color:#333;font-size:8.6pt;border-left:.4mm solid #777;padding-left:1.6mm;margin-top:1.4mm}
.ic-by{font:5.4pt/1 B;color:#333;margin-bottom:.8mm}.sr{bottom:9mm}.sh .ic{height:24mm}body{font-variant-numeric:lining-nums}.cost,.fl em,.sr span,.tk i,.es b{font-family:B;font-variant-numeric:lining-nums}'''
open('cards.html','w').write(f'<meta charset=utf-8><title>Flowhold, {d["title"]}</title><style>{css}</style>'+''.join(f'<div class=pg>{"".join(cards[i:i+9])}{tick}</div>' for i in range(0,90,9)))
# pocketmod: A4 landscape. top row rotated: 5 4 3 2, bottom row: 6 7 8 1
kw=[("Anchor","The opponent's effects cannot target it."),("Brace [N]","Prevent the first N damage in each Conflict."),("Echo","Extra effect when it goes to the Discard, even if pitched."),("Guard","Must defend if you assign any defenders."),("Linked [X]","Attach only to a Persistent with Type or Trait X."),("Surge [N]","Extra effect if your Integrity is N or lower."),("Swift","Can be played as a reaction."),("Volatile","Goes to the Void, not the Discard.")]
pp={1:f'<div class=cv><small>Core Engine v0.2</small><h1>Flowhold</h1><p>{d["title"] if TH else "An Open Expandable<br>Card Game Engine"}</p>{icon(d["cover"]) if TH else art("S",6,1)}<h2>Quick Rules</h2><p>Two players. Use the {d["title"]} starter decks.</p></div>',
2:'''<h3>Goal and setup</h3><p>Reduce the opponent's Stronghold to <b>0 Integrity</b>.</p><p>You need a deck and a Stronghold each, the Escalation Track, and small counters for Flow, damage, and Integrity.</p><ol><li>Put your Stronghold in front of you: <b>20 Integrity</b>. Set Base Flow to 3.</li><li>Shuffle your deck. This is your <b>Archive</b>. Draw <b>5</b> cards.</li><li>Once, you may shuffle your whole Hand back and draw 5 again.</li><li>Choose the first player at random. The second player draws <b>2 extra</b> cards in their first Upkeep.</li></ol><p>'''+' '.join(f"<b>{k}</b> uses {d['strongholds'][i]['name']}." for i,k in enumerate(dict.fromkeys(c['deck'] for c in d['cards'])))+'</p>',
3:'''<h3>Cards</h3><p><b>Circle:</b> Cost, the Flow you pay.<br><b>Diamond:</b> Flow Value, the Flow it gives when pitched.<br><b>STR:</b> Strength, damage dealt.<br><b>RES:</b> Resilience, damage needed to remove it.</p><p><b>Persistent.</b> Stays on the Field.<br><b>Event.</b> Resolves, then goes to the Discard.<br><b>Modifier.</b> Attaches to a card. It leaves play with that card.</p><p><b>Ready:</b> upright, can be used.<br><b>Committed:</b> turned sideways, already used.</p><p><b>Discard:</b> face-up pile.<br><b>Void:</b> out of the game.</p>''',
4:'''<h3>Flow</h3><p>In your Upkeep, lose old Flow and gain <b>Base Flow</b>. It lasts until your next Upkeep, so you can save some for the opponent's turn.</p><p><b>Pitch.</b> When you pay Flow, you may discard other cards from your Hand. Each adds its Flow Value. Any excess is lost.</p><h3>Escalation</h3><p>The first time <b>each</b> Stronghold drops to or below <b>15, 10, and 5</b>, move the track one step. Both players get +1 Base Flow from their next Upkeep. The maximum is 7.</p><h3>Empty Archive</h3><p>Lose 1 Integrity for each card you cannot draw.</p>''',
5:'''<h3>Your turn</h3><p><b>1. Upkeep.</b> Ready your Persistents. Reset Flow. Draw <b>2</b>. Resolve start-of-turn effects.</p><p><b>2. Action Window.</b> You go first, then players alternate one action each:</p><ul><li>play a card</li><li>activate an ability</li><li>declare a Conflict (only on your own turn)</li><li>pass</li></ul><p>You may act again after passing. Two passes in a row end the window.</p><p><b>3. End Phase.</b> Resolve end-of-turn effects. Discard down to <b>7</b> cards.</p><p class=bx>Your opponent acts during your turn too. Watch their unspent Flow.</p>''',
6:'''<h3>Conflict</h3><ol><li><b>Attack.</b> Commit one or more Ready Persistents. A Persistent <b>cannot attack on the turn it entered play</b>.</li><li><b>React.</b> See the next page.</li><li><b>Defend.</b> The defender assigns any Ready Persistents, or none. Defending does not Commit them.</li><li><b>Compare total Strength.</b> With no defenders, the Stronghold loses the attackers' total. Otherwise it loses only the attackers' excess, if any.</li><li><b>Deal damage.</b> If there are defenders, each side divides damage equal to its total among the enemy cards, at the same time.</li></ol><p>Damage stays. When damage equals or exceeds Resilience, the card goes to the Discard.</p>''',
7:'''<h3>Reactions</h3><p>After a card, ability, or Conflict is declared, the <b>opponent</b> may react first. Then alternate until both decline.</p><p>Use only <b>Swift</b> cards and <b>Reaction</b> abilities, and pay as normal. The last reaction resolves first. The original action resolves at the end.</p><h3>Example</h3><p>Ada attacks with a 3/3 and a 4/4. Bruno defends with a 2/5. Totals: <b>7 against 2</b>.</p><p>Bruno's Stronghold loses 5. Ada's 7 damage removes the 2/5. Bruno puts his 2 damage on the 3/3, which survives with 1 Resilience left.</p>''',
8:'<h3>Keywords</h3><dl>'+''.join(f'<div><dt>{a}.</dt> <dd>{b}</dd></div>' for a,b in kw)+'</dl><p class=cr>Design: Roberto Bisceglie. Zotiquest Games. CC BY-SA 4.0. Draft for playtesting.'+(f" Cover icon by {d['authors'][d['cover'].split('/')[0]]}, game-icons.net, CC BY 3.0." if TH else '')+'</p>'}
cell=lambda n,r:f'<section class="{"r" if r else ""}">{pp[n]}{"" if n==1 else f"<s>{n}</s>"}</section>'
pcss=F+'''@page{size:297mm 210mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{width:297mm;height:210mm;font:8.8pt/1.2 B;position:relative;overflow:hidden;display:grid;grid-template-columns:repeat(4,74.25mm);grid-template-rows:repeat(2,105mm)}
section{padding:7mm 7mm 6mm;position:relative;overflow:hidden}.r{transform:rotate(180deg)}h3{font:700 13pt/1 C;border-bottom:.3mm solid #000;padding-bottom:.8mm;margin-bottom:1.5mm}p+h3{margin-top:2.4mm}p,ol,ul{margin-bottom:1.5mm}ol,ul{padding-left:3.8mm}li{margin-bottom:.8mm}s{position:absolute;bottom:4mm;right:7mm;text-decoration:none;font:600 8pt/1 C}
.cv{height:100%;display:flex;flex-direction:column}.cv h1{font:700 40pt/.95 C;margin:1mm 0 1mm}.cv h1+p{font:600 12pt/1.1 C;margin-bottom:6mm}.cv h2{font:700 17pt/1 C;margin:4mm 0 1mm}.cv .art{width:60mm;height:29mm}.cv small{font:600 9pt/1 C}.bx{border:.3mm solid #000;padding:1.3mm 1.8mm}dt{font-weight:700;display:inline}dd{display:inline}dd::after{content:'';display:block;height:1.3mm}.cr{font-size:6.4pt;padding-right:5mm;margin-top:2mm}
q{position:absolute;quotes:none}.f{border:0 dashed #bbb}.cut{left:74.25mm;width:148.5mm;top:105mm;border-top:.35mm solid #000}'''
fold=''.join(f'<q class=f style="left:{74.25*i}mm;top:0;height:210mm;border-left-width:.15mm"></q>' for i in(1,2,3))+'<q class=f style="left:0;width:297mm;top:105mm;border-top-width:.15mm"></q><q class=cut></q>'
if TH:pcss+='body{font-variant-numeric:lining-nums}.ic path{fill:#ddd;stroke:#000;stroke-width:5}.cv h1{font-size:36pt}body{font-size:9.2pt}'
open('pocket.html','w').write(f'<meta charset=utf-8><title>Flowhold, Quick Rules</title><style>{pcss}</style>'+''.join(cell(n,1) for n in(5,4,3,2))+''.join(cell(n,0) for n in(6,7,8,1))+fold)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--no-sandbox','--allow-file-access-from-files'])
    for h,o,w,hh in(('cards',f"Flowhold_{d['title'].replace(' ','_')}_Print_and_Play",'210mm','297mm'),('pocket','Flowhold_'+(d['title'].replace(' ','_')+'_' if TH else '')+'Quick_Rules_Pocketmod','297mm','210mm')):
        g=b.new_page();g.goto(f'file://{os.getcwd()}/{h}.html');g.evaluate('document.fonts.ready')
        print(SET,h,g.evaluate('''()=>{const o=[];document.querySelectorAll('.card').forEach(c=>{const t=c.querySelector('.tx'),s=c.querySelector('.sr');if(!t)return;const n=c.querySelector('.nm');const l=[...t.children].pop();const lb=l?l.getBoundingClientRect().bottom:0;if(c.scrollHeight>c.clientHeight+1||n.getBoundingClientRect().height>30||t.scrollHeight>t.clientHeight+1||(s&&lb>s.getBoundingClientRect().top))o.push(n.textContent)});document.querySelectorAll('section').forEach((s,i)=>{const pad=s.clientHeight-22;if(s.scrollHeight>s.clientHeight+1)o.push('sec'+i);const k=[...s.children].filter(x=>x.tagName!='S');const e=k[k.length-1];o.push(i+':'+Math.round((e.offsetTop+e.offsetHeight)/s.clientHeight*100)+'%')});return [...new Set(o)]}'''))
        if h=='cards':
            os.makedirs('../docs/assets/cards',exist_ok=True)
            z=b.new_page(device_scale_factor=2);z.goto(f'file://{os.getcwd()}/{h}.html');z.evaluate('document.fonts.ready')
            seen=set()
            for e in z.locator('.card').all():
                code=re.search(r'[A-Z]+-\d-\d{3}',e.inner_text())[0].lower()
                if code in seen:continue
                seen.add(code)
                im=Image.open(io.BytesIO(e.screenshot())).convert('L').quantize(16)
                im.save(f'../docs/assets/cards/{code}.png',optimize=True)
        g.pdf(path=f'../dist/{o}.pdf',width=w,height=hh,print_background=True,prefer_css_page_size=True)
