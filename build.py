#!/usr/bin/env python3
"""Builds the T9Tools website into docs/ (the real site) and preview/ (one private page).
Needs Python 3 and Pillow. Words are in content.py, links are in static/config.js."""
import html,os,re,shutil,sys
from PIL import Image
from content import APPS
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
E=lambda s:html.escape(s,quote=True)
BY={a['id']:a for a in APPS}
LETTERS={'1':'','2':'ABC','3':'DEF','4':'GHI','5':'JKL','6':'MNO','7':'PQRS','8':'TUV','9':'WXYZ','*':'','0':'+','#':''}
KEYNAME={'*':'star','#':'pound'}
SZ={}
def shot(n,alt,cls='',lazy=True):
    w,h=SZ[n];return f'<img class="{cls}" src="img/{n}.webp" width="{w}" height="{h}" alt="{E(alt)}"{" loading=lazy" if lazy else ""} decoding="async">'
def icon(a,s=56):
    e='svg' if a['id']=='pigeon' else 'png';return f'<img class="ic" src="img/icon-{a["id"]}.{e}" width="{s}" height="{s}" alt="">'
def lid(n,alt,cls='',lazy=True): return f'<span class="lid {cls}"><i class="ear"></i>{shot(n,alt,"scr",lazy)}</span>'
def fig(n,cap): return f'<figure>{lid(n,cap)}<figcaption>{E(cap)}</figcaption></figure>'
def phone():
    keys=''
    for k in '123456789*0#':
        a=next((x for x in APPS if x['key']==k),None)
        href='{p:%s}'%(a['id'] if a else 'install');nm=a['name'] if a else 'Install'
        d=f'data-k="{k}" data-name="{E(nm)}" data-line="{E(a["line"] if a else "Three steps and a USB cable.")}" data-shot="{a["screen"] if a else "launchpad-plain"}"'
        keys+=f'<a class="k" href="{href}" {d} aria-label="{E(nm)}, key {KEYNAME.get(k,k)}"><b>{k}</b><small>{LETTERS[k]}</small></a>'
    return f'''<div class="phone" id="phone"><div class="top"><i class="ear"></i><div class="glass">{shot("launchpad-aurora","Launchpad's home screen on a flip phone","scr",False)}</div></div>
<div class="hinge"><i></i><i></i><i></i></div>
<div class="base"><div class="soft"><i></i><i></i><i></i></div><div class="nav"><i class="call"></i><i class="pad"><em></em></i><i class="end"></i></div><div class="keys">{keys}</div></div></div>'''
def cta(label='Start the upgrade'): return f'<a class="btn" href="{{p:install}}">{label}</a>'
def nextapps(a):
    i=APPS.index(a);r=[APPS[(i+j)%len(APPS)] for j in (1,2,3)]
    return '<nav class="more" aria-label="More apps">'+''.join(f'<a href="{{p:{b["id"]}}}">{icon(b,44)}<span><b>{b["name"]}</b>{E(b["line"])}</span></a>' for b in r)+'</nav>'

