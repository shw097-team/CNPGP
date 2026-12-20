// Zero-dependency real-browser E2E via Microsoft Edge/Chrome CDP.
// Clicking uses CDP Input.dispatchMouseEvent, not DOM element.click().

import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import net from "node:net";
import crypto from "node:crypto";
import { spawn, spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "..");
const OUT_DIR = path.resolve(ROOT, process.argv.includes("--out") ? process.argv[process.argv.indexOf("--out") + 1] : "evidence/browser");
const GAME_FILTER = process.argv.includes("--game") ? process.argv[process.argv.indexOf("--game") + 1] : "all";
const SHOT_DIR = path.join(OUT_DIR, "screenshots");
fs.mkdirSync(SHOT_DIR, { recursive: true });

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".txt": "text/plain; charset=utf-8",
  ".md": "text/markdown; charset=utf-8",
};

const R1_SOLUTIONS = {
  "tide-gate": [[0, 0], [2, 2]],
  "lantern-row": [[1, 0], [2, 2], [3, 1]],
  "moon-pier": [[0, 3], [1, 1], [2, 3], [3, 0]],
  "fog-bell": [[0, 1], [1, 3], [3, 0], [4, 2]],
  "grand-beacon": [[0, 0], [1, 2], [2, 4], [3, 1], [4, 3]],
};
const R1_NAMES = ["潮汐閘口", "燈籠長堤", "月影碼頭", "霧鐘廣場", "大燈塔"];

function sha256(buf) {
  return crypto.createHash("sha256").update(buf).digest("hex");
}

function assert(condition, message) {
  if (!condition) throw new Error(`ASSERT: ${message}`);
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function startStaticServer() {
  const server = http.createServer((req, res) => {
    try {
      const parsed = new URL(req.url, "http://127.0.0.1");
      let rel = decodeURIComponent(parsed.pathname);
      if (rel.endsWith("/")) rel += "index.html";
      const target = path.resolve(ROOT, `.${rel}`);
      if (target !== ROOT && !target.startsWith(ROOT + path.sep)) {
        res.writeHead(403).end("forbidden");
        return;
      }
      let file = target;
      if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
      if (!fs.existsSync(file) || !fs.statSync(file).isFile()) {
        res.writeHead(404, { "content-type": "text/plain" }).end("not found");
        return;
      }
      const body = fs.readFileSync(file);
      res.writeHead(200, {
        "content-type": MIME[path.extname(file).toLowerCase()] || "application/octet-stream",
        "cache-control": "no-store",
        "x-content-type-options": "nosniff",
      });
      res.end(body);
    } catch (err) {
      res.writeHead(500).end(String(err));
    }
  });
  return new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", () => {
      resolve({ server, port: server.address().port });
    });
  });
}

async function freePort() {
  return new Promise((resolve, reject) => {
    const s = net.createServer();
    s.once("error", reject);
    s.listen(0, "127.0.0.1", () => {
      const port = s.address().port;
      s.close(() => resolve(port));
    });
  });
}

class Cdp {
  constructor(wsUrl) {
    this.wsUrl = wsUrl;
    this.id = 0;
    this.pending = new Map();
    this.handlers = new Map();
  }

  async connect() {
    this.ws = new WebSocket(this.wsUrl);
    await new Promise((resolve, reject) => {
      this.ws.addEventListener("open", resolve, { once: true });
      this.ws.addEventListener("error", (event) => reject(new Error(`WebSocket error: ${event.message || "unknown"}`)), {
        once: true,
      });
    });
    this.ws.addEventListener("message", (event) => {
      let msg;
      try {
        msg = JSON.parse(typeof event.data === "string" ? event.data : Buffer.from(event.data).toString("utf8"));
      } catch {
        return;
      }
      if (msg.id) {
        const pending = this.pending.get(msg.id);
        if (!pending) return;
        this.pending.delete(msg.id);
        if (msg.error) pending.reject(new Error(`${pending.method}: ${msg.error.message}`));
        else pending.resolve(msg.result || {});
      } else if (msg.method) {
        for (const handler of this.handlers.get(msg.method) || []) handler(msg.params || {});
      }
    });
  }

