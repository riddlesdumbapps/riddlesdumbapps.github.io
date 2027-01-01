#!/usr/bin/env python3
"""Builds the T9Tools website into docs/ (the real site) and preview/ (one private page).
Needs Python 3 and Pillow. Words are in content.py, links are in static/config.js."""
import hashlib,html,json,os,re,shutil,sys
from PIL import Image
from content import APPS,BETA
import whyphone
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
E=lambda s:html.escape(s,quote=True)
BY={a['id']:a for a in APPS+BETA}
LETTERS={'1':'','2':'ABC','3':'DEF','4':'GHI','5':'JKL','6':'MNO','7':'PQRS','8':'TUV','9':'WXYZ','*':'','0':'+','#':''}
KEYNAME={'*':'star','#':'pound'}
SZ={}
# Recordings of the real app, laid over the picture they start and end on. static/site.js plays them; the picture stays if it can't.
FILMS={'tapedeck-mid0':'flow','tapedeck-hifi-shelf':'flow-hifi','tapedeck-day-shelf':'flow-day','tapedeck-mixes':'mixtape'};FILMING=False
def film(n): return f'<video class="film" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" width="480" height="854"><source data-src="img/{FILMS[n]}.mp4" type="video/mp4"><source data-src="img/{FILMS[n]}.webm" type="video/webm"></video>' if n in FILMS else ''
def shot(n,alt,cls='',lazy=True):
    w,h=SZ[n];return f'<img class="{cls}" src="img/{n}.webp" width="{w}" height="{h}" alt="{E(alt)}"{" loading=lazy" if lazy else ""} decoding="async">'+(film(n) if FILMING else "")
def icon(a,s=56):
    e='svg' if a['id']=='pigeon' else 'png';return f'<img class="ic" src="img/icon-{a["id"]}.{e}" width="{s}" height="{s}" alt="">'
def lid(n,alt,cls='',lazy=True): return f'<span class="lid {cls}"><span class="top"><span class="face"><i class="ear"></i><em aria-hidden="true">T9Tools</em></span><span class="glass">{shot(n,alt,"scr",lazy)}</span></span><i class="neck"></i></span>'
def fig(n,cap): return f'<figure>{lid(n,cap)}<figcaption>{E(cap)}</figcaption></figure>'
def keypad(live):
    """The keypad half and the side keys: real buttons on the home page, a plain drawing elsewhere."""
    def key(act,label,inner='',cls=''): return f'<button type="button" class="key {cls}" data-act="{act}" aria-label="{E(label)}">{inner}</button>' if live else f'<span class="key {cls}">{inner}</span>'
    def svg(d): return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
    HANG='M12 9c-1.6 0-3.15.25-4.6.72v3.1c0 .39-.23.74-.56.9-.98.49-1.87 1.12-2.66 1.85-.18.18-.43.28-.7.28-.28 0-.53-.11-.71-.29L.29 13.08a.99.99 0 0 1 0-1.41C3.34 8.78 7.46 7 12 7s8.66 1.78 11.71 4.67a.99.99 0 0 1 0 1.41l-2.48 2.48c-.18.18-.43.29-.71.29-.27 0-.52-.11-.7-.28a11.3 11.3 0 0 0-2.67-1.85.99.99 0 0 1-.56-.9v-3.1C15.15 9.25 13.6 9 12 9z'
    SUB={'1':svg('M18.5 6a5.5 5.5 0 0 0-4.4 8.8H9.9A5.5 5.5 0 1 0 5.5 17h13a5.5 5.5 0 0 0 0-11zm-13 9a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7zm13 0a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z'),'*':svg('M18 9h-1V7A5 5 0 0 0 7 7v2H6a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V10a1 1 0 0 0-1-1zM9 7a3 3 0 0 1 6 0v2H9z'),'#':svg('M12 3 4 12h4v7h8v-7h4zm0 3 3.6 4H14v7h-4v-7H8.4z')}
    keys=''
    for k in '123456789*0#':
        nm=next((x['name'] for x in APPS if x['key']==k),'Get T9Tools')
        keys+=key(k,f'Key {KEYNAME.get(k,k)}: {nm}',f'<b>{k}</b>{SUB.get(k) or f'<small>{LETTERS[k]}</small>'}','k')
    return f'''<div class="edge">{key("ptt","Push-to-talk key: Sidekick","","ptt")}{key("volup","Volume up","","vu")}{key("voldn","Volume down","","vd")}{key("sos","Emergency key","","sos")}</div>''',f'''<div class="base"><div class="well"><div class="ctl"><div class="sks">{key("left","Left softkey","<i></i>","sk s1")}{key("mid","Middle softkey","<i></i>","sk s2")}{key("right","Right softkey","<i></i>","sk s3")}</div>
{key("spk","Speaker key: key sounds on or off",svg("M3 9v6h4l5 5V4L7 9zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"),"fn spk")}{key("call","Call key: get T9Tools",svg(HANG),"fn call")}
<div class="pad">{key("up","Up","","au")}{key("lt","Left","","al")}{key("ok","OK","OK","ok")}{key("rt","Right","","ar")}{key("down","Down","","ad")}</div>
{key("back","Back key",svg("M9 5v4h6a5 5 0 0 1 0 10H8v-2.4h7a2.6 2.6 0 0 0 0-5.2H9v4L3 10.2z"),"fn back")}{key("end","End key: back to the home screen",svg(HANG),"fn end")}</div><div class="keys">{keys}</div></div><i class="grille"></i></div>'''
def still(n,alt,cls=''):
    edge,base=keypad(False)
    return f'<div class="phone still {cls}">{edge}<span class="top"><span class="face"><i class="ear"></i><em aria-hidden="true">T9Tools</em></span><span class="glass">{shot(n,alt,"scr",False)}</span></span><div class="neck"></div>{base}</div>'.replace('<div class="base"','<div aria-hidden="true" class="base"')