def home():
    grid=''
    for k in '123456789*0#':
        a=next((x for x in APPS if x['key']==k),None)
        if a: grid+=f'<a class="cap" href="{{p:{a["id"]}}}"><i>{k}</i>{icon(a,60)}<b>{a["name"]}</b><span>{E(a["line"])}</span></a>'
        else: grid+='<a class="cap go" href="{p:install}"><i>#</i><b>Get the starter kit</b><span>One free download puts the apps on the phone for you.</span></a>'
    return f'''<section class="hero"><div class="in"><div class="say"><h1>Upgrade your Sonim XP3+ 5G with T9Tools</h1>
<p class="lead">A new home screen and ten apps made for real buttons. They’re free, with no ads, and you never need to touch the screen.</p>
<p class="act">{cta()}<a class="btn line" href="{{p:launchpad}}">Meet Launchpad</a></p>
<div class="now" aria-live="polite"><b id="nowname">Launchpad</b><span id="nowline">{E(BY["launchpad"]["line"])}</span><em>Press a key on the phone, or a number on your keyboard.</em></div></div>{phone()}</div></section>
<section class="lpband"><div class="in"><div><h2>Make the home screen yours</h2><p>Launchpad is the only third-party launcher designed for the Sonim XP3+ 5G. It replaces the home screen with nine big tiles, softkeys you choose, and a quick launch on every number key.</p><p class="act"><a class="btn sun" href="{{p:launchpad}}">See Launchpad</a></p></div>
<div class="fan">{lid("launchpad-nostalgic","The Nostalgic look")}{lid("launchpad-minimal","The Minimal look")}{lid("launchpad-misty","The Modern look with the Misty ridges wallpaper")}{lid("launchpad-oldpc","The Old PC look")}{lid("launchpad-dark","The Dark look")}</div></div></section>
<section class="keysec"><div class="in"><h2>One key for every app</h2><p class="lead">Take them all, or only the ones you want.</p><div class="caps">{grid}</div></div></section>
<section class="why"><div class="in"><h2>Why people with buttons like it</h2><div class="rows">
<div><h3>Everything answers to the keypad</h3><p>Arrows, OK, Back, numbers and softkeys reach every feature. The choice you’re on is always lit up, so you never lose your place.</p></div>
<div><h3>Text you can read at arm’s length</h3><p>Screens are drawn for the phone’s own 480 by 854 display. Launchpad’s app list comes in four sizes.</p></div>
<div><h3>Your things stay yours</h3><p>There are no ads and no T9Tools account. To-Do, Weigh-In, Pocketbook and the games don’t use the internet at all.</p></div>
<div><h3>You can change your mind</h3><p>Nothing on the phone is erased. Your old home screen is still there, one setting away.</p></div>
</div><div class="strip">{fig("pocketbook-report","Pocketbook")}{fig("sidekick-answer","Sidekick")}{fig("tapedeck-hifi-side","Tapedeck")}{fig("to-do-list","To-Do")}{fig("weigh-in-main","Weigh-In")}{fig("dumb-snake-play","Dumb Snake")}</div></div></section>
<section class="steps"><div class="in"><h2>The upgrade takes a computer and a USB cable</h2><ol><li><b>Turn on USB debugging</b><span>It’s a switch in the phone’s settings. We show you where.</span></li><li><b>Run the starter kit</b><span>Download it to a Windows, Mac or Ubuntu computer and open it.</span></li><li><b>Plug in and press Allow</b><span>The kit installs the apps, then Launchpad says hello.</span></li></ol><p class="act">{cta("Show me each step")}</p></div></section>'''

