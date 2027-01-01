/* Number keys open apps; arrows move the highlight. Works as plain links if this never runs. */
(function(){
var L=window.T9LINKS||{},d=document;
d.querySelectorAll('[data-link]').forEach(function(a){var u=L[a.dataset.link]||'';if(/^https:\/\//.test(u))a.href=u+(a.dataset.path||'');else{a.textContent=a.dataset.link==='forum'?a.textContent+' (opening soon)':'Coffee link coming soon';a.className='soon'}});
var h=location.host;if(h&&!/claude/.test(h))d.getElementById('addr').textContent=h+location.pathname.replace(/t9\/(index\.html)?$/,'').replace(/\/$/,'')+'/get';
if(/[?&]keypad=1/.test(location.search))try{localStorage.removeItem('t9view')}catch(e){}
function view(){var v=location.hash.length>1&&d.getElementById(location.hash.slice(1));return v||d.getElementById('home')}
function links(){return [].slice.call(view().querySelectorAll('a[href]'))}
var last={};
function enter(){var v=view(),l=links(),i=last[v.id]||0;scrollTo(0,0);if(v.id==='home'&&l[i]){l[i].focus({preventScroll:i===0});}else if(d.activeElement)d.activeElement.blur()}
addEventListener('hashchange',enter);enter();
d.addEventListener('focusin',function(e){var i=links().indexOf(e.target);if(i>=0)last[view().id]=i});
addEventListener('keydown',function(e){
  if(e.ctrlKey||e.altKey||e.metaKey)return;
  var a=/^[0-9*#]$/.test(e.key)&&d.querySelector('#home a[data-k="'+e.key+'"]');
  if(a){e.preventDefault();location.hash=a.getAttribute('href');return}
  var n=e.key==='ArrowDown'?1:e.key==='ArrowUp'?-1:0;if(!n)return;
  e.preventDefault();
  /* Go to the next link if it is on screen or nearly; otherwise scroll so nothing is skipped */
  var l=links(),H=innerHeight,i=l.indexOf(d.activeElement),r=i>=0&&l[i].getBoundingClientRect();
  if(r&&(r.bottom<0||r.top>H))i=-1;
  var t=i>=0?l[i+n]:(n>0?l:l.slice().reverse()).find(function(x){var b=x.getBoundingClientRect();return n>0?b.top>=0:b.bottom<=H});
  if(t){var b=t.getBoundingClientRect();if(n>0?b.top<H+40:b.bottom>-40){t.focus({preventScroll:true});t.scrollIntoView({block:'nearest'});return}}
  scrollBy(0,n*H*.45);
});
})();