LOOKPICS=[('launchpad-aurora','The Modern look'),('launchpad-notes','Notifications'),('launchpad-minimal','The Minimal look'),('launchpad-nostalgic','The Nostalgic look'),('launchpad-oldpc','The Old PC look')]
def phone():
    """The phone at the top of the home page. Every key works: static/site.js holds what they do."""
    data=[dict(k=a['key'],id=a['id'],name=a['name'],line=a['line'],href='{p:%s}'%a['id'],pics=LOOKPICS if a['id']=='launchpad' else a['screens']) for a in APPS]
    data.append(dict(k='#',id='install',name='Get T9Tools',line='One button and a USB cable. No computer needed.',href='{p:install}',pics=[]))
    tiles=''.join(f'<span class="t{" lit" if a["key"]=="5" else ""}" data-app="{i}">{icon(a,56)}<b>{E(a["name"].replace("Nutrition Buddy","Nutrition").replace("Dumb Mining","Mining"))}</b></span>' for i,a in enumerate(APPS[:9]))
    edge,base=keypad(True)
    return f'''<div class="phone" id="phone" tabindex="-1" role="group" aria-label="A flip phone you can try. Every key works.">
{edge}
<div class="top"><div class="face"><i class="ear"></i><em>T9Tools</em></div><div class="glass"><div class="disp" id="disp"><div class="hm" style="background-image:url(img/paper-aurora.webp)"><div class="pane clk"><p><i class="sig"></i>5G<i class="bat"></i></p><b id="pclock">7:35</b><span id="pdate">Sunday, December 27</span></div><div class="pane tiles">{tiles}</div></div><div class="ls" hidden></div><img class="scr" hidden alt="" width="480" height="854"><div class="msg" hidden></div><div class="vol" hidden></div><div class="bar3"><span>Notifs</span><span class="mid">Open</span><span>All Apps</span></div></div></div></div>
<div class="neck"></div>
{base}
<script type="application/json" id="papps">{json.dumps(data,ensure_ascii=False).replace("</","<\\/")}</script></div>'''
def cta(label='Start the upgrade'): return f'<a class="btn" href="{{p:install}}">{label}</a>'
def nextapps(a):
    i=APPS.index(a) if a in APPS else -1;r=[APPS[(i+j)%len(APPS)] for j in (1,2,3)]
    return '<nav class="more" aria-label="More apps">'+''.join(f'<a href="{{p:{b["id"]}}}">{icon(b,44)}<span><b>{b["name"]}</b>{E(b["line"])}</span></a>' for b in r)+'</nav>'

def home():
    grid=''
    for k in '123456789*0#':
        a=next((x for x in APPS if x['key']==k),None)
        if a: grid+=f'<a class="cap" href="{{p:{a["id"]}}}"><i>{k}</i>{icon(a,60)}<b>{a["name"]}</b><span>{E(a["line"])}</span></a>'
        else: grid+='<a class="cap go" href="{p:install}"><i>#</i><b>Get T9Tools</b><span>One button on this site puts it on your phone.</span></a>'
    return f'''<section class="hero"><div class="in"><div class="say"><h1>Upgrade your Sonim XP3+ 5G with T9Tools</h1>
<p class="lead">A new home screen and ten apps made for real buttons. They’re free, with no ads, and fully optimized to take advantage of every key.</p>
<p class="act">{cta()}<a class="btn line" href="{{p:launchpad}}">Meet Launchpad</a></p>
</div>{phone()}<div class="now"><div aria-live="polite"><b id="nowname">Go on, press the buttons</b><span id="nowline">Every key on this phone works. Number keys open the apps, and the arrows move around.</span></div><p class="act"><a class="btn line" id="nowgo" href="{{p:apps}}">See all the apps</a></p></div></div></section>
<section class="lpband"><div class="in"><div><h2>Make the home screen yours</h2><p>Launchpad is the only third-party launcher designed for the Sonim XP3+ 5G. It replaces the home screen with nine big tiles, softkeys you choose, and a quick launch on every number key.</p><p class="act"><a class="btn sun" href="{{p:launchpad}}">See Launchpad</a></p></div>
<div class="fan">{lid("launchpad-nostalgic","The Nostalgic look")}{lid("launchpad-minimal","The Minimal look")}{lid("launchpad-misty","The Modern look with the Misty ridges wallpaper")}{lid("launchpad-oldpc","The Old PC look")}{lid("launchpad-dark","The Dark look")}</div></div></section>
<section class="keysec"><div class="in"><h2>One key for every app</h2><p class="lead">Take them all, or only the ones you want.</p><div class="caps">{grid}</div></div></section>
<section class="why"><div class="in"><h2>Why people with buttons like it</h2><div class="rows">
<div><h3>Everything answers to the keypad</h3><p>Arrows, OK, Back, numbers and softkeys reach every feature. The choice you’re on is always lit up, so you never lose your place.</p></div>
<div><h3>Text you can read at arm’s length</h3><p>Screens are drawn for the phone’s own 480 by 854 display. Launchpad’s app list comes in four sizes.</p></div>
<div><h3>Private by design</h3><p>Your lists, meals, weight and spending are saved on your phone, not uploaded to a cloud. There’s no T9Tools account, no ads and no tracking. Sidekick’s questions and optional meal photos do go online, and the apps tell you before you start. <a href="{{p:privacy}}">See what each app can use</a></p></div>
<div><h3>You can change your mind</h3><p>Nothing on the phone is erased. Your old home screen is still there, one setting away.</p></div>
</div><div class="strip large" style="--n:3">{fig("pocketbook-report","Pocketbook")}{fig("sidekick-answer","Sidekick")}{fig("tapedeck-hifi-side","Tapedeck")}{fig("to-do-list","To-Do")}{fig("weigh-in-main","Weigh-In")}{fig("dumb-snake-play","Dumb Snake")}</div></div></section>
<section class="steps"><div class="in"><h2>The upgrade takes one button and a USB cable</h2><ol><li><b>Turn on USB debugging</b><span>It’s a switch in the phone’s settings. We show you where.</span></li><li><b>Plug in and press Install</b><span>Use Chrome on an Android phone or tablet, or on a computer.</span></li><li><b>Choose your apps</b><span>T9Tools opens on the phone and installs them from there.</span></li></ol><p class="act">{cta("Show me each step")}</p></div></section>'''