THEMES=[('modern','Modern','launchpad-aurora','Colours taken from your wallpaper, with frosted glass behind the icons.'),('minimal','Minimal','launchpad-minimal','Black on white. Nothing else.'),('dark','Dark','launchpad-dark','White on black, easy on the eyes at night.'),('nostalgic','Nostalgic','launchpad-nostalgic','The green screen you had in 2001, blocky letters and all.'),('oldpc','Old PC','launchpad-oldpc','Blue skies, green hills and folders that open like windows.')]
PAPERS=[('ridge','Misty ridges','misty'),('dunes','Dunes','desert'),('aurora','Aurora','aurora'),('moonlight','Moonlight','moon'),('silk','Silk','silk'),('pines','Pines','pines'),('paper','Paper waves','waves'),('nebula','Nebula','nebula'),('citrus','Citrus','amber'),('eclipse','Eclipse','eclipse')]
def launchpad():
    tabs=''.join(f'<button type="button" data-look="{i}" data-shot="{s}" data-line="{E(l)}" aria-pressed="{"true" if i=="modern" else "false"}">{n}</button>' for i,n,s,l in THEMES)
    pp=''.join(f'<button type="button" data-paper="{f}" data-shot="launchpad-{s}" aria-pressed="{"true" if f=="aurora" else "false"}"><img src="img/paper-{f}-s.webp" width="150" height="267" alt="" loading="lazy"><span>{n}</span></button>' for f,n,s in PAPERS)
    def row(n,alt,h,t): return f'<div class="lprow">{lid(n,alt)}<div><h3>{h}</h3><p>{t}</p></div></div>'
    keys=[('Arrows','Move around'),('OK','Open what’s lit up'),('Hold OK','Change, move or remove a tile'),('Left softkey','Notifications, or anything you choose'),('Right softkey','All Apps, or anything you choose'),('Hold 1 to 9','Quick launch'),('Tap a number','Start dialling, and find people by name'),('Hold the side button','Open the app you picked, once it’s set in the phone’s settings')]
    return f'''<div class="lp" id="lp" data-look="modern"><section class="lphero"><div class="in"><div><h1>Launchpad</h1><p class="lead">The only third-party launcher designed for the Sonim XP3+ 5G.</p>
<p>Pick a look. The whole page changes with it, the way your phone will.</p><div class="looks" role="group" aria-label="Looks">{tabs}</div><p class="lookline" id="lookline" aria-live="polite">{E(THEMES[0][3])}</p><p class="act">{cta("Put it on my phone")}</p></div><div class="stage" id="lpstage">{lid("launchpad-aurora","Launchpad’s home screen","front",False)}</div></div></section>
<section class="papers" id="papers"><div class="in"><h2>Ten wallpapers are built in</h2><p>Try one here. You can also use a picture of your own.</p><div class="pp">{pp}</div></div></section>
<section class="lpfeat"><div class="in"><h2>What it does all day</h2>
{row("launchpad-plain","Home screen with nine tiles","Nine tiles, all yours","Each spot holds an app, a folder, a person to call or an action such as the flashlight. Messages starts in the middle because that’s where you go most.")}
{row("launchpad-notes","Notifications page","Notifications you can deal with","One softkey opens them. Read the whole message, answer it, clear one with star or clear them all with pound. Silent ones wait quietly at the bottom.")}
{row("launchpad-quick-dark","Quick settings page","Quick settings, finally","Brightness, Wi-Fi, Bluetooth, sound and flashlight on one page. The phone’s own panel doesn’t open on the XP3+ 5G, so Launchpad brings its own.")}
{row("launchpad-dial","Dialling with matching contacts","Just start dialling","Tap numbers on the home screen and matching people appear underneath, by name or by number.")}
{row("launchpad-all-apps","All Apps list","All Apps, in your size","Show them as a list or a grid, in four sizes. Type a few letters to jump to an app.")}
{row("launchpad-minimal","Home screen in the Minimal look","Gentle on the battery","Launchpad does nothing while it’s off screen except listen for notifications. On screen, it redraws only when something changes.")}
</div></section>
<section class="lpkeys"><div class="in"><h2>The keys</h2><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in keys)}</dl><p>You choose the softkeys and quick launch keys the first time you open Launchpad, and can change them in its settings. It can back up your whole setup to a file, too.</p><p class="act">{cta("Put it on my phone")}</p></div></section></div>'''

def app(a):
    s=a['screens'];hero=(s*3)[:3]
    stage=''.join(lid(n,c,x,False) for (n,c),x in zip([hero[1],hero[2],hero[0]],['l','r','front']))
    feats=''.join(f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t,d in a['feats'])
    note=''.join(f'<li>{E(n)}</li>' for n in a['notes'])
    early='<p class="early">Early version</p>' if a.get('early') else ''
    return f'''<div class="app {'game ' if a.get('game') else ''}a-{a['id']}"><section class="ahero"><div class="in"><div class="say">{icon(a,72)}<h1>{a['name']}</h1>{early}<p class="lead">{E(a['line'])}</p><p>{E(a['intro'])}</p><p class="act">{cta("Get it with the kit" if not a.get("early") else "How to get it")}</p></div><div class="stage">{stage}</div></div></section>
<section class="feat"><div class="in"><div class="rows">{feats}</div></div></section>
<section class="shots"><div class="in"><h2>On the phone</h2><div class="strip">{''.join(fig(n,c) for n,c in s)}</div></div></section>
<section class="note"><div class="in"><div><h2>Good to know</h2><ul>{note}<li>These pictures show version {a['ver']}, with made-up sample data.</li></ul></div><div><h2>Try another key</h2>{nextapps(a)}</div></div></section></div>'''

