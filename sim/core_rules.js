// Flowhold: bot-vs-bot rules simulator. Usage: node sim/core_rules.js [games]
// Predates the empty Archive penalty. Placeholder cards, greedy one-ply bots, no Stronghold abilities.
const {Worker,isMainThread,parentPort,workerData}=require('worker_threads');
const P=(n,c,f,s,r,g)=>({n,t:'P',c,f,s,r,g:!!g});
const DECK=[[P('Scout',1,1,1,2),3],[P('Raider',2,1,3,1),3],[P('Soldier',2,1,2,3),3],[P('Warden',2,1,1,4,1),3],
 [P('Knight',3,1,3,3),3],[P('Wall',3,2,2,5,1),3],[P('Veteran',4,1,4,4),3],[P('Keeper',4,2,3,6),3],[P('Champion',5,1,5,5),3],[P('Titan',6,1,6,7),2],
 [{n:'Strike',t:'E',c:2,f:2,k:'hit',v:3,sw:1},3],[{n:'Surge',t:'E',c:1,f:2,k:'pump',v:3,sw:1},3],[{n:'Study',t:'E',c:2,f:1,k:'draw',v:2},3],[{n:'Ruin',t:'E',c:4,f:2,k:'hit',v:5},2]];
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const rem=u=>u.c.r-u.d, val=u=>u.c.s*1.1+rem(u)*.8+.6, sum=a=>a.reduce((x,u)=>x+u.c.s,0);
function game(R,seed){
 const rnd=rng(seed), st={turns:0,naAct:0,naFlow:0,act:0,conf:0,blocked:0,atkFree:0,wound:0,react:0,oppFlow:0};
 const mk=()=>{let d=[];for(const[c,n]of DECK)for(let i=0;i<n;i++)d.push(c);for(let i=d.length-1;i>0;i--){const j=rnd()*(i+1)|0;[d[i],d[j]]=[d[j],d[i]]}return{I:20,fl:0,h:d.splice(0,R.hand),d,f:[],x:[0,0,0]}};
 const pl=[mk(),mk()];let notch=0,over=-1;
 const draw=(p,n)=>{while(n--&&p.d.length)p.h.push(p.d.pop())};
 const base=()=>{return 3+notch};
 const hurt=(i,n)=>{const p=pl[i];if(n<=0)return;p.I-=n;[15,10,5].forEach((t,k)=>{if(p.I<=t&&!p.x[k]){p.x[k]=1;
   if(R.esc==='text')notch=Math.min(4,notch+1);
   else{const o=pl[1-i];if(!o.x[k])notch=Math.min(4,notch+1);else if(notch>=3)notch=4}}});if(p.I<=0&&over<0)over=1-i};
 const clean=()=>pl.forEach(p=>p.f=p.f.filter(u=>rem(u)>0));
 // payment: Flow first, then cheapest pitch; null if impossible
 const pay=(p,c)=>{let need=c.c-p.fl;if(need<=0)return[];const o=p.h.filter(x=>x!==c||p.h.indexOf(c)!==p.h.lastIndexOf(c)).slice();
   let k=o.indexOf(c);if(k<0&&p.h.filter(x=>x===c).length>1);else if(k>=0)o.splice(k,1);
   o.sort((a,b)=>(b.f-a.f)||(a.c-b.c));const out=[];for(const x of o){if(need<=0)break;if(x.f>0){out.push(x);need-=x.f}}return need<=0?out:null};
 const spend=(p,c,pit)=>{p.fl=Math.max(0,p.fl-c.c);p.h.splice(p.h.indexOf(c),1);for(const x of pit)p.h.splice(p.h.indexOf(x),1)};
 const HV=1.9;
 // best damage split: returns [killed value, set of kills, leftover target]
 const split=(dmg,us)=>{let best=-1,bm=0;const n=Math.min(us.length,7);for(let m=0;m<1<<n;m++){let c=0,v=0;for(let i=0;i<n;i++)if(m>>i&1){c+=rem(us[i]);v+=val(us[i])}if(c<=dmg){v+=Math.min(dmg-c,3)*.01;if(v>best){best=v;bm=m}}}
   const out=us.map(()=>0);let l=dmg;for(let i=0;i<n;i++)if(bm>>i&1){out[i]=rem(us[i]);l-=out[i]}
   for(const i of us.map((_,i)=>i).filter(i=>!(bm>>i&1)).sort((a,b)=>val(us[b])-val(us[a]))){const q=Math.min(l,rem(us[i])-1);if(q>0){out[i]+=q;l-=q}}return out};
 const resolve=(A,D,bA,bD)=>{const a=sum(A)+bA,d=D.length?sum(D)+bD:0;let sh,da,dd;
   if(!D.length)return{sh:a,da:A.map(()=>0),dd:[]};
   sh=Math.max(0,a-d);
   if(R.conf==='all'){da=A.map(()=>a>d?0:d);dd=D.map(()=>d>a?0:a)}
   else{da=split(d,A);dd=split(a,D);if(R.conf==='spill'){sh=Math.max(0,a-D.reduce((x,u)=>x+rem(u),0))}}
   return{sh,da,dd}};
 const loss=(us,d)=>us.reduce((x,u,i)=>x+(d[i]>=rem(u)?val(u):d[i]*.8),0);
 const iv=(I,n)=>n>=I?1000:n*(I<=8?1.7:1.05);
 const subs=(us,cap)=>{const s=us.slice().sort((a,b)=>val(b)-val(a)).slice(0,cap),o=[];for(let m=1;m<1<<s.length;m++)o.push(s.filter((_,i)=>m>>i&1));return o};
 const score=(A,D,di,bA,bD)=>{const r=resolve(A,D,bA,bD);return{r,v:iv(pl[di].I,r.sh)+loss(D,r.dd)-loss(A,r.da)}};
 const block=(A,di,bA,bD)=>{const rd=pl[di].f.filter(u=>!u.k),gd=rd.filter(u=>u.c.g);let best=score(A,[],di,bA,bD);best.D=[];
   for(const D of subs(rd,5)){if(gd.length&&!(gd.every(g=>D.includes(g))||D.every(u=>u.c.g)))continue;const s=score(A,D,di,bA,bD);if(s.v<best.v){best=s;best.D=D}}return best};
 function attack(ai,T){const p=pl[ai],q=pl[1-ai],rd=p.f.filter(u=>!u.k&&!(R.sick&&u.e===T));let b=null;const opS=sum(q.f);
   for(const A of subs(rd,5)){const s=block(A,1-ai,0,0);const stay=sum(p.f.filter(u=>!u.k&&!A.includes(u)));const exp=Math.max(0,opS-stay);
     const v=s.v-(exp>=p.I?25:exp*.35)+Math.max(0,opS-stay-sum(A))*.35;if(!b||v>b.v)b={A,v}}
   return b}
 const swiftOK=(p)=>R.keep&&p.h.some(c=>c.sw&&c.c<=p.fl);
 function plays(i,T,active){const p=pl[i],q=pl[1-i],out=[];for(const c of new Set(p.h)){if(c.k==='pump')continue;const pit=pay(p,c);if(!pit)continue;
    if(!active&&!R.keep&&pit.length>2)continue;let g=-HV-pit.length*HV*.8,tg;
    if(c.t==='P'){g+=val({c,d:0})+(p.f.length<2?1.5:0);if(!active)g-=.3}
    else if(c.k==='draw')g+=Math.min(2,p.d.length)*HV+(-.5);
    else{for(const u of q.f){const w=rem(u)<=c.v?val(u):c.v*.5;if(!tg||w>tg.w)tg={u,w}}if(!tg)continue;g+=tg.w-1.2}
    if(R.keep&&p.h.some(x=>x!==c&&x.sw&&x.c<=p.fl)&&!p.h.some(x=>x!==c&&x.sw&&x.c<=Math.max(0,p.fl-c.c)))g-=active?(R.hold&&i===(seed&1)?2.5:.5):0;
    out.push({c,pit,g,tg:tg&&tg.u})}
   return out.sort((a,b)=>b.g-a.g)[0]}
 function doPlay(i,m,T){const p=pl[i];spend(p,m.c,m.pit);if(m.c.t==='P')p.f.push({c:m.c,d:0,k:0,e:T});else if(m.c.k==='draw')draw(p,2);else{m.tg.d+=m.c.v;clean()}}
 function conflict(ai,A,T){const di=1-ai;st.conf++;A.forEach(u=>u.k=1);let bA=0,bD=0,bn=[0,0];
   // one reaction each before defenders are assigned: hit or pump
   for(const i of[di,ai]){const p=pl[i],sg=i===ai?1:-1;A=A.filter(u=>rem(u)>0);if(!A.length)break;const now=block(A,di,bA,bD).v;let b=null;
     for(const c of new Set(p.h)){if(!c.sw)continue;const pit=pay(p,c);if(!pit||pit.length>2)continue;const cost=HV+pit.length*HV*.8;let v,tg;
       if(c.k==='pump'){v=(block(A,di,bA+(i===ai?3:0),bD+(i===di?3:0)).v-now)*sg}
       else{const us=(i===ai?pl[di].f:A);for(const u of us){u.d+=c.v;const k=rem(u)<=0;let L=A.filter(x=>rem(x)>0);const sv=pl[di].f;pl[di].f=sv.filter(x=>rem(x)>0);const w=(L.length?block(L,di,bA,bD).v:0);pl[di].f=sv;u.d-=c.v;const z=(w-now)*sg+(k?val(u):c.v*.5);if(v===undefined||z>v){v=z;tg=u}}if(v===undefined)continue}
       v-=cost;if(v>.6&&(!b||v>b.v))b={c,pit,v,tg}}
     if(b){if(i===di){st.react++}spend(p,b.c,b.pit);if(b.c.k==='pump'){if(i===ai)bA+=3;else bD+=3}else{b.tg.d+=b.c.v;clean()}}}
   A=A.filter(u=>rem(u)>0);if(!A.length)return;
   const s=block(A,di,bA,bD);if(s.D.length){st.blocked++;if(s.r.da.every((d,i)=>d===0))st.atkFree++;
     if(A.some((u,i)=>s.r.da[i]>0&&s.r.da[i]<rem(u))||s.D.some((u,i)=>s.r.dd[i]>0&&s.r.dd[i]<rem(u)))st.wound++}
   A.forEach((u,i)=>u.d+=s.r.da[i]);s.D.forEach((u,i)=>u.d+=s.r.dd[i]);clean();hurt(di,s.r.sh)}
 let lead=-1;
 for(let T=0;T<80&&over<0;T++){const a=T&1,p=pl[a];st.turns++;st.oppFlow+=pl[1-a].fl;p.f.forEach(u=>u.k=0);p.fl=base();draw(p,2+(T===1?R.bonus:0));
   let pass=0,cur=a,n=0;while(pass<2&&over<0&&n++<60){let did=0;
     const m=plays(cur,T,cur===a);
     if(cur===a){const k=attack(a,T);const best=m?m.g:-9;
       // develop first when worthwhile, unless the attack wins now
       if(k&&k.v>500){conflict(a,k.A,T);did=1}else if(m&&best>.4){doPlay(cur,m,T);did=1}else if(k&&k.v>.5){conflict(a,k.A,T);did=1}}
     else if(m&&m.g>.4){const fr=pl[cur].fl>0;doPlay(cur,m,T);did=1;st.naAct++;if(fr)st.naFlow++}
     if(did){pass=0;st.act++}else pass++;cur=1-cur}
   while(p.h.length>7){p.h.sort((x,y)=>y.c-x.c);p.h.shift()}
   if(!R.keep)p.fl=0;
   if(T===5){const v=pl.map(q=>q.I*1+q.f.reduce((x,u)=>x+val(u),0)+q.h.length*HV);lead=Math.abs(v[0]-v[1])<5?-1:v[0]>v[1]?0:1}}
 st.notch=notch;st.win=over;st.holder=over===(seed&1)?1:0;st.lead=lead;return st}