THEMES=[('modern','Modern','launchpad-aurora','Colours taken from your wallpaper, with frosted glass behind the icons.'),('minimal','Minimal','launchpad-minimal','Black on white. Nothing else.'),('dark','Dark','launchpad-dark','White on black, easy on the eyes at night.'),('nostalgic','Nostalgic','launchpad-nostalgic','The green screen you had in 2001, blocky letters and all.'),('oldpc','Old PC','launchpad-oldpc','Blue skies, green hills and folders that open like windows.')]
PAPERS=[('ridge','Misty ridges','misty'),('dunes','Dunes','desert'),('aurora','Aurora','aurora'),('moonlight','Moonlight','moon'),('silk','Silk','silk'),('pines','Pines','pines'),('paper','Paper waves','waves'),('nebula','Nebula','nebula'),('citrus','Citrus','amber'),('eclipse','Eclipse','eclipse')]
def launchpad():
    tabs=''.join(f'<button type="button" data-look="{i}" data-shot="{s}" data-line="{E(l)}" aria-pressed="{"true" if i=="modern" else "false"}">{n}</button>' for i,n,s,l in THEMES)
    pp=''.join(f'<button type="button" data-paper="{f}" data-shot="launchpad-{s}" aria-pressed="{"true" if f=="aurora" else "false"}"><img src="img/paper-{f}-s.webp" width="150" height="267" alt="" loading="lazy"><span>{n}</span></button>' for f,n,s in PAPERS)
    def row(n,alt,h,t): return f'<div class="lprow">{lid(n,alt)}<div><h3>{h}</h3><p>{t}</p></div></div>'
    keys=[('Arrows','Move around'),('OK','Open what’s lit up'),('Hold OK','Change, move or remove a tile'),('Left softkey','Notifications, or anything you choose'),('Right softkey','All Apps, or anything you choose'),('Hold 1 to 9','Quick launch'),('Tap a number','Start dialling, and find people by name'),('The PTT button','Finally working as it was designed to. Hold it to ask Sidekick, your personal question and answer assistant, or to launch an app of your choice.')]
    return f'''<div class="lp" id="lp" data-look="modern"><section class="lphero"><div class="in"><div><h1>Launchpad</h1><p class="lead">The only third-party launcher designed for the Sonim XP3+ 5G.</p>
<p>Pick a look. The whole page changes with it, the way your phone will.</p><div class="looks" role="group" aria-label="Looks">{tabs}</div><p class="lookline" id="lookline" aria-live="polite">{E(THEMES[0][3])}</p><p class="act">{cta("Put it on my phone")}</p></div><div class="stage" id="lpstage">{lid("launchpad-aurora","Launchpad’s home screen","front",False)}</div></div></section>
<section class="papers" id="papers"><div class="in"><h2>Ten wallpapers are built in</h2><p>Try one here. You can also use a picture of your own.</p><div class="pp">{pp}</div></div></section>
<section class="lpfeat"><div class="in"><h2>What it does all day</h2>
{row("launchpad-plain","Home screen with nine tiles","Nine tiles, all yours","Each spot holds an app, a folder, a person to call or an action such as the flashlight. Messages starts in the middle because that’s where you go most.")}
{row("launchpad-notes","Notifications page","Notifications you can deal with","One softkey opens them. Read the whole message, answer it, clear one with star or clear them all with pound. Silent ones wait quietly at the bottom.")}
{row("launchpad-quick-dark","Quick settings page","Quick settings, finally","Brightness, Wi-Fi, Bluetooth, sound and flashlight on one page. The phone’s own panel doesn’t open on the XP3+ 5G, so Launchpad brings its own.")}
{row("launchpad-dial","Dialling with matching contacts","Just start dialling","Tap numbers on the home screen and matching people appear underneath, by name or by number.")}
{row("launchpad-all-apps","All Apps list","All Apps, in your size","Show them as a list or a grid, in four sizes. Type a few letters to jump to an app.")}
{row("launchpad-minimal","Home screen in the Minimal look","Gentle on the battery","Launchpad does nothing while it’s off screen except listen for notifications. It’s built for long battery life and stability, with no ads and no busywork in the background, and every version has to pass dozens of automatic tests before it’s released.")}
</div></section>
<section class="lpkeys"><div class="in"><h2>The keys</h2><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in keys)}</dl><p>You choose the softkeys and quick launch keys the first time you open Launchpad, and can change them in its settings. Pick what the PTT button opens there too, then choose <b>Launchpad PTT</b> under <b>Programmable keys</b> in the phone’s settings. Launchpad can back up your whole setup to a file, too.</p><p class="act">{cta("Put it on my phone")}</p></div></section></div>'''

def app(a):
    global FILMING
    s=a['screens'];hero=(s*3)[:3];FILMING=a['id']=='tapedeck'
    stage=lid(*hero[1],'left',False)+still(*hero[0])+lid(*hero[2],'right',False)
    feats=''.join(f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t,d in a['feats'])
    note=''.join(f'<li>{n if a.get("beta") else E(n)}</li>' for n in a['notes'])
    star=f'<p class="star">* {E(a["star"])}</p>' if a.get('star') else ''
    figs=''.join(fig(n,c) for n,c in s);news=mix=''
    if a.get('latest'):
        v,d,l=a['latest'];news=f'<section class="news"><div class="in"><h2>Latest update</h2><div><p><b>Version {v}</b>, {d}</p><ul>'+''.join(f'<li>{E(x)}</li>' for x in l)+'</ul><p>Already have it? Open T9Tools on your phone to get the new version.</p></div></div></section>'
    if a.get('mix'):
        h,p,l=a['mix'];mix=f'<section class="mix"><div class="in">{lid("tapedeck-mixes","Mixtapes with handwritten song lists, gliding past in Tapedeck")}<div><h2>{E(h)}</h2><p>{E(p)}</p><dl>'+''.join(f'<div><dt><kbd>{k}</kbd></dt><dd>{E(t)}</dd></div>' for k,t in l)+'</dl></div></div></section>'
    pause='<button type="button" class="pausefilm" hidden>Pause</button>' if FILMING else '';FILMING=False
    disc=f'<p class="disc">{E(a["disc"])}</p>' if a.get('disc') else ''
    safe=''
    if a.get('safe'):
        safe=f'<section class="feat safe"><div class="in"><h2>Privacy and security</h2><div class="rows">'+''.join(f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t,d in a['safe'])+f'</div><p class="src">Want to check for yourself? <a data-link="{a["id"]}Source">Read the source code</a></p><div class="upd"><h3>Keep it up to date</h3><p>{E(a["update"])}</p></div></div></section>'
    early='<p class="early">Beta</p>' if a.get('beta') else '<p class="early">Early version</p>' if a.get('early') else ''
    go=cta("Get it on my phone");how=''
    if a.get('beta'):
        go='<a class="btn" href="#get-beta">How to try it</a>'
        how=f'<section class="steps" id="get-beta"><div class="in"><h2>How to try the beta</h2><ol><li><b>Get the T9Tools app</b><span>You need version 2.1 or newer. <a href="{{p:get}}">Put it on your phone</a> with one button and a USB cable.</span></li><li><b>Turn on Beta apps</b><span>Open Settings in T9Tools. The switch is off until you turn it on.</span></li><li><b>Choose Atlas</b><span>Install it over Wi-Fi, then download the map of your area.</span></li></ol><p>Found a problem? <a data-link="forum" data-path="/c/troubleshooting">Tell us on the forum</a>. Beta reports help the most. The code is <a href="https://github.com/riddlesdumbapps/t9tools/tree/main/atlas">on GitHub</a>.</p></div></section>'
    return f'''<div class="app {'game ' if a.get('game') else ''}a-{a['id']}"><section class="ahero"><div class="in"><div class="say">{icon(a,72)}<h1>{a['name']}</h1>{early}<p class="lead">{E(a['line'])}</p><p>{E(a['intro'])}</p>{disc}<p class="act">{go}</p></div><div class="stage">{stage}{pause}</div></div></section>{mix}
<section class="feat"><div class="in"><div class="rows">{feats}</div></div></section>
<section class="shots"><div class="in"><h2>On the phone</h2><div class="strip large" style="--n:{4 if len(s) in (4,7) else 3}">{figs}</div></div></section>{how}{safe}
<section class="note"><div class="in"><div><h2>Good to know</h2><ul>{note}<li>These pictures show version {a['ver']}, {"in downtown Vancouver" if a.get("beta") else "with made-up sample data"}.</li></ul></div><div><h2>Try another key</h2>{nextapps(a)}</div>{star}</div></section>{news}</div>'''

