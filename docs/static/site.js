{
const $=(q,r=document)=>r.querySelector(q),$$=(q,r=document)=>[...r.querySelectorAll(q)];
const L=window.T9LINKS||{},soon={forum:'Opening soon',coffee:'Coffee link coming soon',kit:'Download coming soon',pigeon:'Pigeon download coming soon',pigeonSource:'Source coming soon',sidekickSource:'Source coming soon'};
$$('[data-link]').forEach(a=>{const k=a.dataset.link;if(/^https:\/\//.test(L[k]||''))a.href=L[k]+(a.dataset.path||'');else{a.textContent=soon[k]||'Coming soon';a.classList.add('soon');a.setAttribute('aria-disabled','true')}});

/* The phone at the top: a small working phone. screen is home, all, app, ask or dial */
const phone=$('#phone');
if(phone){
  const apps=JSON.parse($('#papps').textContent),by=id=>apps.findIndex(a=>a.id===id),D=$('#disp'),hm=$('.hm',D),ls=$('.ls',D),scr=$('.scr',D),msg=$('.msg',D),vol=$('.vol',D),bar=$$('.bar3 span',D),tiles=$$('.t',hm),nm=$('#nowname'),ln=$('#nowline'),go=$('#nowgo');
  let screen='home',tile=4,row=0,app=0,pic=0,from='home',num='',sound=false,level=4,volT,ac;
  ls.innerHTML=apps.map((a,i)=>`<span class="r" data-app="${i}">${a.pics.length?`<img src="img/icon-${a.id}.${a.id==='pigeon'?'svg':'png'}" alt="">`:''}<b>${a.name}</b></span>`).join('');
  const rows=$$('.r',ls),allHref=go.getAttribute('href'),leave=()=>{location.href=go.getAttribute('href')};
  const say=(a,b,l,h)=>{nm.textContent=a;ln.textContent=b;go.textContent=l;go.setAttribute('href',h)};
  const about=i=>{const a=apps[i];say(a.name,a.line,a.id==='install'?'Show me how':'More about '+a.name,a.href)};
  const draw=()=>{
    hm.hidden=screen!=='home';ls.hidden=screen!=='all';scr.hidden=screen!=='app';msg.hidden=screen!=='ask'&&screen!=='dial';D.dataset.s=screen;
    const b={home:['Notifs','Open','All Apps'],all:['Home','Open','Back'],app:['‹','About','›'],ask:['Home','Yes','Back'],dial:['Home','Call','Delete']}[screen];bar.forEach((x,i)=>x.textContent=b[i]);
    if(screen==='home'){tiles.forEach((x,i)=>x.classList.toggle('lit',i===tile));about(tile)}
    if(screen==='all'){rows.forEach((x,i)=>x.classList.toggle('lit',i===row));const r=rows[row];ls.scrollTop=r.offsetTop-ls.clientHeight/2+r.offsetHeight/2;about(row)}
    if(screen==='app'){const p=apps[app].pics;scr.src='img/'+p[pic][0]+'.webp';scr.alt=apps[app].name+': '+p[pic][1];about(app);nm.textContent=apps[app].name+(p.length>1?` · ${pic+1} of ${p.length}`:'');ln.textContent=p[pic][1]+'. '+apps[app].line;const n=p[(pic+1)%p.length];new Image().src='img/'+n[0]+'.webp'}
    if(screen==='ask'){msg.innerHTML='<b>Upgrade this phone?</b><span>It takes one button and a USB cable. Press OK and we’ll show you how.</span>';about(by('install'))}
    if(screen==='dial'){msg.innerHTML='<b></b>';msg.firstChild.textContent=num;say('The number keys dial','Just like on the real phone. Use the arrows and OK to open the apps.','See all the apps',allHref)}
  };
  const open=(i,p=0)=>{from=screen==='all'?'all':'home';if(!apps[i].pics.length){screen='ask'}else{app=i;pic=p;screen='app'}draw()};
  const home=()=>{screen='home';draw()},turn=d=>{const n=apps[app].pics.length;pic=(pic+d+n)%n;draw()};
  const back=()=>{if(screen==='dial'){num=num.slice(0,-1);if(num)return draw()}screen==='app'||screen==='ask'?(screen=from,draw()):home()};
  const ok=()=>screen==='home'?open(tile):screen==='all'?open(row):screen==='dial'?note('No calls from here'):leave();
  /* Real phone tones, only after the speaker key is pressed */
  const F={1:[697,1209],2:[697,1336],3:[697,1477],4:[770,1209],5:[770,1336],6:[770,1477],7:[852,1209],8:[852,1336],9:[852,1477],'*':[941,1209],0:[941,1336],'#':[941,1477]};
  const tone=k=>{if(!sound||!level)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();ac.resume();const g=ac.createGain(),t=ac.currentTime;g.gain.setValueAtTime(level*.012,t);g.gain.exponentialRampToValueAtTime(.0001,t+.13);g.connect(ac.destination);(F[k]||[1000]).forEach(f=>{const o=ac.createOscillator();o.frequency.value=f;o.connect(g);o.start(t);o.stop(t+.14)})}catch(e){}};
  const note=x=>{vol.textContent=x;vol.hidden=false;clearTimeout(volT);volT=setTimeout(()=>vol.hidden=true,1300)};
  const act={left:()=>screen==='home'?open(0,1):screen==='app'?turn(-1):home(),mid:ok,ok,right:()=>{if(screen==='home'){screen='all';row=tile;draw()}else screen==='app'?turn(1):back()},back,end:home,
    call:()=>screen==='dial'?ok():open(by('install')),ptt:()=>open(by('sidekick')),spk:()=>{sound=!sound;note(sound?'Key sounds on':'Key sounds off')},volup:()=>{level=Math.min(7,level+1);note('Volume '+level+' of 7')},sos:()=>note('No emergency here'),voldn:()=>{level=Math.max(0,level-1);note('Volume '+level+' of 7')},
    up:()=>move(0,-1),down:()=>move(0,1),lt:()=>move(-1,0),rt:()=>move(1,0)};
  const move=(x,y)=>{if(screen==='home')tile=(Math.floor(tile/3)+y+3)%3*3+(tile%3+x+3)%3;else if(screen==='all')row=(row+(y||x)+apps.length)%apps.length;else if(screen==='app')return turn(x||y);draw()};
  const press=k=>{if(act[k])act[k]();else{num=((screen==='dial'?num:'')+k).slice(0,12);screen='dial';draw()}tone(k)};
  const btn=k=>$$('button',phone).find(b=>b.dataset.act===k),flash=b=>{b.classList.add('dn');setTimeout(()=>b.classList.remove('dn'),140)};
  /* Keep screen and keys in view together on small screens */
  const see=()=>{const r=phone.getBoundingClientRect();if(r.height<=innerHeight+4&&(r.top<-4||r.bottom>innerHeight+4))scrollBy({top:(r.top+r.bottom-innerHeight)/2,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
  $$('button',phone).forEach(b=>b.addEventListener('click',e=>{flash(b);if(navigator.vibrate&&e.detail)try{navigator.vibrate(12)}catch(x){}press(b.dataset.act);if(e.detail){phone.focus({preventScroll:true});see()}}));
  D.addEventListener('click',e=>{const x=e.target.closest('[data-app]'),s=bar.indexOf(e.target);if(s>=0)press(['left','mid','right'][s]);else if(x)open(+x.dataset.app);else if(screen==='app')turn(1);phone.focus({preventScroll:true});see()});
  const K={ArrowUp:'up',ArrowDown:'down',ArrowLeft:'lt',ArrowRight:'rt',Backspace:'back',Escape:'back',Enter:'ok'};
  addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input,textarea')||!phone.offsetParent)return;const inside=phone.contains(e.target),k=inside?/^[0-9*#]$/.test(e.key)?e.key:K[e.key]:0;if(!k||(k==='ok'&&e.target!==phone))return;e.preventDefault();phone.focus({preventScroll:true});flash(btn(k));press(k)});
  const tick=()=>{const d=new Date();$('#pclock').textContent=(d.getHours()%12||12)+':'+String(d.getMinutes()).padStart(2,'0');$('#pdate').textContent=d.toLocaleDateString('en-CA',{weekday:'long',month:'long',day:'numeric'})};tick();setInterval(tick,15000);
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

/* Moving pictures: they play while they can be seen, unless the visitor has asked for less motion or less data */
const films=$$('.film');
if(films.length){
  const b=$('.pausefilm'),still=matchMedia('(prefers-reduced-motion:reduce)'),seen=new Set();let on=!still.matches&&!(navigator.connection&&navigator.connection.saveData);
  const act=()=>{b.textContent=on?'Pause':'Play';b.setAttribute('aria-label',on?'Pause the moving pictures':'Play the moving pictures');films.forEach(v=>{if(on&&seen.has(v)){if(!v.dataset.ready){v.dataset.ready=1;$$('source',v).forEach(s=>s.src=s.dataset.src);v.load()}const p=v.play();p&&p.catch(()=>{})}else v.pause()})};
  films.forEach(v=>v.addEventListener('playing',()=>v.classList.add('on')));
  const io=new IntersectionObserver(l=>{l.forEach(e=>e.isIntersecting?seen.add(e.target):seen.delete(e.target));act()},{threshold:.2});films.forEach(v=>io.observe(v));
  b.hidden=false;act();b.onclick=()=>{on=!on;act()};still.addEventListener('change',()=>{on=!still.matches;act()});
}

/* Private preview only: all pages live in one document */
if(document.body.hasAttribute('data-preview')){
  const views=$$('.view'),go=()=>{const id=location.hash.slice(1)||'home',v=views.find(x=>x.dataset.view===id);if(!v)return;views.forEach(x=>x.hidden=x!==v);const f=$('iframe',v);if(f&&!f.src)f.src=f.dataset.src;
    const nav={launchpad:id,apps:id,install:id,support:id}[id]||(['home','about','privacy','why-xp3','forum','keypad'].includes(id)?'':'apps');
    $$('.bar nav a').forEach(a=>a.getAttribute('href')==='#'+nav?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));scrollTo(0,0)};
  addEventListener('hashchange',go);go();
}
}
