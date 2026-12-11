// Screenshot a page of the built site with headless Chrome, to check the look
// before publishing. Needs Node 22 or later and Google Chrome; no packages.
//
// usage: node tools/screenshot.mjs <url> <out.png> <width> <height> [selector] [scale]
//   selector  scroll to the first element matching it (e.g. "article pre")
//   scale     2 for a sharp phone picture
//
// Prints the page's scroll width (more than the window's width means the page
// scrolls sideways), the body text size, and whether the diagram font loaded.
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [url, out, width, height, selector = '', scale = '1'] = process.argv.slice(2);
const port = 9400 + Math.floor(Math.random() * 400);
const chrome = spawn('google-chrome', ['--headless=new', '--disable-gpu', '--hide-scrollbars',
  `--remote-debugging-port=${port}`, `--window-size=${width},${height}`, 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

let ws;
for (let i = 0; i < 60 && !ws; i++) {
  try {
    const targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
    const page = targets.find((t) => t.type === 'page');
    if (page) ws = new WebSocket(page.webSocketDebuggerUrl);
  } catch {}
  if (!ws) await sleep(250);
}
await new Promise((resolve) => ws.addEventListener('open', resolve));

let id = 0;
const pending = new Map();
ws.addEventListener('message', (event) => {
  const message = JSON.parse(event.data);
  if (message.id && pending.has(message.id)) {
    pending.get(message.id)(message);
    pending.delete(message.id);
  }
});
const send = (method, params = {}) => new Promise((resolve) => {
  const i = ++id;
  pending.set(i, resolve);
  ws.send(JSON.stringify({ id: i, method, params }));
});
const evaluate = async (expression) =>
  (await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true })).result?.result?.value;

await send('Emulation.setDeviceMetricsOverride', { width: +width, height: +height, deviceScaleFactor: +scale, mobile: +width < 600 });
await send('Page.enable');
await send('Page.navigate', { url });
await sleep(2500);
if (selector) {
  const found = await evaluate(`(() => { const el = document.querySelector(${JSON.stringify(selector)}); if (!el) return false; el.scrollIntoView({ block: 'start' }); window.scrollBy(0, -90); return true; })()`);
  if (!found) console.log(`no element matches ${selector}`);
  await sleep(600);
}
const info = await evaluate(`(async () => { await document.fonts.ready; return {
  scrollWidth: document.documentElement.scrollWidth,
  windowWidth: window.innerWidth,
  bodyText: getComputedStyle(document.querySelector('.md-content .md-typeset')).fontSize,
  diagramFont: document.fonts.check('12px "DejaVu Sans Mono Web"') } })()`);
console.log(out.split('/').pop(), JSON.stringify(info));
const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
ws.close();
chrome.kill();