def apps():
    r=''.join(f'<a class="arow" href="{{p:{a["id"]}}}">{lid(a["screen"],a["name"])}<span class="t">{icon(a,52)}<b>{a["name"]}</b><span>{E(a["line"]+(" "+a["more"] if a.get("more") else ""))}</span><em>{E(a["tag"])}</em></span></a>' for a in APPS)
    b=''.join(f'<section class="beta"><div class="in"><div><p class="early">Beta app</p><h2>{icon(a,64)}{a["name"]}</h2><p class="lead">{E(a["line"])}</p><p>It’s new and still being tested. Directions can be wrong, so always follow the road and its signs.</p><p class="act"><a class="btn" href="{{p:{a["id"]}}}">See Atlas</a></p></div><div class="pair">{lid(a["screens"][0][0],a["screens"][0][1])}{lid(a["screens"][1][0],a["screens"][1][1])}</div></div></section>' for a in BETA)
    return f'<section class="phead"><div class="in"><h1>All eleven apps</h1><p class="lead">Every one is made for a keypad and works without touch. Open any of them for a closer look.</p></div></section>{b}<section class="alist"><div class="in">{r}</div></section>'

def install():
    k=lambda t:f'<kbd>{t}</kbd>'
    return f'''<section class="phead"><div class="in"><h1>How to upgrade your Sonim XP3+ 5G</h1><p class="lead">You need the phone, a USB cable that carries data, and an Android phone, a tablet or a computer to plug it into.</p></div></section>
<section class="easy"><div class="in"><h2>The easy way: one button</h2><p>Plug in the phone and press <b>Install T9Tools</b>. Then choose your apps on the phone itself, and get their updates there too. There’s nothing to download or unzip, and you don’t need a computer.</p><p class="act"><a class="btn" href="{{p:get}}">Install with one button</a></p><p>It needs Chrome on Android, or Chrome or Edge on a computer. iPhones and iPads can’t do it.</p></div></section>
<section class="kithead"><div class="in"><h2>Or use the starter kit</h2><p>It puts every app on at once from a Windows, Mac or Ubuntu computer.</p></div></section>
<section class="how"><div class="in"><ol class="big">
<li><h2>Turn on USB debugging</h2><p>This lets your computer put apps on the phone. You’ll turn it off again at the end.</p><ol><li>On the phone, open <b>Settings</b>, go down to <b>About phone</b> and press {k("OK")}.</li><li>Go down to <b>Build number</b> and press {k("OK")} seven times. Type your PIN if it asks. The phone says you’re now a developer.</li><li>Press {k("Back")}. Open <b>System</b>, then <b>Developer options</b>.</li><li>Go down to <b>USB debugging</b>, press {k("OK")} and say yes.</li></ol>
<details><summary>I can’t find Developer options</summary><p>On the home screen, dial {k("*#*#0701#*#*")} and choose <b>Open diag property</b>, then try the steps again. Other XP3+ 5G owners report that this works. If a workplace manages your phone, it may be switched off on purpose, so ask them first.</p></details></li>
<li><h2>Run the starter kit on your computer</h2><p class="act"><a class="btn" data-link="kit">Download the starter kit</a></p><p>It’s about 190 MB. Unzip it, open the new folder, then follow the steps for your computer. The first time, the kit offers to download Google’s free phone tools. Press Enter to accept.</p>
<div class="os" id="os"><div class="tabs" role="group" aria-label="Your computer"><button type="button" data-os="win" aria-pressed="true">Windows</button><button type="button" data-os="mac" aria-pressed="false">Mac</button><button type="button" data-os="lin" aria-pressed="false">Ubuntu</button></div>
<ol data-os="win"><li>To unzip, right-click the download and choose <b>Extract All</b>.</li><li>Double-click <b>Install on Windows</b>.</li><li>If a blue box says Windows protected your PC, click <b>More info</b>, then <b>Run anyway</b>.</li><li>No <b>Run anyway</b>? Right-click the download, open <b>Properties</b>, tick <b>Unblock</b>, press <b>OK</b> and unzip it again.</li></ol>
<ol data-os="mac" hidden><li>To unzip, double-click the download.</li><li>Open the <b>Terminal</b> app.</li><li>Type <b>sh</b> and a space.</li><li>Drag <b>Install on Mac</b> into the window and press Return.</li><li>Click <b>Allow</b> if the Mac asks about files or an accessory.</li></ol>
<ol data-os="lin" hidden><li>To unzip, right-click the download and choose <b>Extract</b>.</li><li>Right-click <b>Install on Ubuntu</b> and choose <b>Run as a Program</b>.</li><li>If that isn’t there, open <b>Terminal</b>, type <b>sh</b> and a space, drag the file in and press Enter.</li></ol></div></li>
<li><h2>Plug in the phone and press Allow</h2><ol><li>Open the phone and plug it into the computer.</li><li>The phone asks <b>Allow USB debugging?</b> Use the arrows to reach <b>Always allow from this computer</b> and press {k("OK")}, then <b>Allow</b> and {k("OK")}.</li><li>On the computer, read the list and press Enter. Keep the phone plugged in until it says <b>ALL DONE</b>.</li><li>Launchpad’s Welcome screen appears on the phone. Follow it with the arrows and {k("OK")}.</li><li>Turn <b>USB debugging</b> off again, in the same place as step 1.</li></ol></li></ol>
<div class="side">{still("launchpad-plain","A Sonim XP3+ 5G with Launchpad’s home screen, ready to use")}<p>This is what you’re heading for.</p></div></div></section>
<section class="help"><div class="in"><div><h2>If the phone isn’t found</h2><ul><li>Try another cable. Many only charge.</li><li>Use a USB port on the computer itself, not a hub.</li><li>Unlock the phone, unplug it and plug it back in.</li><li>If it asks what USB is for, choose <b>File transfer</b>.</li><li>On Windows, open Settings, Windows Update, Advanced options, Optional updates, and install anything about Android, ADB or Sonim.</li><li>On Ubuntu, let the kit add its USB setting when it offers.</li><li>Still stuck? <a href="{{p:forum}}">Ask in the forum</a>.</li></ul></div>
<div><h2>Good to know</h2><ul><li>The kit never deletes anything on the phone, and it’s safe to run again.</li><li>To leave an app out, delete its file from the kit’s <b>apps</b> folder before you start.</li><li>To update, download the newest kit and run it. Your apps keep what’s saved in them.</li><li>To get your old home screen back, open Settings, Apps, Default apps, Home app.</li><li>Pigeon, the Signal app, is in the kit too. It needs a newer version every two to three months, so come back for the newest kit. Only need Pigeon? <a data-link="pigeon">Get Pigeon</a></li><li>These apps come from this site and not from an app store. The source is on the <a href="{{p:about}}">licences page</a>.</li></ul></div></div></section>'''