def apps():
    r=''.join(f'<a class="arow" href="{{p:{a["id"]}}}">{lid(a["screen"],a["name"])}<span class="t">{icon(a,52)}<b>{a["name"]}</b><span>{E(a["line"])}</span><em>{E(a["tag"])}</em></span></a>' for a in APPS)
    return f'<section class="phead"><div class="in"><h1>All eleven apps</h1><p class="lead">Every one is made for a keypad and works without touch. Open any of them for a closer look.</p></div></section><section class="alist"><div class="in">{r}</div></section>'

def install():
    k=lambda t:f'<kbd>{t}</kbd>'
    return f'''<section class="phead"><div class="in"><h1>How to upgrade your Sonim XP3+ 5G</h1><p class="lead">You need the phone, a computer with internet and a USB cable that carries data. The starter kit does the rest.</p></div></section>
<section class="how"><div class="in"><ol class="big">
<li><h2>Turn on USB debugging</h2><p>This lets your computer put apps on the phone. You’ll turn it off again at the end.</p><ol><li>On the phone, open <b>Settings</b>, go down to <b>About phone</b> and press {k("OK")}.</li><li>Go down to <b>Build number</b> and press {k("OK")} seven times. Type your PIN if it asks. The phone says you’re now a developer.</li><li>Press {k("Back")}. Open <b>System</b>, then <b>Developer options</b>.</li><li>Go down to <b>USB debugging</b>, press {k("OK")} and say yes.</li></ol>
<details><summary>I can’t find Developer options</summary><p>On the home screen, dial {k("*#*#0701#*#*")} and choose <b>Open diag property</b>, then try the steps again. Other XP3+ 5G owners report that this works. If a workplace manages your phone, it may be switched off on purpose, so ask them first.</p></details></li>
<li><h2>Run the starter kit on your computer</h2><p class="act"><a class="btn" data-link="kit">Download the starter kit</a></p><p>Unzip it, then follow the steps for your computer. The first time, the kit offers to download Google’s free phone tools. Press Enter to accept.</p>
<div class="os" id="os"><div class="tabs" role="group" aria-label="Your computer"><button type="button" data-os="win" aria-pressed="true">Windows</button><button type="button" data-os="mac" aria-pressed="false">Mac</button><button type="button" data-os="lin" aria-pressed="false">Ubuntu</button></div>
<ol data-os="win"><li>Double-click <b>Install on Windows</b>.</li><li>If a blue box says Windows protected your PC, click <b>More info</b>, then <b>Run anyway</b>.</li></ol>
<ol data-os="mac" hidden><li>Open the <b>Terminal</b> app.</li><li>Type <b>sh</b> and a space.</li><li>Drag <b>Install on Mac</b> into the window and press Return.</li><li>Click <b>Allow</b> if the Mac asks about files or an accessory.</li></ol>
<ol data-os="lin" hidden><li>Right-click <b>Install on Ubuntu</b> and choose <b>Run as a Program</b>.</li><li>If that isn’t there, open <b>Terminal</b>, type <b>sh</b> and a space, drag the file in and press Enter.</li></ol></div></li>
<li><h2>Plug in the phone and press Allow</h2><ol><li>Open the phone and plug it into the computer.</li><li>The phone asks <b>Allow USB debugging?</b> Use the arrows to reach <b>Always allow</b> and press {k("OK")}, then <b>Allow</b> and {k("OK")}.</li><li>On the computer, read the list and press Enter. Keep the phone plugged in until it says <b>ALL DONE</b>.</li><li>Launchpad’s Welcome screen appears on the phone. Follow it with the arrows and {k("OK")}.</li><li>Turn <b>USB debugging</b> off again, in the same place as step 1.</li></ol></li></ol>
<div class="side">{lid("launchpad-plain","Launchpad’s home screen, ready to use")}<p>This is what you’re heading for.</p></div></div></section>
<section class="help"><div class="in"><div><h2>If the phone isn’t found</h2><ul><li>Try another cable. Many only charge.</li><li>Use a USB port on the computer itself, not a hub.</li><li>Unlock the phone, unplug it and plug it back in.</li><li>If it asks what USB is for, choose <b>File transfer</b>.</li><li>On Windows, open Settings, Windows Update, Advanced options, Optional updates, and install anything about Android, ADB or Sonim.</li><li>On Ubuntu, let the kit add its USB setting when it offers.</li></ul></div>
<div><h2>Good to know</h2><ul><li>The kit never deletes anything on the phone, and it’s safe to run again.</li><li>To leave an app out, delete its file from the kit’s <b>apps</b> folder before you start.</li><li>To update, download the newest kit and run it. Your apps keep what’s saved in them.</li><li>To get your old home screen back, open Settings, Apps, Default apps, Home app.</li><li>Pigeon, the Signal app, isn’t in the kit yet because it’s an early version. <a data-link="pigeon">Get Pigeon</a></li><li>These apps come from this site and not from an app store. The source is on the <a href="{{p:about}}">licences page</a>.</li></ul></div></div></section>'''