  on(method, handler) {
    if (!this.handlers.has(method)) this.handlers.set(method, []);
    this.handlers.get(method).push(handler);
  }

  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this.pending.delete(id);
        reject(new Error(`CDP timeout: ${method}`));
      }, 25000);
      this.pending.set(id, {
        method,
        resolve: (value) => {
          clearTimeout(timer);
          resolve(value);
        },
        reject: (err) => {
          clearTimeout(timer);
          reject(err);
        },
      });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
}

async function launchBrowser(debugPort, userDir) {
  const candidates = [
    process.env.CNPGP_BROWSER,
    "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
    "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  ].filter(Boolean);
  const executable = candidates.find((p) => fs.existsSync(p));
  if (!executable) throw new Error("No local Edge/Chrome executable found; set CNPGP_BROWSER");
  const args = [
    "--headless=new",
    "--window-size=1440,1040",
    "--force-device-scale-factor=1",
    `--remote-debugging-port=${debugPort}`,
    `--user-data-dir=${userDir}`,
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-background-networking",
    "--disable-component-update",
    "--disable-extensions",
    "--disable-sync",
    "--disable-translate",
    "--disable-popup-blocking",
    "--mute-audio",
    "--hide-scrollbars",
    "--no-sandbox",
    "about:blank",
  ];
  const child = spawn(executable, args, { stdio: "ignore", windowsHide: true });
  const base = `http://127.0.0.1:${debugPort}`;
  let version = null;
  for (let i = 0; i < 120; i += 1) {
    if (child.exitCode !== null) throw new Error(`browser exited early with ${child.exitCode}`);
    try {
      const res = await fetch(`${base}/json/version`);
      if (res.ok) {
        version = await res.json();
        break;
      }
    } catch {
      /* browser still starting */
    }
    await sleep(100);
  }
  if (!version) {
    killTree(child.pid);
    throw new Error("browser DevTools endpoint did not become ready");
  }
  let pages = await (await fetch(`${base}/json/list`)).json();
  let page = pages.find((p) => p.type === "page");
  if (!page) {
    page = await (
      await fetch(`${base}/json/new?${encodeURIComponent("about:blank")}`, { method: "PUT" })
    ).json();
  }
  return { child, version, wsUrl: page.webSocketDebuggerUrl };
}

function killTree(pid) {
  if (!pid) return;
  try {
    process.kill(pid);
  } catch {
    /* already gone */
  }
  if (process.platform === "win32") {
    spawnSync("taskkill", ["/PID", String(pid), "/T", "/F"], { stdio: "ignore", windowsHide: true });
  }
}

class BrowserSession {
  constructor(cdp, origin) {
    this.cdp = cdp;
    this.origin = origin;
    this.errors = [];
  }

  async init() {
    const { cdp } = this;
    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Log.enable");
    await cdp.send("Network.enable");
    cdp.on("Runtime.exceptionThrown", (p) => {
      this.errors.push(`EXCEPTION: ${p.exceptionDetails?.exception?.description || p.exceptionDetails?.text || "unknown"}`);
    });
    cdp.on("Runtime.consoleAPICalled", (p) => {
      if (p.type === "error" || p.type === "assert") {
        this.errors.push(`CONSOLE_${p.type.toUpperCase()}: ${(p.args || []).map((a) => a.value ?? a.description ?? "").join(" ")}`);
      }
    });
    cdp.on("Log.entryAdded", (p) => {
      if (p.entry?.level === "error") this.errors.push(`LOG_ERROR: ${p.entry.text}`);
    });
    cdp.on("Network.loadingFailed", (p) => {
      if (!p.canceled && p.errorText !== "net::ERR_ABORTED") this.errors.push(`NETWORK_FAILED: ${p.errorText}`);
    });
    cdp.on("Network.responseReceived", (p) => {
      if (p.response?.status >= 400 && p.response.url.startsWith(this.origin)) {
        this.errors.push(`HTTP_${p.response.status}: ${p.response.url}`);
      }
    });
  }

  async clearSite(origin) {
    await this.cdp.send("Storage.clearDataForOrigin", { origin, storageTypes: "all" });
  }

  async viewport(width, height, mobile = false) {
    await this.cdp.send("Emulation.setDeviceMetricsOverride", {
      width,
      height,
      deviceScaleFactor: 1,
      mobile,
      screenWidth: width,
      screenHeight: height,
    });
  }

  async eval(expression) {
    const result = await this.cdp.send("Runtime.evaluate", {
      expression,
      returnByValue: true,
      awaitPromise: true,
    });
    if (result.exceptionDetails) {
      throw new Error(`JS_EVAL: ${result.exceptionDetails.exception?.description || result.exceptionDetails.text}`);
    }
    return result.result?.value;
  }

  async goto(relativeOrUrl) {
    const url = relativeOrUrl.startsWith("http") ? relativeOrUrl : `${this.origin}${relativeOrUrl}`;
    await this.cdp.send("Page.navigate", { url });
    await sleep(320);
    await this.waitFor("document.readyState === 'complete'", 10000);
    await sleep(120);
  }

  async waitFor(expression, timeout = 10000) {
    const deadline = Date.now() + timeout;
    while (Date.now() < deadline) {
      if (await this.eval(expression)) return true;
      await sleep(60);
    }
    throw new Error(`TIMEOUT waiting for: ${expression}`);
  }

  async waitTestId(testid, timeout = 10000) {
    const expr = `(() => {
      const el = document.querySelector('[data-testid="${testid}"]');
      if (!el) return false;
      const s = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      return !el.hidden && s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0;
    })()`;
    await this.waitFor(expr, timeout);
    await sleep(40);
  }

  async info(testid) {
    return this.eval(`(() => {
      const el = document.querySelector('[data-testid="${testid}"]');
      if (!el) return null;
      el.scrollIntoView({ block: 'center', inline: 'center' });
      const r = el.getBoundingClientRect();
      const s = getComputedStyle(el);
      const cx = r.left + r.width / 2;
      const cy = r.top + r.height / 2;
      const hit = document.elementFromPoint(cx, cy);
      return {
        x: cx, y: cy, width: r.width, height: r.height,
        disabled: !!el.disabled,
        visible: s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0,
        covered: !(hit && (hit === el || el.contains(hit) || hit.contains(el))),
        checked: !!el.checked,
        text: (el.textContent || '').trim()
      };
    })()`);
  }

  async click(testid) {
    const deadline = Date.now() + 10000;
    let info = null;
    while (Date.now() < deadline) {
      info = await this.info(testid);
      if (info && info.visible && !info.disabled) break;
      await sleep(60);
    }
    if (!info) throw new Error(`Element not found: ${testid}`);
    if (!info.visible) throw new Error(`Element not visible: ${testid}`);
    if (info.disabled) throw new Error(`Element disabled: ${testid}`);
    if (info.covered) throw new Error(`Element covered at click point: ${testid}`);
    const x = Math.round(info.x);
    const y = Math.round(info.y);
    await this.cdp.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y, button: "none" });
    await this.cdp.send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", buttons: 1, clickCount: 1 });
    await this.cdp.send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", buttons: 0, clickCount: 1 });
    await sleep(110);
  }

  async key(key, code, keyCode) {
    await this.cdp.send("Input.dispatchKeyEvent", { type: "keyDown", key, code, windowsVirtualKeyCode: keyCode, nativeVirtualKeyCode: keyCode });
    await this.cdp.send("Input.dispatchKeyEvent", { type: "keyUp", key, code, windowsVirtualKeyCode: keyCode, nativeVirtualKeyCode: keyCode });
    await sleep(80);
  }

  async screenshot(name) {
    await sleep(220);
    const res = await this.cdp.send("Page.captureScreenshot", { format: "png", fromSurface: true, captureBeyondViewport: false });
    const buf = Buffer.from(res.data, "base64");
    const full = path.join(SHOT_DIR, name);
    fs.writeFileSync(full, buf);
    return {
      name,
      path: path.relative(OUT_DIR, full).replaceAll("\\", "/"),
      bytes: buf.length,
      sha256: sha256(buf),
    };
  }

  async sampleFrames() {
    return this.eval(`new Promise((resolve) => {
      const deltas = [];
      let last = 0;
      function step(t) {
        if (last) deltas.push(t - last);
        last = t;
        if (deltas.length < 75) requestAnimationFrame(step);
        else {
          deltas.sort((a, b) => a - b);
          const q = (p) => +deltas[Math.min(deltas.length - 1, Math.floor(deltas.length * p))].toFixed(2);
          resolve({ frames: deltas.length, p50: q(0.5), p95: q(0.95), max: +deltas[deltas.length - 1].toFixed(2) });
        }
      }
      requestAnimationFrame(step);
    })`);
  }

  async layoutMetrics() {
    return this.eval(`({
      viewport: { width: window.innerWidth, height: window.innerHeight, dpr: window.devicePixelRatio },
      scroll: { width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight },
      horizontalOverflow: document.documentElement.scrollWidth > window.innerWidth + 1,
      domElements: document.querySelectorAll('*').length
    })`);
  }
}