LIVE='https://riddlesdumbapps.github.io/'
def get():
    """One button that puts the T9Tools app on the phone over USB. static/usb.js does the work (source in usb/)."""
    k=lambda t:f'<kbd>{t}</kbd>'
    sha=hashlib.sha256(open('apk/T9Tools.apk','rb').read()).hexdigest()
    return f'''<section class="phead"><div class="in"><h1>Install T9Tools with one button</h1><p class="lead">Plug the phone in once. After that, T9Tools gets your apps and their updates on the phone itself.</p></div></section>
<section class="how"><div class="in"><ol class="big">
<li><h2>Turn on USB debugging</h2><p>This lets the button put T9Tools on the phone. You’ll turn it off again at the end.</p><ol><li>On the phone, open <b>Settings</b>, go down to <b>About phone</b> and press {k("OK")}.</li><li>Go down to <b>Build number</b> and press {k("OK")} seven times. Type your PIN if it asks.</li><li>Press {k("Back")}. Open <b>System</b>, then <b>Developer options</b>.</li><li>Go down to <b>USB debugging</b>, press {k("OK")} and say yes.</li></ol>
<details><summary>I can’t find Developer options</summary><p>On the home screen, dial {k("*#*#0701#*#*")} and choose <b>Open diag property</b>, then try the steps again. Other XP3+ 5G owners report that this works. If a workplace manages your phone, ask them first.</p></details></li>
<li><h2>Plug in the phone and press the button</h2><p>Use Chrome on an Android phone or tablet, or Chrome or Edge on a computer. The USB cable must carry data. From a phone or tablet, that’s usually a USB-C to USB-C cable.</p>
<div class="usb" id="usb" data-apk="T9Tools.apk" data-sha="{sha}"><button type="button" class="btn" id="usbgo">Install T9Tools</button><progress max="1" value="0" hidden aria-label="Progress"></progress><div id="usbsay" role="status"><b>Ready when the phone is plugged in</b><p>Your browser shows a list. Choose the Sonim, then Connect.</p></div><noscript>This button needs JavaScript.</noscript></div></li>
<li><h2>Choose your apps on the phone</h2><ol><li>T9Tools opens on the phone. Go online, over Wi-Fi if you can, and choose <b>Install all, or choose</b>.</li><li>Choose <b>Install all T9Tools apps</b> for the full set, about 180 MB. Or tick the ones you want with {k("OK")} and press <b>Install</b>.</li><li>The phone asks about each app. Use the arrows to reach <b>Install</b> and press {k("OK")}.</li><li>If you chose Launchpad, T9Tools offers to open it at the end. Choose <b>Set up</b> there to make it your home screen.</li><li>Turn <b>USB debugging</b> off again, in the same place as step 1.</li></ol></li></ol>
<div class="side">{still("launchpad-plain","A Sonim XP3+ 5G with Launchpad’s home screen, ready to use")}<p>This is what you’re heading for.</p></div></div></section>
<section class="help"><div class="in"><div><h2>If the phone isn’t in the list</h2><ul><li>Check that USB debugging is on, and open the phone.</li><li>Try another cable. Many only charge.</li><li>On a computer, use a USB port on the computer itself, not a hub.</li><li>If the phone asks what USB is for, choose <b>File transfer</b>.</li><li>On Windows, open Settings, Windows Update, Advanced options, Optional updates, and install anything about Android, ADB or Sonim.</li><li>Still stuck? <a href="{{p:forum}}">Ask in the forum</a>, or use <a href="{{p:install}}">the starter kit</a>.</li></ul></div>
<div><h2>Why a cable?</h2><ul><li>The XP3+ 5G refuses apps downloaded in its own browser, so the first one has to come over USB.</li><li>The button installs T9Tools, lets it install other apps, and opens it. It changes nothing else and reads only the phone’s make and model.</li><li>Nothing about your phone is sent to us. Your browser keeps a key so the phone can recognize it. Clearing this site’s data removes it.</li><li>T9Tools is open source and only installs files signed by their makers.</li></ul></div></div></section>'''

def support():
    return f'''<section class="thanks"><div class="in"><div><h1>Buy me a coffee</h1><p class="lead">T9Tools is made by one person and tested on a real XP3+ 5G.</p><p>Every app is free, with no ads. If one of them made it easier to leave the smartphone at home, a coffee helps pay for the next one.</p><p class="act"><a class="btn" data-link="coffee">Buy me a coffee</a></p><p>No money to spare? Telling another XP3+ owner about T9Tools helps just as much.</p></div>{lid("tapedeck-day-play","A cassette playing in Tapedeck")}</div></section>'''

FORUM=[('troubleshooting','Troubleshooting','Something won’t install, open or behave? Ask here.','Ask for help'),('suggestions','Suggestions','An app you wish existed, or a change to one you use.','Share an idea'),('general','General chat','Show your setup, swap tips, talk about life with a flip phone.','Join the chat')]
def forum():
    c=''.join(f'<li><h2>{n}</h2><p>{E(d)}</p><a class="btn" data-link="forum" data-path="/c/{k}">{b}</a></li>' for k,n,d,b in FORUM)
    return f'''<section class="phead"><div class="in"><h1>Ask, suggest, say hello</h1><p class="lead">The T9Tools forum is for everyone with an XP3+ 5G. Reading is open to all. To post, sign up for free.</p></div></section>
<section class="rooms"><div class="in"><ul>{c}</ul></div></section>
<section class="help"><div class="in"><div><h2>Get an answer faster</h2><ul><li>Say which app it is, and its version if you can find it.</li><li>Say what you pressed, what you expected and what happened.</li><li>If the starter kit stopped, copy the last lines it showed.</li><li>Search first. Someone may have had the same problem.</li></ul></div>
<div><h2>Keep it safe</h2><ul><li>Everyone can read the forum. Leave out phone numbers, addresses and passwords.</li><li>Check your screenshots for names and messages.</li><li>Be kind. Everyone here started with a phone they didn’t know yet.</li></ul></div></div></section>'''

