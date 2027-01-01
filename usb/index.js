/* The "Install T9Tools" button on get.html. It talks to the phone over USB from Chrome or Edge (WebUSB),
   installs T9Tools.apk from this same website, and lets T9Tools install other apps. Nothing else is changed. */
import {Adb, AdbDaemonTransport} from '@yume-chan/adb';
import {AdbDaemonWebUsbDeviceManager, AdbDaemonWebUsbDevice} from '@yume-chan/adb-daemon-webusb';
import AdbWebCredentialStore from '@yume-chan/adb-credential-web';

const PKG = 'com.t9tools.updater';
const box = document.getElementById('usb');
const go = box.querySelector('#usbgo'), say = box.querySelector('#usbsay'), bar = box.querySelector('progress');
const manager = AdbDaemonWebUsbDeviceManager.BROWSER;
let busy = false, adb = null, anyModel = false;

class Stop extends Error {}
function show(title, text, kind = '') {
  box.dataset.state = kind;
  say.replaceChildren();
  const b = document.createElement('b'), p = document.createElement('p');
  b.textContent = title; p.textContent = text; say.append(b, p);
}
function progress(v) { bar.hidden = v === null; if (v !== null) bar.value = v; }

const shell = (...args) => adb.subprocess.noneProtocol.spawnWaitText(args).then(s => s.trim());

async function download() {
  let r;
  try { r = await fetch(box.dataset.apk, {cache: 'no-cache'}); } catch { r = null; }
  if (!r || !r.ok) throw new Stop('T9Tools couldn’t be downloaded. Check this device’s internet, then try again.');
  const file = new Uint8Array(await r.arrayBuffer());
  const hash = [...new Uint8Array(await crypto.subtle.digest('SHA-256', file))].map(x => x.toString(16).padStart(2, '0')).join('');
  if (hash !== box.dataset.sha) throw new Stop('The download wasn’t complete, or this page is out of date. Reload the page and try again.');
  return file;
}

async function install(file) {
  const p = await adb.subprocess.noneProtocol.spawn(['cmd', 'package', 'install', '-r', '-S', String(file.length)]);
  let out = '';
  const text = new TextDecoder();
  const read = (async () => { const r = p.output.getReader(); for (;;) { const {done, value} = await r.read(); if (done) return; out += text.decode(value, {stream: true}); } })();
  const w = p.stdin.getWriter();
  try {
    for (let i = 0; i < file.length; i += 16384) { await w.write(file.subarray(i, i + 16384)); progress(.4 + .4 * i / file.length); }
  } catch { /* the phone stopped early: its answer below says why */ }
  await read;
  if (/Success/.test(out)) return;
  if (/VERSION_DOWNGRADE/.test(out)) return;   // a newer T9Tools is already there
  if (/UPDATE_INCOMPATIBLE|SIGNATURE/.test(out)) throw new Stop('The phone has another app called T9Tools from someone else. Remove it in Settings, Apps, then try again.');
  if (/INSUFFICIENT_STORAGE|not enough space/i.test(out)) throw new Stop('The phone is out of space. Remove something, then try again.');
  if (/USER_RESTRICTED|BLOCKED|ABORTED|POLICY/i.test(out)) throw new Stop('The phone refused the app. If a workplace manages this phone, ask them first. The phone said: ' + out.trim().slice(0, 160));
  throw new Stop('The phone refused the app. It said: ' + (out.trim().slice(0, 200) || 'nothing'));
}

function explain(e) {
  if (e instanceof Stop) return e.message;
  if (e instanceof AdbDaemonWebUsbDevice.DeviceBusyError) return 'Another program is using the phone. Close other phone tools, such as the starter kit or Android Studio, unplug the phone, plug it back in and try again.';
  if (e && e.name === 'SecurityError') return 'This computer wouldn’t let the browser use the phone. On Windows, see the driver step below. On Ubuntu, run the starter kit once to add its USB setting. Or try another computer.';
  return 'The phone stopped answering. Unplug it, plug it back in, keep it open and try again. (' + String(e && e.message || e).slice(0, 120) + ')';
}

async function run() {
  if (busy) return;
  busy = true; go.disabled = true;
  let device;
  try {
    device = await manager.requestDevice();
    if (!device) { show('No phone chosen', 'If the list was empty, check that USB debugging is on, try another cable, then press the button again.', 'bad'); return; }
    show('Look at the phone', 'It asks “Allow USB debugging?” Use the arrows to reach Allow and press OK.', 'wait'); progress(.1);
    const connection = await device.connect();
    const transport = await AdbDaemonTransport.authenticate({serial: device.serial, connection, credentialStore: new AdbWebCredentialStore('T9Tools')});
    adb = new Adb(transport);
    show('Installing', 'Keep the phone plugged in.', 'wait'); progress(.25);
    const who = await shell('getprop', 'ro.product.manufacturer') + ' ' + await shell('getprop', 'ro.product.model');
    if (!/sonim|X320/i.test(who) && !anyModel) {
      anyModel = true;
      show('Is this the right phone?', 'This phone calls itself “' + who.trim() + '”. T9Tools is made for the Sonim XP3+ 5G. To install it here anyway, press the button again.', 'bad'); return;
    }
    const file = await download(); progress(.4);
    await install(file); progress(.85);
    // Sonim hides the "Install unknown apps" list, so the permission is given here.
    await shell('appops', 'set', PKG, 'REQUEST_INSTALL_PACKAGES', 'allow');
    const allowed = /allow/.test(await shell('appops', 'get', PKG, 'REQUEST_INSTALL_PACKAGES'));
    await shell('monkey', '-p', PKG, '-c', 'android.intent.category.LAUNCHER', '1').catch(() => {});
    progress(1);
    show('Done. T9Tools is on the phone', (allowed ? '' : 'The phone will ask you to allow T9Tools to install apps. ') + 'You can unplug it now. Choose your apps in T9Tools, on the phone. Then turn USB debugging off again.', 'ok');
    go.textContent = 'Install on another phone'; anyModel = false;
  } catch (e) { console.error(e); show('That didn’t work', explain(e), 'bad'); }
  finally {
    const a = adb; adb = null; busy = false; go.disabled = false;
    if (box.dataset.state !== 'ok') progress(null);
    try { if (a) await a.close(); } catch {}
    try { if (device && device.raw.opened) await device.raw.close(); } catch {}
  }
}

if (!manager) {
  go.hidden = true;
  show('This browser can’t reach the phone', 'Open this page in Chrome on an Android phone or tablet, or in Chrome or Edge on a computer. iPhones, iPads, Safari and Firefox can’t do it.', 'bad');
} else go.addEventListener('click', run);
