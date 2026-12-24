// Set 0 simulator (real cards, greedy bots). node sim/set0.js [games] [matchup regex]
const {Worker,isMainThread,parentPort,workerData}=require('worker_threads');const S0=JSON.parse(require('fs').readFileSync(__dirname+'/../data/set-0.json'));
const DK={Vanguard:[],Bastion:[]};for(const c of S0.cards)DK[c.deck].push([{n:c.name,t:c.type[0],c:c.cost,f:c.flow,s:c.strength,r:c.resilience,tr:c.traits,...c.m},c.copies]);
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const str=u=>u.c.s+u.ms,rem=u=>u.c.r+u.mr-u.d,br=u=>u.c.brace||0,val=u=>str(u)*1.1+rem(u)*.8+.6+(u.c.sig?1.8:0)+(u.c.heal?.8:0)+(u.c.anchor?.4:0),sum=a=>a.reduce((x,u)=>x+str(u),0);
const HV=1.9,iv=(I,n)=>n>=I?1000:n*(I<=8?1.7:1.05);
function game(R,seed){const rnd=rng(seed),st={turns:0,conf:0,blocked:0,react:0,flowReact:0,naAct:0,played:{},acts:0};
 const names=R.decks[0]!==R.decks[1]&&(seed&1)?[R.decks[1],R.decks[0]]:R.decks.slice();
 const mk=n=>{let d=[];for(const[c,k]of DK[n])for(let i=0;i<k;i++)d.push(c);for(let i=d.length-1;i>0;i--){const j=rnd()*(i+1)|0;[d[i],d[j]]=[d[j],d[i]]}return{n,sh:n==='Vanguard'?'press':'fort',I:20,fl:0,h:d.splice(0,5),d,f:[],x:[0,0,0]}};
 const pl=names.map(mk);let notch=0,over=-1;
 const draw=(p,n)=>{while(n-->0){if(p.d.length)p.h.push(p.d.pop());else if(R.fat)hurt(pl.indexOf(p),1)}};
 const hurt=(i,n)=>{const p=pl[i];if(n<=0)return;p.I-=n;[15,10,5].forEach((t,k)=>{if(p.I<=t&&!p.x[k]){p.x[k]=1;notch=Math.min(4,notch+1)}});if(p.I<=0&&over<0)over=1-i};
 const echo=(i,c)=>{if(c.echo==='draw')draw(pl[i],1);else if(c.echo==='hit1'){const t=pl[1-i].f.filter(u=>!u.c.anchor&&rem(u)>0).sort((a,b)=>rem(a)-rem(b)||val(b)-val(a))[0];if(t)t.d++}};
 const clean=()=>{let ch=1;while(ch){ch=0;pl.forEach((p,i)=>{const dead=p.f.filter(u=>rem(u)<=0);if(dead.length){ch=1;p.f=p.f.filter(u=>rem(u)>0);dead.forEach(u=>echo(i,u.c))}})}};
 const pay=(p,c,cost)=>{let need=(c?c.c:cost)-p.fl;if(need<=0)return[];const o=p.h.slice();if(c)o.splice(o.indexOf(c),1);o.sort((a,b)=>b.f-a.f||(b.echo?1:0)-(a.echo?1:0)||a.c-b.c);const out=[];for(const x of o){if(need<=0)break;if(x.f>0){out.push(x);need-=x.f}}return need<=0?out:null};
 const spend=(i,c,cost,pit)=>{const p=pl[i];p.fl=Math.max(0,p.fl-cost);if(c)p.h.splice(p.h.indexOf(c),1);for(const x of pit)p.h.splice(p.h.indexOf(x),1);pit.forEach(x=>echo(i,x));};
 const split=(dmg,us)=>{let tot=0;for(const u of us)tot+=rem(u)+br(u);if(tot<=dmg)return us.map(rem);let best=-1,bm=0;const n=Math.min(us.length,5);for(let m=0;m<1<<n;m++){let c=0,v=0;for(let i=0;i<n;i++)if(m>>i&1){c+=rem(us[i])+br(us[i]);v+=val(us[i])}if(c<=dmg&&v>best){best=v;bm=m}}
  const out=us.map(()=>0);let l=dmg;for(let i=0;i<n;i++)if(bm>>i&1){out[i]=rem(us[i]);l-=out[i]+br(us[i])}
  for(const i of us.map((_,i)=>i).filter(i=>!(bm>>i&1)).sort((a,b)=>val(us[b])-val(us[a]))){const q=Math.min(l-br(us[i]),rem(us[i])-1);if(q>0){out[i]=q;l-=q+br(us[i])}}return out};
 const resolve=(A,D,bA,bD)=>{const a=Math.max(0,sum(A)+bA),d=D.length?sum(D)+bD:0;return D.length?{sh:Math.max(0,a-d),da:split(d,A),dd:split(a,D)}:{sh:a,da:A.map(()=>0),dd:[]}};
 const loss=(us,d)=>us.reduce((x,u,i)=>x+(d[i]>=rem(u)?val(u):d[i]*.8),0);
 const subs=(us,cap)=>{const s=us.slice().sort((a,b)=>val(b)-val(a)).slice(0,cap),o=[];for(let m=1;m<1<<s.length;m++)o.push(s.filter((_,i)=>m>>i&1));return o};
 const score=(A,D,di,bA,bD)=>{const r=resolve(A,D,bA,bD);return{r,D,v:iv(pl[di].I,r.sh)+loss(D,r.dd)-loss(A,r.da)}};
 const block=(A,di,bA,bD)=>{const rd=pl[di].f.filter(u=>!u.k&&rem(u)>0),gd=rd.filter(u=>u.c.g);let b=score(A,[],di,bA,bD);const oth=rd.filter(u=>!u.c.g);
  const opts=gd.length?[gd,...subs(oth,4).map(x=>gd.concat(x))]:subs(oth,5);for(const D of opts){const s=score(A,D,di,bA,bD);if(s.v<b.v)b=s}return b};
 function attack(ai,T){const p=pl[ai],q=pl[1-ai],rd=p.f.filter(u=>!u.k&&u.e!==T&&str(u)>0);let b=null;const opS=sum(q.f);
  for(const A of subs(rd,5)){const oth=p.f.filter(u=>!u.k&&!A.includes(u));for(const pr of p.sh==='press'&&oth.length?[0,1]:[0]){const pu=pr?oth.slice().sort((a,b)=>str(a)-str(b))[0]:null;const s=block(A,1-ai,pr?2:0,0);const stay=sum(oth.filter(u=>u!==pu)),all=stay+sum(A)+(pu?str(pu):0);const e=Math.max(0,opS-stay);
   const v=s.v-(e>=p.I?25:e*.35)+Math.max(0,opS-all)*.35;if(!b||v>b.v)b={A,v,pu}}}return b}
 function plays(i,active){const p=pl[i],q=pl[1-i],o=[];
  for(const c of new Set(p.h)){if(c.k==='pump')continue;const pit=pay(p,c);if(!pit)continue;let g=-HV-pit.length*HV*.8,tg=null;
   if(c.t==='P'){g+=val({c,d:0,ms:0,mr:0})+(p.f.length<2?1.5:0)+(c.surgeDraw&&p.I<=10?HV:0);if(!active)g-=.3}
   else if(c.t==='M'){const t=p.f.filter(u=>u.c.tr===c.link).sort((a,b)=>val(b)-val(a))[0];if(!t)continue;tg=t;g+=(c.ms||0)*1.3+(c.mr||0)*.85}
   else if(c.k==='draw')g+=Math.min(2,p.d.length)*HV-.4-(p.d.length<3?3:0);
   else if(c.k==='burn')g+=iv(q.I,p.I<=10?4:2)*1.1;
   else if(c.k==='ready'){const t=p.f.filter(u=>u.k).sort((a,b)=>str(b)-str(a))[0];if(!t||!active)continue;tg=t;g+=str(t)*.95}
   else{for(const u of q.f){if(u.c.anchor)continue;const w=rem(u)<=c.v?val(u):c.v*.5;if(!tg||w>tg.w)tg={u,w}}if(!tg)continue;g+=tg.w-1.2;tg=tg.u}
   if(active&&R.keep){const can=x=>x!==c&&x.sw&&x.c;if(p.h.some(x=>can(x)&&x.c<=p.fl)&&!p.h.some(x=>can(x)&&x.c<=Math.max(0,p.fl-c.c)))g-=R.hold===p.n?2.5:.5}
   o.push({c,pit,g,tg})}
  const ma=p.f.find(u=>u.c.heal&&!u.k);if(ma&&p.fl>=1){const t=p.f.filter(u=>u.d>0).sort((a,b)=>b.d-a.d)[0];if(t){const h=Math.min(2,t.d);o.push({heal:ma,tg:t,pit:[],g:h*.8-.3+(active?-.5:.4)})}}
  return o.sort((a,b)=>b.g-a.g)[0]}
 function doPlay(i,m,T){const p=pl[i];if(m.heal){p.fl--;m.heal.k=1;m.tg.d-=Math.min(2,m.tg.d);return}const c=m.c;st.played[c.n]=(st.played[c.n]||0)+1;spend(i,c,c.c,m.pit);
  if(c.t==='P'){p.f.push({c,d:0,k:0,e:T,ms:0,mr:0});if(c.surgeDraw&&p.I<=10)draw(p,1)}else if(c.t==='M'){m.tg.ms+=c.ms||0;m.tg.mr+=c.mr||0}else if(c.k==='draw')draw(p,c.v);else if(c.k==='burn')hurt(1-i,p.I<=10?4:2);else if(c.k==='ready')m.tg.k=0;else m.tg.d+=c.v;
  if(c.t==='E'&&!c.vol)echo(i,c);clean()}
 function conflict(ai,k,T){const di=1-ai;let A=k.A,bA=0,bD=0,fort=0;st.conf++;A.forEach(u=>u.k=1);if(k.pu){k.pu.k=1;bA+=2}const live=()=>A=A.filter(u=>rem(u)>0&&pl[ai].f.includes(u));
  for(let n=0,i=di,pass=0;n<8&&pass<2;n++,i=1-i){live();if(!A.length)return;const p=pl[i],sg=i===ai?1:-1,now=block(A,di,bA,bD).v;let b=null;
   for(const c of new Set(p.h)){if(!c.sw)continue;const pit=pay(p,c);if(!pit||pit.length>2)continue;let v,tg;
    if(c.k==='pump')v=(block(A,di,bA+(i===ai?3:0),bD+(i===di?3:0)).v-now)*sg;
    else if(c.t==='P'){if(i===ai)continue;const u={c,d:0,k:0,e:T,ms:0,mr:0};p.f.push(u);v=now-block(A,di,bA,bD).v+val(u);p.f.pop()}
    else{for(const u of(i===ai?pl[di].f:A)){if(u.c.anchor)continue;u.d+=c.v;const kd=rem(u)<=0,L=A.filter(x=>rem(x)>0),w=L.length?block(L,di,bA,bD).v:0;u.d-=c.v;const z=(w-now)*sg+(kd?val(u):c.v*.5);if(v===undefined||z>v){v=z;tg=u}}if(v===undefined)continue}
    v-=HV+pit.length*HV*.8;if(v>.6&&(!b||v>b.v))b={c,pit,v,tg}}
   if(i===di)for(const u of p.f){if(!u.c.sig||u.k)continue;u.k=1;const v=now-block(A,di,bA-2,bD).v;u.k=0;if(v>.5&&(!b||v>b.v))b={sig:u,v}}
   if(b){pass=0;if(i===di){st.react++;if(b.c&&!b.pit.length)st.flowReact++}if(b.sig){b.sig.k=1;bA-=2}else{st.played[b.c.n]=(st.played[b.c.n]||0)+1;spend(i,b.c,b.c.c,b.pit);if(b.c.k==='pump'){if(i===ai)bA+=3;else bD+=3}else if(b.c.t==='P')p.f.push({c:b.c,d:0,k:0,e:T,ms:0,mr:0});else{b.tg.d+=b.c.v}clean()}}else pass++;
   if(over>=0)return}
  live();if(!A.length)return;const s=block(A,di,bA,bD),q=pl[di];let sh=s.r.sh;
  if(q.sh==='fort'&&q.h.length&&sh>0&&(sh>=q.I||iv(q.I,Math.min(2,sh))>HV)){const x=q.h.slice().sort((a,b)=>(b.echo?1:0)-(a.echo?1:0)||a.c-b.c)[0];q.h.splice(q.h.indexOf(x),1);echo(di,x);sh=Math.max(0,sh-2)}
  if(s.D.length)st.blocked++;A.forEach((u,i)=>u.d+=s.r.da[i]);s.D.forEach((u,i)=>u.d+=s.r.dd[i]);hurt(di,sh);clean()}
 for(let T=0;T<100&&over<0;T++){const a=T&1,p=pl[a];st.turns++;p.f.forEach(u=>u.k=0);p.fl=3+notch;draw(p,2+(T===1?2:0));if(over>=0)break;let pass=0,cur=a,n=0;
  while(pass<2&&over<0&&n++<80){let did=0;const m=plays(cur,cur===a);if(cur===a){const k=attack(a,T);if(k&&k.v>500){conflict(a,k,T);did=1}else if(m&&m.g>.4){doPlay(cur,m,T);did=1}else if(k&&k.v>.5){conflict(a,k,T);did=1}}else if(m&&m.g>.4){doPlay(cur,m,T);did=1;st.naAct++}
   if(did)pass=0;else pass++;cur=1-cur}
  while(p.h.length>7){p.h.sort((x,y)=>y.c-x.c);p.h.shift()}if(!R.keep)p.fl=0}
 st.win=over;st.first=over===0;st.wd=over<0?null:pl[over].n;return st}
