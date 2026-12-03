// 案5の動き（検索・選択・見せる画面・SOS）。各案は window.V で描画関数だけ差し替える
const H=window.HELP,$=s=>document.querySelector(s),V=window.V||{};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const IMG=k=>`../img/${k}.webp`;
const pic=(k,cls='')=>`<img class="il ${cls}" src="${IMG(k)}" alt="" loading="lazy" decoding="async">`;
const sel=new Set();let q='';
const CK='<svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg>';
const hit=s=>{const t=q.trim().toLowerCase();return t&&[s.en,s.ja,s.id,...s.meds.map(m=>m.ja)].some(x=>x.toLowerCase().includes(t))};

const D={
  chip:(s,on,dim)=>`<li><button class="chip${dim?' dim':''}" data-chip="${s.id}" aria-pressed="${on}">${CK}${esc(s.en)} <span class="ja">${esc(s.ja)}</span></button></li>`,
  med:m=>`<li><span class="med-ja">${esc(m.ja)}</span><span class="med-en">${esc(m.what)}<small>${esc(m.ing)}</small></span></li>`,
  sym:(s,on)=>`<article class="sym" id="s-${s.id}">
    <div class="sym-h"><h2>${esc(s.en)}<span class="ja">${esc(s.ja)}</span></h2><button class="sel" data-sel="${s.id}">${on?'Selected':'Add to list'}</button></div>
    <ul class="meds">${s.meds.map(R.med).join('')}</ul>
    <p class="see"><b>See a doctor if</b>${esc(s.see)}</p></article>`,
  empty:()=>`<p class="hint">${q.trim()?'No match. Try “fever”, “throat” or 熱.':'Nothing selected yet. Tap a symptom above.'}</p>`,
  card:(ss,meds)=>`<div class="show-top"><p class="lab">Show this to the pharmacist</p><button class="close" id="x">Close</button></div>
  <div style="margin-top:16px">${ss.map(s=>`<p class="say">${esc(s.say.ja)}</p><p class="say-ro">${esc(s.say.ro)}</p>`).join('')}</div>
  <p class="ask">${esc(H.ask.ja)}</p><p class="say-ro">${esc(H.ask.ro)}</p>
  <p class="lab" style="margin-top:20px;color:var(--sub)">I was thinking of</p>
  <ul class="mlist">${meds.map(m=>`<li><div class="med-ja">${esc(m.ja)}</div></li>`).join('')}</ul>
  <p class="disc" style="margin-top:18px">${esc(H.disclaimer)}</p>`,
  ph:p=>`<div class="ph"><div class="en">${esc(p.en)}</div><div class="jp">${esc(p.ja)}</div><div class="ro">${esc(p.ro)}</div></div>`,
  tier:(k,t,a)=>`<div class="tier t-${k}"><h3>${t}</h3><ul>${a.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`,
  ct:c=>`<a class="ct${c.sos?' red':''}" href="tel:${esc(c.tel)}"><span class="n">${esc(c.n)}</span><span class="e">${esc(c.en)}</span><span class="s">${esc(c.sub)}</span></a>`,
  after:()=>{}
};
const R=Object.assign({},D,V);

function chips(){$('#chips').innerHTML=H.symptoms.map(s=>R.chip(s,sel.has(s.id),q.trim()&&!hit(s)&&!sel.has(s.id))).join('')}
function results(){
  const list=H.symptoms.filter(s=>sel.has(s.id)||hit(s));
  $('#res').innerHTML=list.length?list.map(s=>R.sym(s,sel.has(s.id))).join('')+`<p class="disc res-disc">${esc(H.disclaimer)}</p>`:R.empty();
}
function bar(){const n=sel.size,b=$('#go');b.querySelector('.t')?b.querySelector('.t').textContent=`Show to pharmacist (${n})`:b.textContent=`Show to pharmacist (${n})`;b.setAttribute('aria-disabled',n?'false':'true')}
function render(){chips();results();bar();R.after(sel)}
function toggle(id){sel.has(id)?sel.delete(id):sel.add(id);render()}
function card(){
  const ss=H.symptoms.filter(s=>sel.has(s.id)),seen=new Set(),meds=[];
  ss.forEach(s=>s.meds.forEach(m=>{if(!seen.has(m.ja)){seen.add(m.ja);meds.push(m)}}));
  $('#sc').innerHTML=R.card(ss,meds);
  $('#show').classList.add('open');$('#show').scrollTop=0;document.body.style.overflow='hidden';R.after(sel,true);
}
function closeCard(){$('#show').classList.remove('open');document.body.style.overflow='';R.after(sel)}

document.addEventListener('click',e=>{
  const c=e.target.closest('[data-chip]');if(c)return toggle(c.dataset.chip);
  const s=e.target.closest('[data-sel]');if(s)return toggle(s.dataset.sel);
  if(e.target.closest('#go')){if(sel.size)card();return}
  if(e.target.closest('#x'))return closeCard();
  if(e.target.closest('[data-sos]'))$('#emergency').scrollIntoView({behavior:'smooth',block:'start'});
});
$('#q').addEventListener('input',e=>{q=e.target.value;chips();results()});
$('#ph').innerHTML=H.phrases.map(R.ph).join('');
$('#tiers').innerHTML=[['wait','Wait and rest',H.wait],['clinic','See a doctor',H.clinic],['sos','Call 119',H.sos]].map(([k,t,a])=>R.tier(k,t,a)).join('');
$('#ct').innerHTML=H.contacts.map(R.ct).join('');
$('#d0').textContent=H.disclaimer;
render();