def support():
    return f'''<section class="thanks"><div class="in"><div><h1>Buy me a coffee</h1><p class="lead">T9Tools is made by one person and tested on a real XP3+ 5G.</p><p>Every app is free, with no ads. If one of them made it easier to leave the smartphone at home, a coffee helps pay for the next one.</p><p class="act"><a class="btn" data-link="coffee">Buy me a coffee</a></p><p>No money to spare? Telling another XP3+ owner about T9Tools helps just as much.</p></div>{lid("tapedeck-day-play","A cassette playing in Tapedeck")}</div></section>'''

def about():
    return '''<section class="phead"><div class="in"><h1>Licences and source code</h1><p class="lead">T9Tools is made by riddlesdumbapps, on top of a lot of good open source work.</p></div></section>
<section class="legal"><div class="in"><h2>Source code</h2><p>These apps use code whose licence promises you the source. Ask for a copy, change it and share it under the same terms.</p><ul><li><b>Dumb Snake and Dumb Bricks</b> are GPL-3.0. <a href="https://github.com/riddlesdumbapps/riddlesdumbapps">Source on GitHub</a></li><li><b>Sidekick</b> includes a GPL voice engine. <a data-link="sidekickSource">Sidekick source</a></li><li><b>Pigeon</b> is AGPL-3.0, built on Signal-Android. <a data-link="pigeonSource">Pigeon source</a></li></ul>
<h2>Data, voices and fonts</h2><ul><li>Nutrition Buddy contains information from <a href="https://world.openfoodfacts.org">Open Food Facts</a>, made available under the Open Database License, and from USDA FoodData Central. Barcode reading uses ZXing (Apache 2.0).</li><li>Pocketbook reads receipts with Tesseract (Apache 2.0).</li><li>Tapedeck finds covers through MusicBrainz and the Cover Art Archive. Cover images belong to their owners.</li><li>This site uses Archivo and Jersey 10 (SIL Open Font License).</li></ul>
<h2>Who we aren’t</h2><p>T9Tools is independent. Sonim Technologies, Signal Messenger and Google don’t make, support or endorse it, and their names belong to them. Installing apps this way is your choice and your responsibility.</p>
<h2>Privacy</h2><p>This site has no ads, no trackers and no cookies. If you switch between the full site and the keypad version, your browser remembers that choice.</p></div></section>'''

