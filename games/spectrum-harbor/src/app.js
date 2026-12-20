import {
  LEVELS,
  completionSummary,
  formatTime,
  isSolved,
  loadSave,
  nextLevelIndex,
  parseBoard,
  persistSave,
  recordWin,
  remainingMoves,
  starRating,
  toggleAt,
} from "./logic.js";
import { HarborAudio } from "./audio.js";

const $ = (selector) => document.querySelector(selector);
const asset = (name) => `./generated/${name}.svg`;

class HarborAmbient {
  constructor(canvas) {
    this.canvas = canvas;
    this.ctx = canvas.getContext("2d");
    this.reduced = false;
    this.raf = 0;
    this.stars = Array.from({ length: 70 }, (_, i) => ({
      x: ((i * 37 + 11) % 101) / 101,
      y: ((i * 53 + 7) % 71) / 100,
      r: 0.5 + ((i * 13) % 7) / 6,
      phase: (i * 0.37) % Math.PI,
    }));
    this.resize = this.resize.bind(this);
    this.loop = this.loop.bind(this);
    window.addEventListener("resize", this.resize);
    this.resize();
  }

  resize() {
    this.w = window.innerWidth;
    this.h = window.innerHeight;
    this.dpr = Math.min(2, window.devicePixelRatio || 1);
    this.canvas.width = Math.floor(this.w * this.dpr);
    this.canvas.height = Math.floor(this.h * this.dpr);
    this.canvas.style.width = `${this.w}px`;
    this.canvas.style.height = `${this.h}px`;
    this.ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
    this.draw(performance.now());
  }

  setReduced(reduced) {
    this.reduced = reduced;
    cancelAnimationFrame(this.raf);
    this.raf = 0;
    if (reduced) this.draw(0);
    else this.start();
  }

  start() {
    if (this.reduced || this.raf) return;
    this.loop(performance.now());
  }

  loop(now) {
    this.draw(now);
    this.raf = requestAnimationFrame(this.loop);
  }

