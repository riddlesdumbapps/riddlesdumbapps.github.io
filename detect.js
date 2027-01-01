/* Sends a Sonim XP3+ to the keypad version. ?full=1 or ?keypad=1 overrides and is remembered. */
(function(){try{var q=location.search,s=null;try{s=localStorage}catch(e){}
if(/[?&]full=1/.test(q)){s&&s.setItem('t9view','full');return}
var v=s&&s.getItem('t9view');if(v==='full')return;
var id=location.pathname.split('/').pop().replace('.html',''),h={install:'get',get:'get',support:'coffee',index:'home',apps:'home',about:'home','':'home'};
function go(){location.replace('t9/#'+(h[id]||id))}
var n=navigator,u=n.userAgent,m=/\bX320\b|XP3900|XP3 ?plus/i;
if(m.test(u))return go();
/* Any other small Android phone with no touch screen */
if(/Android/.test(u)&&n.maxTouchPoints===0&&Math.min(screen.width,screen.height)<=480)return go();
/* Newer browsers hide the model in the line above but tell when asked */
if(/Android/.test(u)&&n.userAgentData&&n.userAgentData.getHighEntropyValues)n.userAgentData.getHighEntropyValues(['model']).then(function(d){if(m.test(d.model||''))go()}).catch(function(){})
}catch(e){}})()