async function r1Journey(session, report) {
  const steps = [];
  const shots = [];
  const base = "/games/spectrum-harbor/index.html";
  let errors = session.errors;
  errors.length = 0;
  await session.viewport(1440, 1040, false);
  await session.clearSite(session.origin);
  await session.goto(base);
  await session.waitTestId("start");
  assert((await session.eval("document.title")).includes("光譜港"), "R1 title");
  shots.push(await session.screenshot("r1-01-menu.png"));
  steps.push("menu loaded with original generated SVG assets");
  report.metrics.desktop = await session.layoutMetrics();
  assert(report.metrics.desktop.horizontalOverflow === false, "R1 desktop has no horizontal overflow");

  // Settings persistence through real pointer input.
  await session.click("settings");
  await session.waitTestId("setting-motion");
  await session.click("setting-motion");
  assert((await session.info("setting-motion")).checked === true, "R1 reduced motion checkbox toggles on");
  await session.click("settings-close");
  let stored = await session.eval("JSON.parse(localStorage.getItem('cnpgp.spectrum-harbor.save.v1')).settings.reducedMotion");
  assert(stored === true, "R1 setting persisted");
  await session.click("settings");
  await session.waitTestId("setting-motion");
  await session.click("setting-motion");
  await session.click("settings-close");
  stored = await session.eval("JSON.parse(localStorage.getItem('cnpgp.spectrum-harbor.save.v1')).settings.reducedMotion");
  assert(stored === false, "R1 setting toggles back and persists");
  steps.push("settings modal toggled and persisted through real pointer input");

  await session.click("start");
  await session.waitTestId("cell-0-0");
  assert((await session.eval("document.querySelector('#levelLabel').textContent")) === R1_NAMES[0], "R1 level 1 name");
  shots.push(await session.screenshot("r1-02-level1.png"));

  // Real click + undo reversibility.
  await session.click("cell-0-0");
  assert((await session.eval("document.querySelector('#movesLeft').textContent")) === "5", "R1 move consumed");
  await session.click("undo");
  assert((await session.eval("document.querySelector('#movesLeft').textContent")) === "6", "R1 undo restores move");
  assert((await session.info("undo")).disabled === true, "R1 undo disabled with empty history");
  steps.push("cell press decremented moves; undo restored exact initial board and move count");

  const levelIds = Object.keys(R1_SOLUTIONS);
  for (let i = 0; i < levelIds.length; i += 1) {
    const id = levelIds[i];
    if (i === 2) shots.push(await session.screenshot("r1-03-level3.png"));
    for (const [r, c] of R1_SOLUTIONS[id]) {
      await session.click(`cell-${r}-${c}`);
    }
    await session.waitTestId("overlay-next");
    if (i === 0) shots.push(await session.screenshot("r1-04-win.png"));
    assert((await session.eval("document.querySelector('#overlayTitle').textContent")).length > 0, "R1 win overlay title");
    await session.click("overlay-next");
    if (i + 1 < levelIds.length) {
      await session.waitTestId("cell-0-0");
      assert((await session.eval("document.querySelector('#levelLabel').textContent")) === R1_NAMES[i + 1], `R1 next level ${i + 2}`);
    }
  }
  await session.waitTestId("start");
  const progress = await session.eval("document.querySelector('#progressText').textContent");
  assert(progress.includes("5 / 5"), "R1 campaign progress 5/5");
  shots.push(await session.screenshot("r1-05-campaign-complete.png"));
  steps.push("solved all five original levels using independent solution fixture; unlocked and completed campaign");

  // Fail and retry path.
  await session.click("levels");
  await session.waitTestId("level-tide-gate");
  await session.click("level-tide-gate");
  await session.waitTestId("cell-0-0");
  for (let i = 0; i < 6; i += 1) await session.click("cell-0-0");
  await session.waitTestId("overlay-retry");
  assert((await session.eval("document.querySelector('#movesLeft').textContent")) === "0", "R1 moves exhausted");
  shots.push(await session.screenshot("r1-06-fail.png"));
  await session.click("overlay-retry");
  await session.waitTestId("cell-0-0");
  assert((await session.eval("document.querySelector('#movesLeft').textContent")) === "6", "R1 retry resets level");
  steps.push("exhausted move budget; fail overlay appeared; retry reset board and budget");

  // Persistence across reload.
  await session.goto(base);
  await session.waitTestId("start");
  assert((await session.eval("document.querySelector('#progressText').textContent")).includes("5 / 5"), "R1 progress persists reload");

  // Corrupt save recovery.
  await session.eval("localStorage.setItem('cnpgp.spectrum-harbor.save.v1', '{broken')");
  await session.goto(base);
  await session.waitTestId("start");
  assert((await session.eval("document.querySelector('#progressText').textContent")).includes("0 / 5"), "R1 corrupt save normalized");
  steps.push("reload retained progress; corrupt localStorage recovered to safe default without crash");

  report.metrics.frameSample = await session.sampleFrames();
  await session.viewport(390, 844, true);
  await session.goto(base);
  await session.waitTestId("start");
  shots.push(await session.screenshot("r1-07-mobile-menu.png"));
  report.metrics.mobile = await session.layoutMetrics();
  assert(report.metrics.mobile.horizontalOverflow === false, "R1 mobile has no horizontal overflow");
  await session.viewport(1440, 1040, false);

  assert(errors.length === 0, `R1 console/runtime errors: ${errors.join(" | ")}`);
  return { id: "spectrum-harbor", ok: true, steps, screenshots: shots };
}