def build_pages():
    P={'index':('T9Tools for the Sonim XP3+ 5G','A home screen and ten free apps for the Sonim XP3+ 5G flip phone. Made for real buttons, no touch screen needed.',home()),
    'apps':('All eleven T9Tools apps','Every T9Tools app for the Sonim XP3+ 5G.',apps()),
    'install':('How to upgrade your Sonim XP3+ 5G','Three steps to put T9Tools on a Sonim XP3+ 5G, with a computer and a USB cable.',install()),
    'support':('Buy me a coffee | T9Tools','Support the maker of T9Tools.',support()),
    'about':('Licences and source | T9Tools','Licences, source code and credits for T9Tools.',about()),
    'launchpad':('Launchpad for the Sonim XP3+ 5G','The only third-party launcher designed for the Sonim XP3+ 5G.',launchpad())}
    for a in APPS[1:]: P[a['id']]=(f"{a['name']} | T9Tools",a['line'],app(a))
    return P

NAV='''<a class="skip" href="#main">Skip to the page</a><header class="bar"><div class="in"><a class="logo" href="{p:index}"><i><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b></i>T9Tools</a><nav aria-label="Main"><a href="{p:launchpad}">Launchpad</a><a href="{p:apps}">Apps</a><a href="{p:install}">Upgrade</a><a href="{p:support}">Buy me a coffee</a></nav></div></header>'''
FOOT='''<footer><div class="in"><div><b>T9Tools</b><p>Made for the Sonim XP3+ 5G by riddlesdumbapps. Not connected with Sonim Technologies.</p></div><nav aria-label="Footer"><a href="{p:install}">How to upgrade</a><a href="{p:support}">Buy me a coffee</a><a href="{p:about}">Licences and source</a><a href="{p:keypad}">Keypad version</a></nav></div></footer>'''