def privacy():
    off=[('launchpad','Reads your contacts, calendar and notifications to show them on the home screen. It has no internet permission, so it can’t send them anywhere.'),
     ('to-do','Asks to show reminders. A list leaves the phone only when you share it by SMS.'),('weigh-in','Asks to show reminders. Nutrition Buddy can read your weight from it, on the phone.'),
     ('pocketbook','Uses the camera for receipts and reads them on the phone. The picture never leaves it.'),
     ('games','Dumb Mining, Dumb Snake and Dumb Bricks ask for no permissions at all.')]
    on=[('sidekick','Your questions go to Tavily for web search. If you connect Google’s Gemini, your voice and questions go to Google too. It uses the microphone only for asking by voice.'),
     ('nutrition-buddy','Your food log stays on the phone. Meal photos are off until you add your own Google key, and the app explains that photos go to Google before you do. If a barcode isn’t on the phone, it can look up the number online. You can turn that off.'),
     ('tapedeck','Plays the music on your phone. When you ask it to find a cover, it looks up the album and artist online.'),
     ('atlas','A beta. Maps download from servers run by CoMaps volunteers, which can see your internet address and which maps you ask for. Search and directions run on the phone. It uses your location to show where you are and guide you.'),
     ('pigeon','Messages and calls go through Signal, with Signal’s end-to-end encryption. Signal’s service knows the phone number your account is registered with. Pigeon is unofficial, and its page says more about privacy and security.')]
    li=lambda l:''.join(f'<li><b>{"The games" if i=="games" else BY[i]["name"]}.</b> {E(t)}</li>' for i,t in l)
    return f'''<section class="phead"><div class="in"><h1>Your information stays on your phone</h1><p class="lead">What you write down in these apps is saved on the phone in your hand. There’s no T9Tools account and no T9Tools cloud, so we never see it.</p></div></section>
<section class="help"><div class="in"><div><h2>Never goes online</h2><p>These apps don’t have Android’s internet permission. So they can’t reach the internet at all.</p><ul>{li(off)}</ul></div>
<div><h2>Goes online for one job</h2><p>These need the internet for part of what they do. This is what they send, and where.</p><ul>{li(on)}</ul></div></div></section>
<section class="legal"><div class="in"><h2>You decide what they can use</h2><ul><li>Android asks you before an app can use the camera or the microphone. You can say no, and change your mind in Settings, Apps.</li><li>To save you some steps, the starter kit turns on Launchpad’s notification access, reminders for the apps that have them, and music and pictures for Tapedeck. You can turn each one off.</li><li>On Google’s free plan, people may review what you send to Gemini. Leave private things out of questions, and keep faces and papers out of meal photos.</li><li>If Android’s own backup is on, it may include Launchpad’s settings.</li><li>Don’t take our word for it. <a href="{{p:about}}">The source code</a> is open for anyone to check.</li></ul>
<h2>This website</h2><p>This site has no ads, no trackers and no cookies. If you switch between the full site and the keypad version, your browser remembers that choice. If you use the <a href="{{p:get}}">Install T9Tools button</a>, your browser keeps a key so the phone can recognize it. Nothing about the phone is sent to us.</p><p>The forum runs on Discourse, a separate service with its own sign-up, cookies and privacy policy.</p></div></section>'''

def about():
    return '''<section class="phead"><div class="in"><h1>Licences and source code</h1><p class="lead">T9Tools is made by riddlesdumbapps, on top of a lot of good open source work.</p></div></section>
<section class="legal"><div class="in"><h2>Source code</h2><p>Every app is open source. Read the code, change it and share it under the same terms. Launchpad and the seven other apps are <a href="https://github.com/riddlesdumbapps/t9tools">together on GitHub</a>, and the games <a href="https://github.com/riddlesdumbapps/riddlesdumbapps">have their own page</a>.</p><ul><li><b>Launchpad, Tapedeck, To-Do, Nutrition Buddy, Weigh-In and Pocketbook</b> are GPL-3.0. So are Atlas’s own screens.</li><li><b>Sidekick</b> is GPL-3.0, including its voice engine. <a data-link="sidekickSource">Sidekick source</a></li><li><b>Pigeon</b> is AGPL-3.0, built on Signal-Android. <a data-link="pigeonSource">Pigeon source</a></li><li><b>Dumb Snake and Dumb Bricks</b> are GPL-3.0.</li></ul>
<h2>Data, voices and fonts</h2><ul><li>Nutrition Buddy contains information from <a href="https://world.openfoodfacts.org">Open Food Facts</a>, made available under the Open Database License, and from USDA FoodData Central. Barcode reading uses ZXing (Apache 2.0).</li><li>Sidekick’s woman’s voice (hfc_female) is CC BY-NC-SA 4.0: free to share with credit, not for sale.</li><li>Pocketbook reads receipts with Tesseract (Apache 2.0).</li><li>Tapedeck finds covers through MusicBrainz and the Cover Art Archive. Cover images belong to their owners.</li><li>Atlas shows map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors, under the Open Database License. It’s built on the <a href="https://github.com/comaps/comaps">CoMaps</a> engine (Apache 2.0), and the CoMaps project doesn’t make or support it.</li><li>This site uses Archivo and Jersey 10 (SIL Open Font License). The Install T9Tools button uses Tango by Simon Chan (MIT).</li></ul>
<h2>Who we aren’t</h2><p>T9Tools is independent. Sonim Technologies, Signal Messenger and Google don’t make, support or endorse it, and their names belong to them. Installing apps this way is your choice and your responsibility.</p>
<h2>Privacy</h2><p><a href="{p:privacy}">What each app can use, and what stays on your phone</a></p></div></section>'''