if(!isMainThread){const{R,s,n}=workerData,o=[];for(let i=0;i<n;i++)o.push(game(R,s+i));parentPort.postMessage(o)}
else(async()=>{const N=+process.argv[2]||3000,VB=['Vanguard','Bastion'];const V={'V vs B':{decks:VB},'V vs B, Bastion holds Flow':{decks:VB,hold:'Bastion'},'V vs B, old Flow rule':{decks:VB,keep:0},'V vs B, no fatigue':{decks:VB,fat:0},'V mirror':{decks:['Vanguard','Vanguard']},'B mirror':{decks:['Bastion','Bastion']}};
 for(const k in V){if(process.argv[3]&&!k.match(new RegExp(process.argv[3])))continue;const R={keep:1,fat:1,...V[k]},n=N/2;const r=(await Promise.all([0,1].map(i=>new Promise((y,z)=>{const w=new Worker(__filename,{workerData:{R,s:5e6+i*n,n}});w.on('message',y);w.on('error',z)})))).flat();const m=r.length,Q=f=>r.reduce((x,g)=>x+f(g),0),d=r.filter(g=>g.win>=0),t=r.map(g=>g.turns).sort((a,b)=>a-b),pc=x=>(100*x).toFixed(1)+'%';
 console.log(k.padEnd(28),'Vanguard',pc(d.filter(g=>g.wd==='Vanguard').length/d.length),'first',pc(d.filter(g=>g.first).length/d.length),'turns',t[m>>1],'p90',t[m*.9|0],'blocked',pc(Q(g=>g.blocked)/Q(g=>g.conf)),'react/conf',(Q(g=>g.react)/Q(g=>g.conf)).toFixed(2),'flow-only cards/game',(Q(g=>g.flowReact)/m).toFixed(2),'nonactive/turn',(Q(g=>g.naAct)/Q(g=>g.turns)).toFixed(2),'stall',pc(1-d.length/m));
 if(k==='V vs B'){const c={};r.forEach(g=>{for(const x in g.played)c[x]=(c[x]||0)+g.played[x]});console.log('  plays per copy per game:',S0.cards.map(x=>x.name+' '+((c[x.name]||0)/m/x.copies).toFixed(2)).join(', '))}}})()