  draw(now) {
    const { ctx, w, h } = this;
    const t = this.reduced ? 0 : now / 1000;
    ctx.clearRect(0, 0, w, h);

    // Slow lighthouse beam from the upper-right headland.
    const beamX = w * 0.84;
    const beamY = h * 0.2;
    const angle = -0.5 + Math.sin(t * 0.22) * 0.38;
    const len = Math.max(w, h) * 0.82;
    const spread = 0.15;
    const grad = ctx.createLinearGradient(beamX, beamY, beamX - len * 0.75, beamY + len * 0.35);
    grad.addColorStop(0, "rgba(255, 214, 126, 0.14)");
    grad.addColorStop(1, "rgba(255, 214, 126, 0)");
    ctx.save();
    ctx.translate(beamX, beamY);
    ctx.rotate(angle + Math.PI);
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(len, -len * spread);
    ctx.lineTo(len, len * spread);
    ctx.closePath();
    ctx.fillStyle = grad;
    ctx.fill();
    ctx.restore();

    // Distant stars.
    ctx.save();
    for (const star of this.stars) {
      const alpha = 0.22 + (Math.sin(t * 0.7 + star.phase) + 1) * 0.13;
      ctx.globalAlpha = alpha;
      ctx.fillStyle = "#ffe8b0";
      ctx.beginPath();
      ctx.arc(star.x * w, star.y * h * 0.72, star.r, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();

    // Four bands of harbor water with parallax.
    const bands = [
      { y: 0.7, amp: 12, len: 170, speed: 0.35, alpha: 0.1, color: "#68b8dc" },
      { y: 0.78, amp: 16, len: 220, speed: -0.28, alpha: 0.1, color: "#1a7d9f" },
      { y: 0.87, amp: 20, len: 280, speed: 0.22, alpha: 0.14, color: "#0c4969" },
      { y: 0.96, amp: 18, len: 330, speed: -0.18, alpha: 0.22, color: "#061d33" },
    ];
    for (const band of bands) {
      const base = h * band.y;
      ctx.beginPath();
      ctx.moveTo(-20, h + 20);
      for (let x = -20; x <= w + 20; x += 16) {
        const y = base + Math.sin(x / band.len + t * band.speed) * band.amp;
        ctx.lineTo(x, y);
      }
      ctx.lineTo(w + 20, h + 20);
      ctx.closePath();
      ctx.globalAlpha = band.alpha;
      ctx.fillStyle = band.color;
      ctx.fill();
      ctx.globalAlpha = 1;
    }
  }
}

const ambient = new HarborAmbient($("#ambient"));
let save = loadSave(localStorage);
const audio = new HarborAudio(save.settings);
const state = {
  screen: "menu",
  levelIndex: 0,
  level: null,
  initial: [],
  mask: [],
  history: [],
  moves: 0,
  startedAt: 0,
  timerId: 0,
  timerRunning: false,
  elapsedMs: 0,
  overlayKind: null,
};

const els = {
  screens: {
    menu: $("#screen-menu"),
    levels: $("#screen-levels"),
    game: $("#screen-game"),
  },
  levelGrid: $("#levelGrid"),
  board: $("#board"),
  movesLeft: $("#movesLeft"),
  timer: $("#timer"),
  levelIndex: $("#levelIndex"),
  levelLabel: $("#levelLabel"),
  levelBlurb: $("#levelBlurb"),
  parLabel: $("#parLabel"),
  usedLabel: $("#usedLabel"),
  coach: $("#coach"),
  undoBtn: $("#undoBtn"),
  resetBtn: $("#resetBtn"),
  progressText: $("#progressText"),
  overlay: $("#overlay"),
  overlayIcon: $("#overlayIcon"),
  overlayKicker: $("#overlayKicker"),
  overlayTitle: $("#overlayTitle"),
  overlayBody: $("#overlayBody"),
  overlayStats: $("#overlayStats"),
  overlayActions: $("#overlayActions"),
  settingsModal: $("#settingsModal"),
  settingSfx: $("#settingSfx"),
  settingMusic: $("#settingMusic"),
  settingMotion: $("#settingMotion"),
  sfxToggle: $("#sfxToggle"),
};

function showScreen(name) {
  state.screen = name;
  for (const [key, section] of Object.entries(els.screens)) {
    section.hidden = key !== name;
    section.classList.toggle("active", key === name);
  }
}

function renderMenu() {
  els.progressText.textContent = completionSummary(save);
  $("#startBtn").firstElementChild.textContent = save.completed.length === LEVELS.length ? "重溫航程" : "開始航程";
}

function renderLevelGrid() {
  els.levelGrid.replaceChildren();
  LEVELS.forEach((level, index) => {
    const locked = index >= save.unlocked;
    const completed = save.completed.includes(level.id);
    const best = save.best[level.id];
    const button = document.createElement("button");
    button.type = "button";
    button.className = `level-card${locked ? " locked" : ""}${completed ? " complete" : ""}`;
    button.dataset.testid = `level-${level.id}`;
    button.disabled = locked;
    button.innerHTML = `
      <span class="level-no">${String(index + 1).padStart(2, "0")}</span>
      <img src="${asset(level.art)}" alt="" />
      <span class="level-copy">
        <b>${level.name}</b>
        <small>${locked ? "完成前一段航程後解鎖" : completed ? `最佳 ${best?.moves ?? level.par} 步 · ${formatTime(best?.timeMs ?? 0)}` : level.blurb}</small>
      </span>
      <span class="level-state">${locked ? "未解鎖" : completed ? "★ 已點亮" : `${level.size}×${level.size}`}</span>
    `;
    button.addEventListener("click", () => {
      audio.click();
      beginLevel(index);
    });
    els.levelGrid.append(button);
  });
}

function openMenu() {
  stopTimer();
  hideOverlay();
  renderMenu();
  renderLevelGrid();
  showScreen("menu");
}

function openLevels() {
  renderLevelGrid();
  showScreen("levels");
}

function startTimer() {
  state.startedAt = performance.now() - state.elapsedMs;
  state.timerRunning = true;
  clearInterval(state.timerId);
  state.timerId = setInterval(tickTimer, 200);
  tickTimer();
}

function tickTimer() {
  if (!state.timerRunning) return;
  state.elapsedMs = performance.now() - state.startedAt;
  els.timer.textContent = formatTime(state.elapsedMs);
}

function stopTimer() {
  if (state.timerRunning) {
    state.elapsedMs = performance.now() - state.startedAt;
    els.timer.textContent = formatTime(state.elapsedMs);
  }
  state.timerRunning = false;
  clearInterval(state.timerId);
  state.timerId = 0;
}

function beginLevel(index) {
  hideOverlay();
  state.levelIndex = index;
  state.level = LEVELS[index];
  state.initial = parseBoard(state.level);
  state.mask = [...state.initial];
  state.history = [];
  state.moves = 0;
  state.elapsedMs = 0;
  state.overlayKind = null;
  els.levelIndex.textContent = `第 ${index + 1} 章 / ${LEVELS.length}`;
  els.levelLabel.textContent = state.level.name;
  els.levelBlurb.textContent = state.level.blurb;
  els.parLabel.textContent = String(state.level.par);
  els.coach.hidden = !(index === 0 && save.completed.length === 0);
  buildBoard();
  updateHud();
  showScreen("game");
  startTimer();
}

function buildBoard() {
  const level = state.level;
  els.board.style.setProperty("--n", String(level.size));
  els.board.replaceChildren();
  for (let index = 0; index < level.size * level.size; index += 1) {
    const row = Math.floor(index / level.size);
    const col = index % level.size;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "cell";
    button.dataset.index = String(index);
    button.dataset.testid = `cell-${row}-${col}`;
    button.setAttribute("role", "gridcell");
    button.innerHTML = `<img src="${asset("r1_lantern")}" alt="" draggable="false" /><span class="spark" aria-hidden="true"></span>`;
    button.addEventListener("click", () => handleCell(index));
    els.board.append(button);
  }
  updateBoard();
}

function updateBoard() {
  const size = state.level.size;
  [...els.board.children].forEach((button, index) => {
    const lit = state.mask[index] === 1;
    button.classList.toggle("lit", lit);
    button.setAttribute("aria-pressed", String(lit));
    button.setAttribute(
      "aria-label",
      `列 ${Math.floor(index / size) + 1} 欄 ${(index % size) + 1}，${lit ? "已點亮" : "熄滅"}`,
    );
  });
}

function updateHud() {
  const left = remainingMoves(state.level, state.moves);
  els.movesLeft.textContent = String(left);
  els.movesLeft.classList.toggle("danger", left <= 1);
  els.usedLabel.textContent = String(state.moves);
  els.undoBtn.disabled = state.history.length === 0 || state.overlayKind === "win";
  els.timer.textContent = formatTime(state.elapsedMs);
}

function handleCell(index) {
  if (!state.level || state.overlayKind) return;
  state.mask = toggleAt(state.mask, state.level.size, index);
  state.history.push(index);
  state.moves += 1;
  updateBoard();
  updateHud();
  const nowLit = state.mask[index] === 1;
  audio.toggle(nowLit);
  const cell = els.board.children[index];
  cell.classList.remove("pulse");
  void cell.offsetWidth;
  cell.classList.add("pulse");

  if (isSolved(state.mask)) {
    finishWin();
  } else if (remainingMoves(state.level, state.moves) === 0) {
    finishFail();
  }
}

function undo() {
  if (!state.level || state.history.length === 0 || state.overlayKind === "win") return;
  if (state.overlayKind === "fail") hideOverlay();
  const index = state.history.pop();
  state.mask = toggleAt(state.mask, state.level.size, index);
  state.moves -= 1;
  updateBoard();
  updateHud();
  audio.undo();
  if (!state.timerRunning) startTimer();
}

function resetLevel() {
  if (!state.level) return;
  audio.reset();
  beginLevel(state.levelIndex);
}

function finishWin() {
  stopTimer();
  state.overlayKind = "win";
  const timeMs = state.elapsedMs;
  const stars = starRating(state.level, state.moves);
  save = persistSave(localStorage, recordWin(save, state.level, state.moves, timeMs));
  renderMenu();
  renderLevelGrid();
  audio.win();
  const next = nextLevelIndex(state.levelIndex);
  const stats = [
    ["用時", formatTime(timeMs)],
    ["步數", `${state.moves} 步`],
    ["建議", `${state.level.par} 步`],
  ];
  showOverlay({
    kind: "win",
    icon: asset("r1_star"),
    kicker: `航段完成 ${"★".repeat(stars)}${"☆".repeat(3 - stars)}`,
    title: next < 0 ? "整座港灣亮了" : "燈火重明",
    body:
      next < 0
        ? "五段航程全部完成。潮霧散去，遠方的船帆正沿著你點亮的光回家。"
        : `${state.level.name}的燈火已重新亮起，下一段航程正在等你。`,
    stats,
    actions: [
      {
        label: next < 0 ? "回到航程總覽" : "下一段航程 →",
        testid: "overlay-next",
        kind: "primary",
        onClick: () => (next < 0 ? openMenu() : beginLevel(next)),
      },
      { label: "再玩一次", testid: "overlay-replay", kind: "secondary", onClick: () => beginLevel(state.levelIndex) },
      { label: "返回主選單", testid: "overlay-menu", kind: "ghost", onClick: openMenu },
    ],
  });
}

function finishFail() {
  stopTimer();
  state.overlayKind = "fail";
  audio.fail();
  const best = save.best[state.level.id];
  showOverlay({
    kind: "fail",
    icon: asset("r1_tide"),
    kicker: "步數用盡",
    title: "潮霧仍未散去",
    body: "還差一點。重新觀察暗處的位置，換個順序再試一次。",
    stats: [
      ["本關建議", `${state.level.par} 步`],
      ["本次步數", `${state.moves} 步`],
      ["歷史最佳", best ? `${best.moves} 步` : "尚未通關"],
    ],
    actions: [
      { label: "重新挑戰 ↺", testid: "overlay-retry", kind: "primary", onClick: () => beginLevel(state.levelIndex) },
      { label: "返回主選單", testid: "overlay-menu", kind: "ghost", onClick: openMenu },
    ],
  });
}

function showOverlay({ kind, icon, kicker, title, body, stats, actions }) {
  els.overlayIcon.src = icon;
  els.overlayKicker.textContent = kicker;
  els.overlayTitle.textContent = title;
  els.overlayBody.textContent = body;
  els.overlayStats.replaceChildren();
  for (const [label, value] of stats) {
    const cell = document.createElement("div");
    cell.innerHTML = `<small>${label}</small><b>${value}</b>`;
    els.overlayStats.append(cell);
  }
  els.overlayActions.replaceChildren();
  for (const action of actions) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `btn ${action.kind || "ghost"}`;
    button.dataset.testid = action.testid;
    button.textContent = action.label;
    button.addEventListener("click", () => {
      audio.click();
      action.onClick();
    });
    els.overlayActions.append(button);
  }
  els.overlay.hidden = false;
  updateHud();
  const primary = els.overlayActions.querySelector(".primary") || els.overlayActions.querySelector("button");
  primary?.focus({ preventScroll: true });
}

function hideOverlay() {
  els.overlay.hidden = true;
  state.overlayKind = null;
}

function syncSettingsUi() {
  els.settingSfx.checked = save.settings.sfx;
  els.settingMusic.checked = save.settings.music;
  els.settingMotion.checked = save.settings.reducedMotion;
  els.sfxToggle.textContent = `♪ 音效：${save.settings.sfx ? "開" : "關"}`;
  els.sfxToggle.setAttribute("aria-pressed", String(save.settings.sfx));
  ambient.setReduced(save.settings.reducedMotion);
  audio.setSettings(save.settings);
}

function saveSettings() {
  save = persistSave(localStorage, save);
  syncSettingsUi();
}

function openSettings() {
  els.settingsModal.hidden = false;
  els.settingSfx.focus();
}

function closeSettings() {
  els.settingsModal.hidden = true;
}

function chooseStartLevel() {
  const firstIncomplete = LEVELS.findIndex((level) => !save.completed.includes(level.id));
  if (firstIncomplete < 0 || firstIncomplete >= save.unlocked) return 0;
  return firstIncomplete;
}

// Event wiring.
$("#brandBtn").addEventListener("click", openMenu);
$("#startBtn").addEventListener("click", async () => {
  audio.click();
  await audio.unlock();
  beginLevel(chooseStartLevel());
});
$("#levelsBtn").addEventListener("click", () => {
  audio.click();
  openLevels();
});
$("#levelsBackBtn").addEventListener("click", () => {
  audio.click();
  openMenu();
});
$("#gameMenuBtn").addEventListener("click", () => {
  audio.click();
  openMenu();
});
els.undoBtn.addEventListener("click", undo);
els.resetBtn.addEventListener("click", resetLevel);
$("#settingsBtn").addEventListener("click", openSettings);
$("#settingsCloseBtn").addEventListener("click", closeSettings);
els.sfxToggle.addEventListener("click", async () => {
  save.settings.sfx = !save.settings.sfx;
  saveSettings();
  if (save.settings.sfx) {
    await audio.unlock();
    audio.click();
  }
});
els.settingSfx.addEventListener("change", () => {
  save.settings.sfx = els.settingSfx.checked;
  saveSettings();
});
els.settingMusic.addEventListener("change", async () => {
  save.settings.music = els.settingMusic.checked;
  saveSettings();
  if (save.settings.music) await audio.unlock();
});
els.settingMotion.addEventListener("change", () => {
  save.settings.reducedMotion = els.settingMotion.checked;
  saveSettings();
});

window.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    if (!els.settingsModal.hidden) {
      closeSettings();
    } else if (!els.overlay.hidden) {
      openMenu();
    } else if (state.screen === "game") {
      openMenu();
    } else if (state.screen === "levels") {
      openMenu();
    }
    return;
  }
  if (state.screen !== "game" || !els.settingsModal.hidden) return;
  if (event.key.toLowerCase() === "u") undo();
  if (event.key.toLowerCase() === "r") resetLevel();
});

// First pointer interaction unlocks the AudioContext under browser autoplay rules.
window.addEventListener(
  "pointerdown",
  () => {
    audio.unlock();
  },
  { once: true },
);

// Initial paint.
renderMenu();
renderLevelGrid();
syncSettingsUi();
showScreen("menu");
ambient.start();
