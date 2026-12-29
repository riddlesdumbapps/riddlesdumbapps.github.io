{
const $=(q,r=document)=>r.querySelector(q),$$=(q,r=document)=>[...r.querySelectorAll(q)];
const L=window.T9LINKS||{},soon={coffee:'Coffee link coming soon',kit:'Download coming soon',pigeon:'Pigeon download coming soon',pigeonSource:'Source coming soon',sidekickSource:'Source coming soon'};
$$('[data-link]').forEach(a=>{const k=a.dataset.link;if(/^https:\/\//.test(L[k]||''))a.href=L[k];else{a.textContent=soon[k]||'Coming soon';a.classList.add('soon');a.setAttribute('aria-disabled','true')}});

/* The phone at the top: every key shows its app */
const phone=$('#phone');
if(phone){
  const scr=$('.glass .scr',phone),nm=$('#nowname'),ln=$('#nowline');let cur=null;
  const show=k=>{if(k===cur)return;cur&&cur.classList.remove('on');cur=k;k.classList.add('on');scr.src='img/'+k.dataset.shot+'.webp';scr.alt=k.dataset.name+' on a flip phone';nm.textContent=k.dataset.name;ln.textContent=k.dataset.line};
  $$('.k',phone).forEach(k=>{k.addEventListener('pointerenter',e=>e.pointerType!=='touch'&&show(k));k.addEventListener('focus',()=>show(k));
    /* On a touch screen the first tap shows the app, the second opens it */
    let first=false;k.addEventListener('pointerdown',e=>{first=e.pointerType==='touch'&&cur!==k});k.addEventListener('click',e=>{if(first){e.preventDefault();first=false;show(k)}})});
  addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input,textarea')||!phone.offsetParent)return;const k=$$('.k',phone).find(x=>x.dataset.k===e.key);if(k){e.preventDefault();k.focus({preventScroll:true});show(k)}});
}

/* Launchpad page: the page wears the look */
const lp=$('#lp');
if(lp){
  const scr=$('#lpstage .scr'),line=$('#lookline'),press=(bs,b)=>bs.forEach(x=>x.setAttribute('aria-pressed',x===b));
  const looks=$$('[data-look]',lp).filter(b=>b.tagName==='BUTTON'),papers=$$('[data-paper]',lp);
  const paper=b=>{press(papers,b);lp.style.setProperty('--paper',`url("${new URL('img/paper-'+b.dataset.paper+'.webp',location.href)}")`);lp.dataset.paper=b.dataset.paper;scr.src='img/'+b.dataset.shot+'.webp'};
  const look=b=>{press(looks,b);lp.dataset.look=b.dataset.look;line.textContent=b.dataset.line;const p=papers.find(x=>x.getAttribute('aria-pressed')==='true');scr.src='img/'+(b.dataset.look==='modern'?p.dataset.shot:b.dataset.shot)+'.webp'};
  looks.forEach(b=>b.addEventListener('click',()=>look(b)));
  papers.forEach(b=>b.addEventListener('click',()=>{if(lp.dataset.look!=='modern')look(looks[0]);paper(b)}));
  paper(papers.find(b=>b.dataset.paper==='aurora'));
}

/* Windows, Mac or Ubuntu steps */
const os=$('#os');
if(os){
  const pick=o=>{$$('button',os).forEach(b=>b.setAttribute('aria-pressed',b.dataset.os===o));$$('ol',os).forEach(l=>l.hidden=l.dataset.os!==o)};
  $$('button',os).forEach(b=>b.addEventListener('click',()=>pick(b.dataset.os)));
  const u=navigator.userAgent;pick(/Mac/.test(u)&&!/iPhone|iPad/.test(u)?'mac':/Linux|X11/.test(u)&&!/Android/.test(u)?'lin':'win');
}

/* Private preview only: all pages live in one document */
if(document.body.hasAttribute('data-preview')){
  const views=$$('.view'),go=()=>{const id=location.hash.slice(1)||'home',v=views.find(x=>x.dataset.view===id);if(!v)return;views.forEach(x=>x.hidden=x!==v);const f=$('iframe',v);if(f&&!f.src)f.src=f.dataset.src;
    const nav={launchpad:id,apps:id,install:id,support:id}[id]||(['home','about','keypad'].includes(id)?'':'apps');
    $$('.bar nav a').forEach(a=>a.getAttribute('href')==='#'+nav?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));scrollTo(0,0)};
  addEventListener('hashchange',go);go();
}
}