if(!isMainThread){const{R,s,n}=workerData,o=[];for(let i=0;i<n;i++)o.push(game(R,s+i));parentPort.postMessage(o)}
else{(async()=>{const N=+process.argv[2]||4000,W=require('os').cpus().length;const B={keep:1,conf:'both',esc:'text',hand:5,bonus:2,sick:1};
 const V={'v0.1 as written':{keep:0,conf:'all',sick:0},'v0.1 + entry rule':{keep:0,conf:'all'},'entry + Flow':{conf:'all'},'entry + Conflict':{keep:0},'ALL THREE (v0.2)':{},'v0.2, spill damage':{conf:'spill'},'v0.2, escalation table':{esc:'table'},'v0.2, hand 4':{hand:4},'v0.2, hand 6':{hand:6},'v0.2, 2nd player +1':{bonus:1},'v0.2, holder vs spender':{hold:1}};
 for(const k in V){const R={...B,...V[k]},n=Math.ceil(N/W);const r=(await Promise.all([...Array(W)].map((_,i)=>new Promise((y,z)=>{const w=new Worker(__filename,{workerData:{R,s:1e6+i*n,n}});w.on('message',y);w.on('error',z)})))).flat();
  const S=f=>r.reduce((x,g)=>x+f(g),0),m=r.length,d=r.filter(g=>g.win>=0),L=d.filter(g=>g.lead>=0),t=r.map(g=>g.turns).sort((a,b)=>a-b),pc=x=>(100*x).toFixed(1)+'%';
  console.log(k.padEnd(26),'turns med',t[m>>1],'p90',t[m*.9|0],'| P1',pc(d.filter(g=>g.win===0).length/d.length),'| leader@T6 wins',pc(L.filter(g=>g.win===g.lead).length/L.length),'| nonactive acts/turn',(S(g=>g.naAct)/S(g=>g.turns)).toFixed(2),'| reacts/conf',(S(g=>g.react)/S(g=>g.conf)).toFixed(2),'| blocked',pc(S(g=>g.blocked)/S(g=>g.conf)),'free',pc(S(g=>g.atkFree)/S(g=>g.blocked)),'wound',pc(S(g=>g.wound)/S(g=>g.blocked)),'| notch',(S(g=>g.notch)/m).toFixed(2),'| opp Flow',(S(g=>g.oppFlow)/S(g=>g.turns)).toFixed(2),R.hold?'| holder wins '+pc(d.filter(g=>g.holder).length/d.length):'','| stall',pc(1-d.length/m))}})()}
