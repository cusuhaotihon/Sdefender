import json
data=json.load(open('data.json'))
html=r'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SDF</title>
<meta name="application-name" content="SDF"><meta name="apple-mobile-web-app-title" content="SDF">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#2563eb">
<meta property="og:title" content="SDF"><meta property="og:site_name" content="SDF"><meta property="og:description" content="Tiến độ dự án VNPT S-Defender"><meta name="description" content="Tiến độ dự án VNPT S-Defender">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--bg:#f7f8fb;--surface:#fff;--ink:#1f2937;--ink2:#6b7280;--grid:#eceef3;--track:#eef0f5;--head:#eef3fb;--headink:#1e3a5f;
--c1:#5b9bf0;--c2:#f59a68;--c3:#4fc9ad;--c4:#f4c24d;--c5:#f0a0c2;--c6:#9b88ee;--good:#4cbf65;--warn:#e9a526;--crit:#ec7172;--idle:#aab2c0;--goodink:#2f9a49;--warnink:#b7791f;--critink:#d24d4e}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#12141a;--surface:#1a1d24;--ink:#e8eaee;--ink2:#9aa1ad;--grid:#272b33;--track:#272b33;--head:#1b2536;--headink:#cfe0fa;
--c1:#5b9bf0;--c2:#f08a55;--c3:#3fb89c;--c5:#e68ab0;--c6:#a899f0;--good:#46b85f;--goodink:#6fd286;--warnink:#f2c25e;--critink:#f28788}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
html{font-size:16px}
@media (min-width:1280px){html{font-size:17px}}
@media (min-width:1600px){html{font-size:18px}}
@media (min-width:1900px){html{font-size:19px}}
body{margin:0;background:var(--bg);color:var(--ink);font:0.9375rem/1.55 "Be Vietnam Pro",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:88rem;margin:0 auto;padding:1.75rem 1.5rem 3.5rem}
header{background:var(--head);color:var(--headink);border-radius:0.875rem;padding:1.25rem 1.5rem;margin-bottom:1.125rem;border:1px solid var(--grid)}
header{display:flex;align-items:center;gap:1rem}
.logo{flex:none;width:3.625rem;height:3.625rem;border-radius:0.875rem;background:var(--surface);border:1px solid var(--grid);color:#2563eb;font-weight:800;font-size:1.3125rem;letter-spacing:.02em;display:flex;align-items:center;justify-content:center}
@media (prefers-color-scheme:dark){.logo{color:#6ea8ff}}
h1{font-size:1.375rem;font-weight:700;margin:0;letter-spacing:-.01em}.sub{opacity:.8;margin:0.25rem 0 0;font-size:0.8125rem}
.kpis{display:grid;grid-template-columns:repeat(5,1fr);gap:0.875rem;margin-bottom:1.125rem}
.card{background:var(--surface);border:1px solid var(--grid);border-radius:0.875rem;padding:1.125rem 1.25rem}
.kpi{padding:1rem 1.125rem;border-left:0.25rem solid var(--a)}.kpi .v{font-size:2rem;font-weight:700;line-height:1.15;letter-spacing:-.01em}.kpi .l{color:var(--ink2);font-size:0.7812rem;margin-top:2px}
h2{font-size:0.9062rem;font-weight:600;margin:0 0 0.875rem}
.donuts{display:grid;grid-template-columns:repeat(3,1fr);gap:0.875rem;margin-bottom:1.125rem}
.dn{display:flex;align-items:center;justify-content:center;gap:1.5rem}
.dn svg{width:11rem;height:11rem;flex:none}.dn circle{cursor:pointer;transition:opacity .15s}.dn svg:hover circle:not(:hover){opacity:.6}
.ctr{font-size:19px;font-weight:700;fill:var(--ink)}.ctr2{font-size:9.5px;fill:var(--ink2)}
.legend{font-size:0.9rem;color:var(--ink2);display:grid;gap:0.4375rem;min-width:0}.legend i{display:inline-block;width:0.625rem;height:0.625rem;border-radius:0.1875rem;margin-right:0.5rem}
.legend b{color:var(--ink);font-weight:600;margin-left:0.25rem}
.head{display:flex;justify-content:space-between;align-items:center;gap:0.75rem;margin-bottom:0.375rem}.head h2{margin:0}
.task{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(13.75rem,1fr);gap:0.5rem 2rem;padding:0.875rem 0;border-top:1px solid var(--grid);align-items:center}.task:first-of-type{border-top:0}
.name{font-weight:600;font-size:0.875rem;line-height:1.4}
.meta{color:var(--ink2);font-size:0.7812rem;margin-top:0.3125rem;display:flex;gap:0.375rem 0.75rem;flex-wrap:wrap;align-items:center}
.prog{display:grid;grid-template-columns:1fr 3.375rem;gap:0.75rem;align-items:center}
.bar{height:0.5rem;background:var(--track);border-radius:0.3125rem;overflow:hidden}.bar div{height:100%;border-radius:0.3125rem}
.pct{font-variant-numeric:tabular-nums;text-align:right;font-size:0.8125rem;font-weight:600}
.badge{font-size:0.7188rem;font-weight:500;border-radius:62.4375rem;padding:1px 0.625rem;white-space:nowrap}
.chip{font-size:0.7812rem;display:inline-flex;align-items:center;gap:0.375rem}.chip i{width:0.5625rem;height:0.5625rem;border-radius:50%;display:inline-block}
.out{grid-column:1/-1;font-size:0.7812rem;color:var(--ink2);margin-top:-2px;word-break:break-word}
.tip{position:fixed;pointer-events:none;background:#1f2937;color:#fff;padding:0.375rem 0.625rem;border-radius:0.375rem;font-size:0.75rem;max-width:17.5rem;display:none;z-index:9}
.tblwrap{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:0.8125rem;display:none;min-width:40rem}th,td{text-align:left;padding:0.5rem 0.625rem;border-top:1px solid var(--grid);vertical-align:top}th{color:var(--ink2);font-weight:500}
button{background:var(--surface);border:1px solid var(--grid);color:var(--ink);border-radius:0.5rem;padding:0.3125rem 0.75rem;cursor:pointer;font:inherit;font-size:0.7812rem;white-space:nowrap}
.ov{position:fixed;inset:0;background:rgba(15,23,42,.35);display:flex;align-items:flex-start;justify-content:center;padding:4.5rem 1rem;z-index:20}
.pop{background:var(--surface);border:1px solid var(--grid);border-radius:0.875rem;box-shadow:0 0.75rem 2.5rem rgba(0,0,0,.18);max-width:28.75rem;width:100%;padding:1.25rem 1.375rem;border-top:0.25rem solid var(--c1)}
.pop h3{margin:0;font-size:1rem}.pop p{margin:2px 0 0.625rem;color:var(--ink2);font-size:0.7812rem}.pop ul{margin:0 0 0.875rem;padding-left:1.125rem;font-size:0.8125rem;max-height:45vh;overflow:auto}.pop li{margin:0.25rem 0}
.pop button{background:var(--c1);color:#fff;border:0;border-radius:0.5rem;padding:0.4375rem 1rem;cursor:pointer;font:inherit;font-size:0.8125rem}
.hd{flex:1;min-width:0}
.pdfbtn{display:inline-flex;align-items:center;gap:.45rem;flex:none;background:#2563eb;color:#fff;border:0;border-radius:.6rem;padding:.55rem 1rem;font:inherit;font-size:.9rem;font-weight:600;cursor:pointer}
.pdfbtn:hover{background:#1d4ed8}
@media (max-width:640px){.pdfbtn{padding:.5rem .7rem;font-size:.8rem}}
@media print{
@page{size:A4;margin:10mm}
html{font-size:11px!important}
:root{color-scheme:light;--bg:#fff;--surface:#fff;--ink:#1f2937;--ink2:#6b7280;--grid:#e5e7eb;--track:#eceff4;--head:#eef3fb;--headink:#1e3a5f;--c1:#5b9bf0;--c2:#f59a68;--c3:#4fc9ad;--c4:#f4c24d;--c5:#f0a0c2;--c6:#9b88ee;--good:#4cbf65;--warn:#e9a526;--crit:#ec7172;--idle:#aab2c0;--goodink:#2f9a49;--warnink:#b7791f;--critink:#d24d4e}
.logo{color:#2563eb!important}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{background:#fff}
main{max-width:none!important;padding:0!important}
.pdfbtn,#tg,.tip,.ov,#upd{display:none!important}
.kpis{grid-template-columns:repeat(5,1fr)!important}
.donuts{grid-template-columns:repeat(3,1fr)!important}
.dn{flex-direction:column!important;gap:.6rem!important}
.dn svg{width:9rem!important;height:9rem!important}
.task{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)!important;break-inside:avoid}
.card,.kpi{break-inside:avoid;box-shadow:none!important}
#list{display:block!important}#tbl{display:none!important}
.tblwrap{display:none!important}
}
@media (max-width:900px){.kpis{grid-template-columns:repeat(3,1fr)}.donuts{grid-template-columns:1fr}.dn{justify-content:flex-start;gap:1.75rem}}
@media (max-width:640px){main{padding:1rem 0.75rem 2.5rem}header{padding:1rem;gap:0.75rem}.logo{width:2.875rem;height:2.875rem;font-size:1.0625rem;border-radius:0.75rem}h1{font-size:1.1875rem}.card{padding:0.875rem 0.875rem}
.kpis{grid-template-columns:repeat(2,1fr);gap:0.625rem}.kpi:last-child{grid-column:1/-1}.kpi .v{font-size:1.375rem}
.dn{gap:1.125rem}.dn svg{width:7rem;height:7rem}
.task{grid-template-columns:1fr;gap:0.625rem}.head{align-items:flex-start}}
</style></head><body><main>
<header><div class="logo">SDF</div><div class="hd"><h1>Tiến độ dự án VNPT S-Defender</h1><p class="sub" id="sub"></p></div><button id="pdf" class="pdfbtn" type="button"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0l-4.5-4.5M12 15l4.5-4.5M4 20h16"/></svg>Xuất PDF</button></header>
<div class="kpis" id="kpis"></div>
<div class="donuts">
 <div class="card"><h2>Trạng thái đầu việc</h2><div class="dn" id="d1"></div></div>
 <div class="card"><h2>Đầu việc theo người phụ trách</h2><div class="dn" id="d2"></div></div>
 <div class="card"><h2>Tiến độ chung</h2><div class="dn" id="d3"></div></div>
</div>
<div class="card"><div class="head"><h2>Tiến độ từng đầu việc (sắp theo deadline)</h2><button id="tg">Xem dạng bảng</button></div>
<div id="list"></div><div class="tblwrap"><table id="tbl"><thead><tr><th>Đầu việc</th><th>Phụ trách</th><th>Trạng thái</th><th>%</th><th>Bắt đầu</th><th>Deadline</th></tr></thead><tbody></tbody></table></div></div>
<div class="tip" id="tip"></div>
</main>
<script>
let D=__DATA__;
function render(){
const pd=s=>{const[a,b,c]=s.split('/').map(Number);return new Date(c,b-1,a)};
const T=D.tasks.slice().sort((a,b)=>pd(a.deadline)-pd(b.deadline));
const today=new Date();today.setHours(0,0,0,0);
const n=T.length,done=T.filter(t=>t.status==='Hoàn thành').length;
const avg=T.reduce((s,t)=>s+(t.progress||0),0)/n;
const isLate=t=>t.status!=='Hoàn thành'&&pd(t.deadline)<today;
const late=T.filter(isLate).length;
const soon=T.filter(t=>t.status!=='Hoàn thành'&&pd(t.deadline)>=today&&(pd(t.deadline)-today)/864e5<=7).length;
const last=T.map(t=>pd(t.deadline)).sort((a,b)=>b-a)[0];
const f1=x=>x.toFixed(1).replace('.',',');
document.getElementById('sub').textContent='Cập nhật '+D.updated+' · '+n+' đầu việc · deadline cuối '+last.toLocaleDateString('vi-VN');
const k=(v,l,c)=>`<div class="card kpi" style="--a:${c}"><div class="v">${v}</div><div class="l">${l}</div></div>`;
document.getElementById('kpis').innerHTML=k(n,'Tổng đầu việc','var(--c1)')+k(done+'/'+n,'Hoàn thành','var(--good)')+k(f1(avg)+'%','Tiến độ trung bình','var(--c6)')+k(soon,'Đến hạn trong 7 ngày','var(--warn)')+k(late,'Trễ hạn','var(--crit)');
const tip=document.getElementById('tip');
function show(e,h){tip.innerHTML=h;tip.style.display='block';tip.style.left=Math.min(e.clientX+12,innerWidth-300)+'px';tip.style.top=(e.clientY+14)+'px'}
function hide(){tip.style.display='none'}
function bind(sel){document.querySelectorAll(sel).forEach(el=>{el.onmousemove=e=>show(e,el.dataset.t);el.onmouseleave=hide})}
function donut(id,items,cLabel,cSub){const tot=items.reduce((s,i)=>s+i.v,0),R=52,C=2*Math.PI*R;let off=0,svg='',lg='';
 items.forEach(i=>{if(!i.v)return;const len=C*i.v/tot;
  svg+=`<circle r="${R}" cx="75" cy="75" fill="none" stroke="${i.c}" stroke-width="22" stroke-dasharray="${Math.max(len-2,0.5)} ${C}" stroke-dashoffset="${-off}" transform="rotate(-90 75 75)" data-t="${i.l}: ${i.t||i.v}"/>`;off+=len;
  lg+=`<div><i style="background:${i.c}"></i>${i.l} <b>${i.t||i.v}</b></div>`});
 document.getElementById(id).innerHTML=`<svg viewBox="0 0 150 150"><circle r="${R}" cx="75" cy="75" fill="none" stroke="var(--track)" stroke-width="22" opacity="${tot?0:1}"/>${svg}<text class="ctr" x="75" y="77" text-anchor="middle">${cLabel}</text><text class="ctr2" x="75" y="93" text-anchor="middle">${cSub}</text></svg><div class="legend">${lg}</div>`}
const SC={'Hoàn thành':'var(--good)','Đang triển khai':'var(--c1)','Chưa bắt đầu':'var(--idle)','Trễ':'var(--crit)','Tạm dừng':'var(--c4)'};
donut('d1',Object.keys(SC).map(s=>({l:s,c:SC[s],v:T.filter(t=>t.status===s).length})),n,'đầu việc');
const owners=[...new Set(T.map(t=>t.owner.split(',')[0].trim()))];
const OC=['var(--c1)','var(--c2)','var(--c3)','var(--c5)','var(--c6)','var(--c4)'];
const oc={};owners.forEach((o,i)=>oc[o]=OC[i%OC.length]);
donut('d2',owners.map(o=>({l:o,c:oc[o],v:T.filter(t=>t.owner.split(',')[0].trim()===o).length})),owners.length,'người');
donut('d3',[{l:'Hoàn thành',c:'var(--good)',v:avg,t:f1(avg)+'%'},{l:'Còn lại',c:'var(--track)',v:100-avg,t:f1(100-avg)+'%'}],f1(avg)+'%','trung bình');
bind('.dn circle');
const SB={'Hoàn thành':'color-mix(in srgb,var(--good) 18%,transparent)','Đang triển khai':'color-mix(in srgb,var(--c1) 18%,transparent)','Chưa bắt đầu':'var(--track)','Trễ':'color-mix(in srgb,var(--crit) 18%,transparent)','Tạm dừng':'color-mix(in srgb,var(--c4) 22%,transparent)'};
const SI={'Hoàn thành':'var(--goodink)','Đang triển khai':'var(--ink)','Chưa bắt đầu':'var(--ink2)','Trễ':'var(--critink)','Tạm dừng':'var(--warnink)'};
const bc=t=>t.status==='Hoàn thành'?'var(--good)':isLate(t)?'var(--crit)':oc[t.owner.split(',')[0].trim()];
document.getElementById('list').innerHTML=T.map(t=>{const p=t.progress,d=Math.round((pd(t.deadline)-today)/864e5),o=t.owner.split(',')[0].trim();
 const dl=t.status==='Hoàn thành'?'Đã xong':(d<0?`Trễ ${-d} ngày`:d===0?'Hạn hôm nay':`Còn ${d} ngày`);
 const dc=t.status==='Hoàn thành'?['var(--goodink)','color-mix(in srgb,var(--good) 18%,transparent)']:d<0?['var(--critink)','color-mix(in srgb,var(--crit) 18%,transparent)']:d<=7?['var(--warnink)','color-mix(in srgb,var(--warn) 20%,transparent)']:['var(--ink2)','var(--track)'];
 return `<div class="task" data-t="Bắt đầu ${t.start} · Deadline ${t.deadline}"><div><div class="name">${t.name}</div>
 <div class="meta"><span class="chip"><i style="background:${oc[o]}"></i>${t.owner.replace(/,/g,' ·')}</span><span>Hạn ${t.deadline}</span><span class="badge" style="background:${dc[1]};color:${dc[0]}">${dl}</span><span class="badge" style="background:${SB[t.status]};color:${SI[t.status]}">${t.status}</span></div></div>
 <div class="prog"><div class="bar"><div style="width:${p||0}%;background:${bc(t)}"></div></div><span class="pct">${p==null?'–':p+'%'}</span></div><div class="out">${t.output}</div></div>`}).join('');
bind('.task');
document.querySelector('#tbl tbody').innerHTML=T.map(t=>`<tr><td>${t.name}</td><td>${t.owner}</td><td>${t.status}</td><td>${t.progress==null?'':t.progress}</td><td>${t.start}</td><td>${t.deadline}</td></tr>`).join('');
document.getElementById('tg').onclick=()=>{const t=document.getElementById('tbl'),l=document.getElementById('list'),on=t.style.display==='table';t.style.display=on?'none':'table';l.style.display=on?'block':'none';document.getElementById('tg').textContent=on?'Xem dạng bảng':'Xem dạng danh sách'};
}
const CFG={SHEET_CSV:"https://docs.google.com/spreadsheets/d/1k5snpTpM2oBhgFpBUCNR3eMuyyVfNMxFkv6vLf7oSn8/gviz/tq?tqx=out:csv&gid=0",POLL_MS:15000};
function csvParse(t){const rows=[];let r=[],c='',q=false;for(let i=0;i<t.length;i++){const ch=t[i];
 if(q){if(ch==='"'){if(t[i+1]==='"'){c+='"';i++}else q=false}else c+=ch}
 else if(ch==='"')q=true;else if(ch===','){r.push(c);c=''}
 else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&t[i+1]==='\n')i++;r.push(c);rows.push(r);r=[];c=''}else c+=ch}
 if(c||r.length){r.push(c);rows.push(r)}return rows}
function fromCSV(text){const rows=csvParse(text),h=rows.findIndex(r=>/(^|\s)STT$/.test((r[0]||'').trim())||/Tên đầu việc$/.test((r[1]||'').trim()));if(h<0)throw new Error('csv');
 const tasks=rows.slice(h+1).filter(r=>(r[1]||'').trim()&&!(r[1]||'').trim().startsWith('[')&&(r[0]||'').trim().toLowerCase()!=='x').map(r=>{const p=parseFloat((r[5]||'').replace('%','').replace(',','.'));
  return{name:r[1].trim(),owner:(r[2]||'').trim().replace(/\s*\n\s*/g,', '),status:(r[4]||'').trim(),progress:isNaN(p)?null:p,start:(r[6]||'').trim(),deadline:(r[7]||'').trim(),output:(r[8]||'').trim().replace(/\s*\n\s*/g,' · ')}});
 return{project:D.project,updated:new Date().toLocaleString('vi-VN'),tasks}}
async function fetchData(){
 if(CFG.SHEET_CSV){try{const u=CFG.SHEET_CSV+(CFG.SHEET_CSV.includes('?')?'&':'?')+'t='+Date.now();const r=await fetch(u,{cache:'no-store'});if(r.ok)return fromCSV(await r.text())}catch(e){}}
 const r=await fetch('data.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)throw new Error('data');return r.json()}
const KEY='sd_snapshot_v1';
const sig=d=>JSON.stringify(d.tasks);
function diff(a,b){const out=[],m=new Map(a.map(t=>[t.name,t]));
 b.forEach(t=>{const o=m.get(t.name);if(!o){out.push('Đầu việc mới: '+t.name);return}m.delete(t.name);
  if(o.progress!==t.progress)out.push(`${t.name}: tiến độ ${o.progress==null?'–':o.progress+'%'} → ${t.progress==null?'–':t.progress+'%'}`);
  if(o.status!==t.status)out.push(`${t.name}: trạng thái ${o.status} → ${t.status}`);
  if(o.deadline!==t.deadline)out.push(`${t.name}: deadline ${o.deadline} → ${t.deadline}`);
  if(o.owner!==t.owner||o.output!==t.output)out.push(`${t.name}: cập nhật thông tin`)});
 m.forEach(t=>out.push('Đã xóa: '+t.name));return out}
function popup(changes){const old=document.getElementById('upd');if(old)old.remove();
 const el=document.createElement('div');el.id='upd';el.className='ov';
 const esc=x=>x.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
 el.innerHTML=`<div class="pop" role="dialog" aria-live="polite"><h3>Có cập nhật mới</h3><p>${new Date().toLocaleString('vi-VN')}</p><ul>${changes.slice(0,8).map(c=>'<li>'+esc(c)+'</li>').join('')}${changes.length>8?'<li>… và '+(changes.length-8)+' thay đổi khác</li>':''}</ul><button id="updok">Đã xem</button></div>`;
 document.body.appendChild(el);document.getElementById('updok').onclick=()=>el.remove();el.onclick=e=>{if(e.target===el)el.remove()}}
async function check(){try{const nd=await fetchData();let old=null;try{old=JSON.parse(localStorage.getItem(KEY))}catch(e){}
 if(sig(nd)===sig(D)&&old&&sig(old)===sig(nd))return;
 const base=old||D,ch=diff(base.tasks,nd.tasks);
 const changed=sig(nd)!==sig(D);D=nd;if(changed)render();
 if(old&&ch.length)popup(ch);
 try{localStorage.setItem(KEY,JSON.stringify({tasks:nd.tasks}))}catch(e){}}catch(e){}}
document.getElementById('pdf').onclick=()=>{const t=document.title,d=new Date(),p=n=>String(n).padStart(2,'0');
 document.title='SDF-Tien-do-'+d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate());
 const back=()=>{document.title=t;window.removeEventListener('afterprint',back)};window.addEventListener('afterprint',back);
 setTimeout(()=>window.print(),50)};
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
render();check();setInterval(check,CFG.POLL_MS);document.addEventListener('visibilitychange',()=>{if(!document.hidden)check()});
</script></body></html>'''
open('index.html','w').write(html.replace('__DATA__',json.dumps(data,ensure_ascii=False)))