def t9():
    L=[]
    order='123456789*0'
    rows=''.join(f'<a href="#{a["id"]}" data-k="{a["key"]}"><i>{a["key"]}</i><span>{a["name"]}<small>{E(a["tag"])}</small></span></a>' for a in APPS)
    for a in APPS:
        L.append(f'<section class="v" id="{a["id"]}"><h1>{a["name"]}</h1><p class="l">{E(a["line"])}</p><img src="../img/t9-{a["id"]}.webp" width="{T9W}" height="{T9H}" alt="" loading="lazy"><ul>{"".join(f"<li>{E(x)}</li>" for x in a["short"])}</ul><a href="#get">How to get it</a><a href="#home">All apps</a></section>')
    L.append('''<section class="v" id="get"><h1>How to upgrade</h1><p class="l">You need a computer and a USB cable that carries data.</p>
<h2>Now, on this phone</h2><ol><li>Open Settings, then About phone.</li><li>Press OK on Build number seven times.</li><li>Go Back, open System, then Developer options.</li><li>Turn on USB debugging.</li></ol><a href="#nodev">No Developer options?</a>
<h2>Then, on a computer</h2><p>Open this address:</p><p class="addr" id="addr">this same website</p><ol start="5"><li>Download the starter kit and run it.</li><li>Plug this phone in and press Allow.</li><li>Wait for ALL DONE.</li></ol><p>Your things stay on the phone, and your old home screen is one setting away.</p><a href="#home">All apps</a></section>
<section class="v" id="nodev"><h1>No Developer options?</h1><p>On the home screen dial</p><p class="addr">*#*#0701#*#*</p><p>Choose Open diag property, then try again. Other owners say this works.</p><p>If your workplace manages this phone, ask them first.</p><a href="#get">Back to the steps</a></section>
<section class="v" id="coffee"><h1>Buy me a coffee</h1><p class="l">T9Tools is free, with no ads. A coffee helps pay for the next app.</p><a data-link="coffee">Open the coffee page</a><p>It’s easier to pay on a computer or tablet. The link is on this same website there.</p><a href="#home">All apps</a></section>''')
    home=f'<section id="home"><h1>T9Tools</h1><p class="l">A new home screen and ten apps for this phone. Free, no ads, all buttons.</p><p class="hint">Press a number, or use the arrows and OK.</p><nav>{rows}<a class="go" href="#get" data-k="#"><i>#</i><span>How to upgrade</span></a></nav><a href="#coffee">Buy me a coffee</a><a href="../index.html?full=1" id="full">Full website</a><p class="fine">By riddlesdumbapps. Not connected with Sonim Technologies.</p></section>'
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
    for a in APPS: Image.open(f'screens/{a["screen"]}.png').convert('RGB').resize((T9W,T9H),Image.LANCZOS).save(f'docs/img/t9-{a["id"]}.webp',quality=78,method=6)
    for f in os.listdir('icons'): shutil.copy('icons/'+f,'docs/img/icon-'+f)
    for f,_,_ in PAPERS:
        m=Image.open(f'papers/paper_{f}.webp').convert('RGB');m.save(f'docs/img/paper-{f}.webp',quality=80);m.resize((150,267),Image.LANCZOS).save(f'docs/img/paper-{f}-s.webp',quality=80)
    shutil.copytree('static','docs/static');
    for f in ('t9.css','t9.js'): shutil.copy('t9/'+f,'docs/t9/'+f)
    open('docs/.nojekyll','w').close()
    open('docs/t9/index.html','w').write(t9())
    detect=open('detect.js').read()
    link=lambda s:re.sub(r'\{p:([a-z-]+)\}',lambda m:'t9/index.html?keypad=1' if m[1]=='keypad' else m[1]+'.html',s)
    for k,(t,d,b) in pages.items():
        nav=NAV.replace('{p:%s}">'%('apps' if k in BY and k!='launchpad' else k),'{p:%s}" aria-current="page">'%('apps' if k in BY and k!='launchpad' else k))
        open(f'docs/{k}.html','w').write(link(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><script>{detect}</script><title>{E(t)}</title><meta name="description" content="{E(d)}"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#ffc91f"><link rel="icon" href="img/icon-launchpad.png"><link rel="preload" href="static/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="static/site.css"></head><body>{nav}<main id="main">{b}</main>{FOOT}<script src="static/config.js"></script><script src="static/site.js"></script></body></html>'))
    # Private preview: every page inside one document, so it can be shown as an artifact
    shutil.copytree('docs','preview')
    for k in pages: os.remove(f'preview/{k}.html')
    hl=lambda s:re.sub(r'\{p:([a-z-]+)\}',lambda m:'#home' if m[1]=='index' else '#'+m[1],s)
    views=''.join(f'<div class="view" data-view="{"home" if k=="index" else k}"{"" if k=="index" else " hidden"}>{b}</div>' for k,(t,d,b) in pages.items())
    kp='<div class="view" data-view="keypad" hidden><section class="phead"><div class="in"><h1>The keypad version</h1><p class="lead">Your XP3+ 5G gets this by itself. Click inside, then use the arrows, Enter and number keys.</p></div></section><section class="kp"><iframe title="Keypad version" data-src="t9/index.html" width="320" height="569"></iframe></section></div>'
    open('preview/index.html','w').write(hl(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>T9Tools website</title><meta name="claude:search" content="Website for T9Tools, a set of free keypad apps for the Sonim XP3+ 5G flip phone. Visitors press keys on a drawn flip phone to see each app, read how to install them, and look at the Launchpad home screen in five looks. Bold yellow, white and black. Also called a landing page or product site."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="static/site.css"></head><body data-preview>{NAV}<main id="main">{views}{kp}</main>{FOOT}<script src="static/config.js"></script><script src="static/site.js"></script></body></html>'))
if __name__=='__main__': main()