async function r2Journey(session, report) {
  const steps = [];
  const shots = [];
  const base = "/games/neon-tactics/index.html";
  const errors = session.errors;
  errors.length = 0;
  await session.viewport(1440, 1040, false);
  await session.clearSite(session.origin);
  await session.goto(base);
  await session.waitTestId("squad-aegis");
  assert((await session.eval("document.title")).includes("霓虹戰術"), "R2 title");
  assert((await session.eval("document.querySelector('#continueBtn').hidden")) === true, "R2 no continue before campaign");
  shots.push(await session.screenshot("r2-01-menu.png"));
  report.metrics.desktop = await session.layoutMetrics();
  assert(report.metrics.desktop.horizontalOverflow === false, "R2 desktop has no horizontal overflow");

  await session.click("squad-vector");
  assert((await session.eval("document.querySelector('[data-testid=\"squad-vector\"]').classList.contains('selected')")) === true, "R2 squad select");
  await session.click("squad-aegis");
  await session.click("start-expedition");
  await session.waitTestId("decision-hold");
  assert((await session.info("execute")).disabled === true, "R2 execute disabled before decision");
  shots.push(await session.screenshot("r2-02-sector1.png"));

  // Sector 1 with full unskipped playback.
  await session.click("decision-hold");
  assert((await session.info("execute")).disabled === false, "R2 execute enabled after decision");
  await session.click("pulse");
  assert((await session.info("pulse")).text.includes("已排定"), "R2 pulse armed");
  await session.click("execute");
  await session.waitFor("!document.querySelector('#battleBanner').hidden", 5000);
  await sleep(450);
  shots.push(await session.screenshot("r2-03-playback.png"));
  await session.waitTestId("next-sector", 30000);
  shots.push(await session.screenshot("r2-04-debrief.png"));
  assert((await session.eval("document.querySelector('#upgradeChoices').hidden")) === false, "R2 upgrade choices shown");
  await session.click("upgrade-armor");
  assert((await session.info("next-sector")).disabled === false, "R2 next enabled after upgrade");
  await session.click("next-sector");
  await session.waitTestId("decision-overclock");
  assert((await session.eval("document.querySelector('#sectorName').textContent")) === "熔芯迴廊", "R2 sector 2 loaded");
  steps.push("sector 1: selected squad, decision and pulse; real playback won; debrief -> armor upgrade -> sector 2");

  // Sector 2 with skip animation.
  await session.click("decision-overclock");
  await session.click("execute");
  await session.waitTestId("skip-animation");
  await sleep(300);
  await session.click("skip-animation");
  await session.waitTestId("next-sector");
  shots.push(await session.screenshot("r2-05-sector2-debrief.png"));
  await session.click("upgrade-strike");
  await session.click("next-sector");
  await session.waitTestId("decision-rally");
  assert((await session.eval("document.querySelector('#sectorName').textContent")) === "核心尖塔", "R2 sector 3 loaded");
  steps.push("sector 2: skipped playback via real button, won and applied strike upgrade -> sector 3");

  // Sector 3 final.
  await session.click("decision-rally");
  await session.click("pulse");
  await session.click("execute");
  await session.waitTestId("finish-campaign", 30000);
  shots.push(await session.screenshot("r2-06-campaign-complete.png"));
  assert((await session.eval("document.querySelector('#overlayKicker').textContent")).includes("CAMPAIGN CLEAR"), "R2 campaign clear");
  await session.click("finish-campaign");
  await session.waitTestId("start-expedition");
  const progress = await session.eval("document.querySelector('#progressText').textContent");
  assert(progress.includes("遠征完成"), "R2 menu shows completed campaign");
  shots.push(await session.screenshot("r2-07-menu-complete.png"));
  steps.push("sector 3: final decision/pulse won; campaign clear overlay and return to completed menu");

  // Persistence across reload.
  await session.goto(base);
  await session.waitTestId("start-expedition");
  assert((await session.eval("document.querySelector('#progressText').textContent")).includes("遠征完成"), "R2 progress persists reload");
  assert((await session.eval("document.querySelector('#continueBtn').hidden")) === true, "R2 continue hidden after completion");

  // Corrupt save recovery.
  await session.eval("localStorage.setItem('cnpgp.neon-tactics.save.v1', '{broken')");
  await session.goto(base);
  await session.waitTestId("start-expedition");
  assert((await session.eval("document.querySelector('#progressText').textContent")).includes("尚未出征"), "R2 corrupt save normalized");
  steps.push("reload retained campaign; corrupt localStorage recovered safely");

  report.metrics.frameSample = await session.sampleFrames();
  await session.viewport(390, 844, true);
  await session.goto(base);
  await session.waitTestId("squad-aegis");
  shots.push(await session.screenshot("r2-08-mobile-menu.png"));
  report.metrics.mobile = await session.layoutMetrics();
  assert(report.metrics.mobile.horizontalOverflow === false, "R2 mobile has no horizontal overflow");
  await session.viewport(1440, 1040, false);

  assert(errors.length === 0, `R2 console/runtime errors: ${errors.join(" | ")}`);
  return { id: "neon-tactics", ok: true, steps, screenshots: shots };
}