def build_pages():
    P={'index':('T9Tools for the Sonim XP3+ 5G','A home screen and ten free apps for the Sonim XP3+ 5G flip phone. Made for real buttons, no touch screen needed.',home()),
    'apps':('All eleven T9Tools apps','Every T9Tools app for the Sonim XP3+ 5G.',apps()),
    'install':('How to upgrade your Sonim XP3+ 5G','Three steps to put T9Tools on a Sonim XP3+ 5G, with a computer and a USB cable.',install()),
    'get':('Install T9Tools on your Sonim XP3+ 5G','Put the T9Tools app on a Sonim XP3+ 5G from your browser, with a USB cable and one button.',get()),
    'forum':('Forum | T9Tools','Get help, suggest ideas and chat with other Sonim XP3+ 5G owners.',forum()),
    'support':('Buy me a coffee | T9Tools','Support the maker of T9Tools.',support()),
    'privacy':('Privacy | T9Tools','What T9Tools apps keep on your phone, what goes online and which permissions they use.',privacy()),
    'why-xp3':('Why the Sonim XP3+ 5G | T9Tools','Choosing a dumbphone in Canada or the United States? Price, battery, 5G, softkeys and privacy of the Sonim XP3+ 5G, with checked facts.',whyphone.page(still,lid,fig,cta)),
    'about':('Licences and source | T9Tools','Licences, source code and credits for T9Tools.',about()),
    'launchpad':('Launchpad for the Sonim XP3+ 5G','The only third-party launcher designed for the Sonim XP3+ 5G.',launchpad())}
    for a in APPS[1:]+BETA: P[a['id']]=(f"{a['name']} | T9Tools",a['line'],app(a))
    return P

NAV='''<a class="skip" href="#main">Skip to the page</a><header class="bar"><div class="in"><a class="logo" href="{p:index}"><i><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b></i>T9Tools</a><nav aria-label="Main"><a href="{p:launchpad}">Launchpad</a><a href="{p:apps}">Apps</a><a href="{p:install}">Upgrade</a><a href="{p:forum}">Forum</a><a href="{p:support}">Buy me a coffee</a></nav></div></header>'''
FOOT='''<footer><div class="in"><div><b>T9Tools</b><p>Made for the Sonim XP3+ 5G by riddlesdumbapps. Not connected with Sonim Technologies.</p></div><nav aria-label="Footer"><a href="{p:install}">How to upgrade</a><a href="{p:forum}">Forum</a><a href="{p:support}">Buy me a coffee</a><a href="{p:privacy}">Privacy</a><a href="{p:why-xp3}">Why the Sonim XP3+ 5G</a><a href="{p:about}">Licences and source</a><a href="{p:keypad}">Keypad version</a></nav></div></footer>'''

def t9more(a):
    if not a.get('t9more'): return ''
    h,l,p=a['t9more'];return f'<h2>{E(h)}</h2><p>{E(l)}</p><h2>'+('Good to know' if a.get('beta') else 'Privacy and updates')+'</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in p)+'</ul>'

def t9():
    L=[]
    order='123456789*0'
    rows=''.join(f'<a href="#{a["id"]}" data-k="{a["key"]}"><i>{a["key"]}</i><span>{a["name"]}<small>{E(a["tag"])}</small></span></a>' for a in APPS)
    for a in APPS+BETA:
        L.append(f'<section class="v" id="{a["id"]}"><h1>{a["name"]}</h1><p class="l">{E(a["line"])}</p><img src="../img/t9-{a["id"]}.webp" width="{T9W}" height="{T9H}" alt="" loading="lazy"><ul>{"".join(f"<li>{E(x)}</li>" for x in a["short"])}</ul>{t9more(a)}<a href="#get">How to get it</a><a href="#home">All apps</a></section>')
    L.append('''<section class="v" id="get"><h1>Get T9Tools</h1><p class="l">You need a USB cable and another device once. After that, this phone gets its own apps and updates.</p>
<h2>1. On this phone</h2><ol><li>Open Settings, then About phone.</li><li>Press OK on Build number seven times.</li><li>Go Back, open System, then Developer options.</li><li>Turn on USB debugging.</li></ol><a href="#nodev">No Developer options?</a>
<h2>2. On another device</h2><ol><li>Open Chrome on an Android phone or tablet, or on a computer, and go to:<p class="addr" id="addr">riddlesdumbapps.github.io/get</p></li><li>Plug this phone in with a USB cable that carries data.</li><li>Press Install T9Tools and choose the Sonim.</li><li>On this phone, press Allow.</li></ol><p>iPhones and iPads can’t do this.</p>
<h2>3. Unplug and choose</h2><ol><li>T9Tools opens here. Use Wi-Fi if you can.</li><li>Choose Install all, or choose.</li><li>Choose Install all T9Tools apps, or tick some with OK and press Install.</li><li>Say yes when the phone asks about each app.</li><li>Turn USB debugging off again.</li></ol>
<h2>4. Use Launchpad</h2><p>T9Tools offers to open it at the end. Choose Set up to make it your home screen. Your old one stays there if you want it back.</p>
<a href="#stuck">Why a cable?</a><a href="#computer">Every app at once</a><a href="#home">All apps</a></section>
<section class="v" id="stuck"><h1>Why a cable?</h1><p>This phone refuses apps downloaded in its own browser. So the first app, T9Tools, has to come over USB. T9Tools can then install the rest.</p>
<h2>Is it safe?</h2><p>T9Tools is open source and only installs files signed by their makers. Turn USB debugging off when you’re done.</p>
<h2>Phone not found?</h2><p>Try another cable, because many only charge. Keep this phone open. If it asks what USB is for, choose File transfer.</p><a data-link="forum" data-path="/c/troubleshooting">Ask on the forum</a><a href="#get">Back to the steps</a></section>
<section class="v" id="computer"><h1>Every app at once</h1><p class="l">The starter kit puts on all the apps from a computer. It’s about 190 MB.</p>
<ol><li>Turn on USB debugging, as in <b>Get T9Tools</b>.</li><li>On a computer, open:<p class="addr">riddlesdumbapps.github.io/install</p></li><li>Download the starter kit and run it.</li><li>Plug this phone in and press Allow.</li><li>Wait for ALL DONE.</li></ol><p>Your things stay on the phone, and your old home screen is one setting away.</p><a href="#get">Back to Get T9Tools</a><a href="#home">All apps</a></section>
<section class="v" id="nodev"><h1>No Developer options?</h1><p>On the home screen dial</p><p class="addr">*#*#0701#*#*</p><p>Choose Open diag property, then try again. Other owners say this works.</p><p>If your workplace manages this phone, ask them first.</p><a href="#get">Back to the steps</a></section>
<section class="v" id="forum"><h1>Forum</h1><p class="l">Get help, suggest ideas and chat with other XP3+ owners.</p><a data-link="forum" data-path="/c/troubleshooting">Troubleshooting</a><a data-link="forum" data-path="/c/suggestions">Suggestions</a><a data-link="forum" data-path="/c/general">General chat</a><p>Writing is easier on a computer. The forum is on this same website there.</p><a href="#home">All apps</a></section>
<section class="v" id="privacy"><h1>Private by design</h1><p class="l">What you write down stays on this phone. No T9Tools account, no ads, no tracking.</p><ul><li>Launchpad, To-Do, Weigh-In, Pocketbook and the games can’t go online.</li><li>Sidekick sends your questions to the web.</li><li>Meal photos go to Google, only if you set that up.</li><li>Tapedeck looks up covers when you ask.</li><li>Pigeon uses Signal.</li><li>The T9Tools app checks GitHub for new versions. It sends nothing about you.</li></ul><a href="#home">All apps</a></section>
<section class="v" id="coffee"><h1>Buy me a coffee</h1><p class="l">T9Tools is free, with no ads. A coffee helps pay for the next app.</p><a data-link="coffee">Open the coffee page</a><p>It’s easier to pay on a computer or tablet. The link is on this same website there.</p><a href="#home">All apps</a></section>''')
    L.append(whyphone.T9)
    home=f'<section id="home"><h1>T9Tools</h1><p class="l">A new home screen and ten apps for this phone. Free, no ads, all buttons.</p><p class="hint">Press a number, or use the arrows and OK.</p><nav>{rows}<a class="go" href="#get" data-k="#"><i>#</i><span>Get T9Tools<small>A cable, once</small></span></a></nav>{"".join(f"""<a href="#{a["id"]}">{a["name"]} (beta)</a>""" for a in BETA)}<a href="#forum">Forum</a><a href="#privacy">Privacy</a><a href="#why-xp3">Why this phone</a><a href="#coffee">Buy me a coffee</a><a href="../?full=1" id="full">Full website</a><p class="fine">By riddlesdumbapps. Not connected with Sonim Technologies.</p></section>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>T9Tools keypad version</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="../img/icon-launchpad.png"><link rel="stylesheet" href="t9.css"></head><body>{"".join(L)}{home}<script src="../static/config.js"></script><script src="t9.js"></script></body></html>'''

def main():
    global T9W,T9H
    for d in ('docs','preview'): shutil.rmtree(d,ignore_errors=True)
    os.makedirs('docs/img');os.makedirs('docs/t9')
    names=sorted(f[:-4] for f in os.listdir('screens') if f.endswith('.png'))
    for n in names:
        m=Image.open(f'screens/{n}.png').convert('RGB');SZ[n]=m.size
    pages={k:(t,d,b) for k,(t,d,b) in build_pages().items()}
    allhtml=''.join(b for _,_,b in pages.values())
    used=set(re.findall(r'img/([a-z0-9-]+)\.webp',allhtml))|set(re.findall(r'data-shot="([^"]+)"',allhtml))
    for n in names:
        if n in used:
            m=Image.open(f'screens/{n}.png').convert('RGB');flat='dumb-' in n
            m.save(f'docs/img/{n}.webp',quality=84,method=6,lossless=flat)
    T9W,T9H=240,427
    for a in APPS+BETA: Image.open(f'screens/{a["screen"]}.png').convert('RGB').resize((T9W,T9H),Image.LANCZOS).save(f'docs/img/t9-{a["id"]}.webp',quality=78,method=6)
    for f in os.listdir('icons'): shutil.copy('icons/'+f,'docs/img/icon-'+f)
    for f,_,_ in PAPERS:
        m=Image.open(f'papers/paper_{f}.webp').convert('RGB');m.save(f'docs/img/paper-{f}.webp',quality=80);m.resize((150,267),Image.LANCZOS).save(f'docs/img/paper-{f}-s.webp',quality=80)
    for f in os.listdir('films'): shutil.copy('films/'+f,'docs/img/'+f)
    shutil.copytree('static','docs/static');shutil.copy('apk/T9Tools.apk','docs/T9Tools.apk')  # the T9Tools app: phones download it from this fixed address
    for f in ('t9.css','t9.js'): shutil.copy('t9/'+f,'docs/t9/'+f)
    open('docs/.nojekyll','w').close()
    open('docs/t9/index.html','w').write(t9())
    detect=open('detect.js').read()
    link=lambda s:re.sub(r'\{p:([a-z0-9-]+)\}',lambda m:'t9/?keypad=1' if m[1]=='keypad' else m[1]+'.html',s)
    for k,(t,d,b) in pages.items():
        nav=NAV.replace('{p:%s}">'%('apps' if k in BY and k!='launchpad' else k),'{p:%s}" aria-current="page">'%('apps' if k in BY and k!='launchpad' else k))
        open(f'docs/{k}.html','w').write(link(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><script>{detect}</script><title>{E(t)}</title><meta name="description" content="{E(d)}"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#ffc91f"><link rel="icon" href="img/icon-launchpad.png"><link rel="preload" href="static/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="static/site.css"></head><body>{nav}<main id="main">{b}</main>{FOOT}<script src="static/config.js"></script><script src="static/site.js"></script>{"<script src=static/usb.js></script>" if k=="get" else ""}</body></html>'))
    # Private preview: every page inside one document, so it can be shown as an artifact
    shutil.copytree('docs','preview')
    f='preview/t9/index.html';x=open(f).read();open(f,'w').write(x.replace('../?full=1','../index.html?full=1'))
    os.remove('preview/T9Tools.apk')
    for k in pages: os.remove(f'preview/{k}.html')
    pages={k:(t,d,re.sub(r'<button type="button" class="btn" id="usbgo">.*?</noscript>',f'<a class="btn" href="{LIVE}get">Open the real page</a><p>The button works on the live site only.</p>',b)) for k,(t,d,b) in pages.items()}
    hl=lambda s:re.sub(r'\{p:([a-z0-9-]+)\}',lambda m:'#home' if m[1]=='index' else '#'+m[1],s)
    views=''.join(f'<div class="view" data-view="{"home" if k=="index" else k}"{"" if k=="index" else " hidden"}>{b}</div>' for k,(t,d,b) in pages.items())
    kp='<div class="view" data-view="keypad" hidden><section class="phead"><div class="in"><h1>The keypad version</h1><p class="lead">Your XP3+ 5G gets this by itself. Click inside, then use the arrows, Enter and number keys.</p></div></section><section class="kp"><iframe title="Keypad version" data-src="t9/index.html" width="320" height="569"></iframe></section></div>'
    open('preview/index.html','w').write(hl(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>T9Tools website</title><meta name="claude:search" content="Website for T9Tools, a set of free keypad apps for the Sonim XP3+ 5G flip phone. Visitors press keys on a drawn flip phone to see each app, read how to install them, and look at the Launchpad home screen in five looks. Bold yellow, white and black. Also called a landing page or product site."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="static/site.css"></head><body data-preview>{NAV}<main id="main">{views}{kp}</main>{FOOT}<script src="static/config.js"></script><script src="static/site.js"></script></body></html>'))
if __name__=='__main__': main()