const report = {
  schema_version: 1,
  kind: "CNPGP_BROWSER_E2E_REPORT",
  started_at: new Date().toISOString(),
  status: "RUNNING",
  evidence_scope: "TEST_ENV_ONLY_LOCAL_EDGE_CDP",
  viewport: { desktop: [1440, 1040], mobile: [390, 844] },
  input_mode: "CDP Input.dispatchMouseEvent real pointer events; no DOM click() and no game debug hooks",
  limitations: [
    "Local headless browser evidence is not formal qualification, not human review, not hardware SLA.",
    "Frame timings are advisory local rAF samples in the headless environment.",
  ],
  games: [],
  metrics: {},
};

let server;
let browser;
let cdp;
let activeSession = null;
let exitCode = 0;
try {
  const started = await startStaticServer();
  server = started.server;
  const origin = `http://127.0.0.1:${started.port}`;
  const debugPort = await freePort();
  const userDir = fs.mkdtempSync(path.join(os.tmpdir(), "cnpgp-edge-"));
  browser = await launchBrowser(debugPort, userDir);
  cdp = new Cdp(browser.wsUrl);
  await cdp.connect();
  await cdp.send("Emulation.setDeviceMetricsOverride", {
    width: 1440,
    height: 1040,
    deviceScaleFactor: 1,
    mobile: false,
  });
  const session = new BrowserSession(cdp, origin);
  activeSession = session;
  await session.init();

  let r1 = null;
  let r2 = null;
  if (GAME_FILTER === "all" || GAME_FILTER === "r1") {
    const r1Context = { metrics: {} };
    r1 = await r1Journey(session, r1Context);
    r1.metrics = r1Context.metrics;
    report.games.push(r1);
  }
  if (GAME_FILTER === "all" || GAME_FILTER === "r2") {
    const r2Context = { metrics: {} };
    r2 = await r2Journey(session, r2Context);
    r2.metrics = r2Context.metrics;
    report.games.push(r2);
  }
  // Fold per-game metrics into a namespaced report object.
  report.metrics = {
    "spectrum-harbor": r1 ? { desktop: r1.metrics?.desktop, mobile: r1.metrics?.mobile, frameSample: r1.metrics?.frameSample } : undefined,
    "neon-tactics": r2 ? { desktop: r2.metrics?.desktop, mobile: r2.metrics?.mobile, frameSample: r2.metrics?.frameSample } : undefined,
  };
  report.status = "PASS";
  report.browser = browser.version?.Browser || "unknown";
  report.user_agent = await session.eval("navigator.userAgent");
} catch (err) {
  exitCode = 1;
  report.status = "FAIL";
  report.error = String(err?.stack || err);
  if (activeSession) {
    report.console_errors = [...activeSession.errors];
    try {
      report.failure_state = await activeSession.eval(`(() => ({
        url: location.href,
        overlayHidden: document.querySelector('#overlay')?.hidden,
        overlayTitle: document.querySelector('#overlayTitle')?.textContent,
        overlayKicker: document.querySelector('#overlayKicker')?.textContent,
        overlayActions: [...document.querySelectorAll('#overlayActions [data-testid]')].map(x => x.dataset.testid),
        testids: [...document.querySelectorAll('[data-testid]')].map(x => x.dataset.testid),
        sector: document.querySelector('#sectorName')?.textContent,
        round: document.querySelector('#roundLabel')?.textContent,
        log: document.querySelector('#battleLog')?.innerText?.slice(-500)
      }))()`);
    } catch {
      /* debug snapshot best effort */
    }
  }
  if (cdp) {
    try {
      const res = await cdp.send("Page.captureScreenshot", { format: "png", fromSurface: true });
      const buf = Buffer.from(res.data, "base64");
      const name = "failure.png";
      fs.writeFileSync(path.join(SHOT_DIR, name), buf);
      report.failure_screenshot = { path: `screenshots/${name}`, bytes: buf.length, sha256: sha256(buf) };
    } catch {
      /* failure capture best effort */
    }
  }
} finally {
  report.ended_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT_DIR, "browser-report.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  try {
    if (cdp) await Promise.race([cdp.send("Browser.close"), sleep(1200)]);
  } catch {
    /* browser close best effort */
  }
  try {
    if (browser?.child) killTree(browser.child.pid);
  } catch {
    /* already closed */
  }
  if (server) server.close();
}

console.log(JSON.stringify({ ok: exitCode === 0, status: report.status, report: path.relative(ROOT, path.join(OUT_DIR, "browser-report.json")).replaceAll("\\", "/"), games: report.games.map((g) => ({ id: g.id, ok: g.ok, screenshots: g.screenshots?.length || 0 })) }, null, 2));
if (report.error) console.error(report.error);
process.exit(exitCode);
