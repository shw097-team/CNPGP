import {
  DECISIONS,
  SECTORS,
  SQUADS,
  UPGRADES,
  applyUpgrade,
  campaignActive,
  createBattle,
  formatHp,
  loadSave,
  persistSave,
  recordSectorWin,
  startExpedition,
} from "./sim.js";
import { NeonAudio } from "./audio.js";

const $ = (selector) => document.querySelector(selector);
const asset = (name) => `./generated/${name}.svg`;
const PLAYER_SLOTS = [
  { x: 250, y: 452 },
  { x: 172, y: 368 },
  { x: 332, y: 370 },
];
const ENEMY_SLOTS = [
  { x: 712, y: 452 },
  { x: 790, y: 368 },
  { x: 630, y: 370 },
];

let save = loadSave(localStorage);
const audio = new NeonAudio(save.settings);
const state = {
  screen: "menu",
  selectedSquad: save.squad || "aegis",
  sectorIndex: 0,
  selectedDecision: null,
  pulseAvailable: 1,
  usePulse: false,
  preview: null,
  battle: null,
  playback: null,
  displayPlayer: [],
  displayEnemy: [],
  lastFx: null,
  pendingUpgrade: null,
  epoch: 0,
};

const els = {
  screens: {
    menu: $("#screen-menu"),
    campaign: $("#screen-campaign"),
  },
  squadGrid: $("#squadGrid"),
  continueBtn: $("#continueBtn"),
  progressText: $("#progressText"),
  sectorCodename: $("#sectorCodename"),
  sectorName: $("#sectorName"),
  creditsHud: $("#creditsHud"),
  sectorHud: $("#sectorHud"),
  sectorBrief: $("#sectorBrief"),
  squadName: $("#squadName"),
  sectorReward: $("#sectorReward"),
  decisionList: $("#decisionList"),
  pulseBtn: $("#pulseBtn"),
  pulseState: $("#pulseState"),
  executeBtn: $("#executeBtn"),
  campaignMenuBtn: $("#campaignMenuBtn"),
  canvas: $("#battleCanvas"),
  playerHp: $("#playerHp"),
  enemyHp: $("#enemyHp"),
  playerMorale: $("#playerMorale"),
  enemyMorale: $("#enemyMorale"),
  battleLog: $("#battleLog"),
  roundLabel: $("#roundLabel"),
  battleBanner: $("#battleBanner"),
  skipBtn: $("#skipBtn"),
  overlay: $("#overlay"),
  overlayIcon: $("#overlayIcon"),
  overlayKicker: $("#overlayKicker"),
  overlayTitle: $("#overlayTitle"),
  overlayBody: $("#overlayBody"),
  overlayStats: $("#overlayStats"),
  upgradeChoices: $("#upgradeChoices"),
  overlayActions: $("#overlayActions"),
  settingsModal: $("#settingsModal"),
  settingSfx: $("#settingSfx"),
  settingMusic: $("#settingMusic"),
  settingMotion: $("#settingMotion"),
  sfxToggle: $("#sfxToggle"),
};

const ctx = els.canvas.getContext("2d");

// ---------------------------------------------------------------------------
// Menu and screen state
// ---------------------------------------------------------------------------

function showScreen(name) {
  state.screen = name;
  for (const [key, section] of Object.entries(els.screens)) {
    section.hidden = key !== name;
    section.classList.toggle("active", key === name);
  }
}

function renderSquadGrid() {
  els.squadGrid.replaceChildren();
  for (const squad of Object.values(SQUADS)) {
    const totalHp = squad.units.reduce((sum, u) => sum + u.hp, 0) + squad.teamHp * squad.units.length;
    const avgAtk = Math.round((squad.units.reduce((sum, u) => sum + u.atk, 0) / squad.units.length) * 10) / 10;
    const support = squad.units.filter((u) => u.support).length;
    const button = document.createElement("button");
    button.type = "button";
    button.className = `squad-card${state.selectedSquad === squad.id ? " selected" : ""}`;
    button.dataset.testid = `squad-${squad.id}`;
    button.setAttribute("aria-pressed", String(state.selectedSquad === squad.id));
    button.innerHTML = `
      <img src="${asset(squad.emblem)}" alt="" />
      <div>
        <span class="tag">${squad.tag}</span>
        <h3>${squad.name}</h3>
      </div>
      <p>${squad.summary}</p>
      <div class="squad-stats">
        <span>生命 ${totalHp}</span><span>均攻 ${avgAtk}</span><span>護甲 ${squad.teamArmor}</span><span>支援 ${support}</span>
      </div>
    `;
    button.addEventListener("click", () => selectSquad(squad.id));
    els.squadGrid.append(button);
  }
}

function selectSquad(id) {
  if (!Object.hasOwn(SQUADS, id)) return;
  state.selectedSquad = id;
  audio.select();
  renderSquadGrid();
}

function renderMenu() {
  renderSquadGrid();
  const active = campaignActive(save);
  els.continueBtn.hidden = !active;
  if (active) els.continueBtn.textContent = `繼續遠征 · 第 ${save.sector + 1} 區段`;
  if (save.completed.includes("campaign")) {
    els.progressText.textContent = `遠征完成 · 信用點 ${save.credits} · 可重溫任何區段`;
  } else if (active) {
    els.progressText.textContent = `${SQUADS[save.squad].name} 遠征中 · 信用點 ${save.credits} · 下一站 ${SECTORS[save.sector].name}`;
  } else {
    els.progressText.textContent = "尚未出征 · 選擇一支小隊開始";
  }
}

function openMenu() {
  state.epoch += 1;
  state.playback = null;
  state.battle = null;
  state.lastFx = null;
  hideOverlay();
  renderMenu();
  showScreen("menu");
}

// ---------------------------------------------------------------------------
// Campaign setup and decisions
// ---------------------------------------------------------------------------

function beginSector(index) {
  const sector = SECTORS[index];
  if (!sector || !save.squad) return;
  state.epoch += 1;
  state.sectorIndex = index;
  state.selectedDecision = null;
  state.pulseAvailable = 1;
  state.usePulse = false;
  state.pendingUpgrade = null;
  state.playback = null;
  state.battle = null;
  state.lastFx = null;
  hideOverlay();

  els.sectorCodename.textContent = sector.codename;
  els.sectorName.textContent = sector.name;
  els.sectorBrief.textContent = sector.brief;
  els.squadName.textContent = SQUADS[save.squad].name;
  els.sectorReward.textContent = `+${sector.reward} 信用點`;
  els.sectorHud.textContent = `${index + 1} / ${SECTORS.length}`;
  els.creditsHud.textContent = String(save.credits);
  els.roundLabel.textContent = "待命";
  els.battleBanner.hidden = true;
  els.skipBtn.hidden = true;

  state.preview = createBattle({
    squadId: save.squad,
    sectorIndex: index,
    decisionId: null,
    usePulse: false,
    upgrades: save.upgrades,
  });
  state.displayPlayer = state.preview.initialPlayer.map((u) => ({ ...u }));
  state.displayEnemy = state.preview.initialEnemy.map((u) => ({ ...u }));
  els.battleLog.replaceChildren();
  appendLog("等待戰術指令…", "muted");
  renderDecisions();
  updateControls();
  updateMeters();
  showScreen("campaign");
}

function renderDecisions() {
  const sector = SECTORS[state.sectorIndex];
  els.decisionList.replaceChildren();
  for (const id of sector.decisions) {
    const decision = DECISIONS[id];
    const button = document.createElement("button");
    button.type = "button";
    button.className = `decision-card${state.selectedDecision === id ? " selected" : ""}`;
    button.dataset.testid = `decision-${id}`;
    button.dataset.decision = id;
    button.setAttribute("aria-pressed", String(state.selectedDecision === id));
    button.innerHTML = `
      <span class="decision-glyph">${decision.glyph}</span>
      <span class="decision-copy"><b>${decision.name}</b><small>${decision.desc}</small></span>
      <em>${decision.effect}</em>
    `;
    button.addEventListener("click", () => selectDecision(id));
    els.decisionList.append(button);
  }
}

function selectDecision(id) {
  if (state.playback) return;
  const sector = SECTORS[state.sectorIndex];
  if (!sector.decisions.includes(id)) return;
  state.selectedDecision = id;
  audio.select();
  for (const button of els.decisionList.children) {
    const selected = button.dataset.decision === id;
    button.classList.toggle("selected", selected);
    button.setAttribute("aria-pressed", String(selected));
  }
  updateControls();
}

function togglePulse() {
  if (state.playback || state.pulseAvailable <= 0) return;
  state.usePulse = !state.usePulse;
  audio.click();
  updateControls();
}

function updateControls() {
  const busy = Boolean(state.playback);
  for (const button of els.decisionList.children) button.disabled = busy;
  els.pulseBtn.disabled = busy || state.pulseAvailable <= 0;
  els.pulseBtn.classList.toggle("armed", state.usePulse);
  els.pulseBtn.setAttribute("aria-pressed", String(state.usePulse));
  els.pulseState.textContent =
    state.pulseAvailable <= 0 ? "已用盡" : state.usePulse ? "已排定" : "可用 ×1";
  els.executeBtn.disabled = busy || !state.selectedDecision;
  els.executeBtn.textContent = busy ? "戰鬥演算中…" : "執行戰術 ▸";
  els.campaignMenuBtn.disabled = busy;
}

function executeBattle() {
  if (state.playback || !state.selectedDecision) return;
  const battle = createBattle({
    squadId: save.squad,
    sectorIndex: state.sectorIndex,
    decisionId: state.selectedDecision,
    usePulse: state.usePulse,
    upgrades: save.upgrades,
  });
  if (state.usePulse && state.pulseAvailable > 0) state.pulseAvailable -= 1;
  state.battle = battle;
  startPlayback(battle);
}

// ---------------------------------------------------------------------------
// Playback and debrief
// ---------------------------------------------------------------------------

function startPlayback(battle) {
  state.displayPlayer = state.preview.initialPlayer.map((u) => ({ ...u }));
  state.displayEnemy = state.preview.initialEnemy.map((u) => ({ ...u }));
  state.lastFx = null;
  els.battleLog.replaceChildren();
  appendLog(
    `戰術決策：${DECISIONS[battle.decisionId].name}${battle.usePulse ? " · 震盪指令" : ""}`,
    "special",
  );
  els.battleBanner.hidden = false;
  els.skipBtn.hidden = false;
  els.roundLabel.textContent = "交戰中";
  state.playback = {
    battle,
    events: battle.events,
    index: 0,
    nextAt: performance.now() + 320,
    epoch: state.epoch,
  };
  updateControls();
  updateMeters();
}

function eventDelay(event) {
  const base =
    event.type === "PULSE"
      ? 390
      : event.type === "ROUND"
        ? 110
        : event.type === "DOWN"
          ? 150
          : 125;
  return save.settings.reducedMotion ? Math.min(25, base) : base;
}

function processPlayback(now) {
  const pb = state.playback;
  if (!pb || pb.epoch !== state.epoch) return;
  while (pb.index < pb.events.length && now >= pb.nextAt) {
    const event = pb.events[pb.index];
    pb.index += 1;
    applyEvent(pb, event, now);
    pb.nextAt = now + eventDelay(event);
  }
  if (pb.index >= pb.events.length && now >= pb.nextAt + 240) {
    finishPlayback();
  }
}

function unitInDisplay(id) {
  return state.displayPlayer.find((u) => u.id === id) || state.displayEnemy.find((u) => u.id === id);
}

function appendLog(text, cls = "") {
  const row = document.createElement("div");
  if (cls) row.className = cls;
  row.textContent = text;
  els.battleLog.append(row);
  els.battleLog.scrollTop = els.battleLog.scrollHeight;
}

function applyEvent(pb, event, now) {
  if (event.type === "ROUND") {
    els.roundLabel.textContent = `回合 ${event.round}`;
    appendLog(`— 回合 ${event.round} —`, "muted");
    return;
  }
  if (event.type === "HEAL") {
    const target = unitInDisplay(event.target);
    if (target) target.hp = event.hpLeft;
    state.lastFx = { kind: "HEAL", targetId: event.target, at: now };
    const name = target?.name || event.target;
    appendLog(`✚ ${name} 修復 ${event.amount} 生命（${event.hpLeft}）`, "special");
    audio.heal();
    updateMeters();
    return;
  }
  if (event.type === "PULSE") {
    const aim = [];
    for (const row of event.targets) {
      const target = unitInDisplay(row.id);
      if (target) {
        target.hp = row.hpLeft;
        target.alive = target.hp > 0;
        aim.push({ id: row.id, hpLeft: row.hpLeft });
      }
    }
    state.lastFx = { kind: "PULSE", targets: aim, at: now };
    appendLog(`⌁ 震盪指令命中全體敵軍：${event.damage} 傷害`, "special");
    audio.pulse();
    updateMeters();
    return;
  }
  if (event.type === "ATTACK") {
    const actor = unitInDisplay(event.actor);
    const target = unitInDisplay(event.target);
    if (target) {
      target.hp = event.hpLeft;
      target.alive = event.hpLeft > 0;
    }
    state.lastFx = {
      kind: "ATTACK",
      actorId: event.actor,
      targetId: event.target,
      actorSide: event.actorSide,
      targetSide: event.targetSide,
      at: now,
    };
    const sideClass = event.actorSide === "player" ? "player" : "enemy";
    appendLog(
      `[R${event.round}] ${actor?.name || event.actor} → ${target?.name || event.target} 造成 ${event.damage} 傷害（${event.hpLeft}）`,
      sideClass,
    );
    audio.hit(event.actorSide);
    updateMeters();
    return;
  }
  if (event.type === "DOWN") {
    const unit = unitInDisplay(event.unit);
    if (unit) unit.alive = false;
    appendLog(`✖ ${unit?.name || event.unit} 訊號中斷`, "muted");
    return;
  }
}

function finishPlayback() {
  const pb = state.playback;
  if (!pb) return;
  state.playback = null;
  state.displayPlayer = pb.battle.player.map((u) => ({ ...u, alive: u.hp > 0 }));
  state.displayEnemy = pb.battle.enemy.map((u) => ({ ...u, alive: u.hp > 0 }));
  state.lastFx = null;
  state.battle = pb.battle;
  els.battleBanner.hidden = true;
  els.skipBtn.hidden = true;
  els.roundLabel.textContent = `共 ${pb.battle.rounds} 回合`;
  const won = pb.battle.winner === "player";
  appendLog(
    `戰鬥結束：${won ? "我方勝利" : "敵方勝利"} · 我方剩餘生命 ${pb.battle.hpLeft}`,
    won ? "player" : "enemy",
  );
  updateMeters();
  updateControls();
  completeBattle(pb.battle);
}

function skipPlayback() {
  if (!state.playback) return;
  audio.click();
  appendLog("演出已跳過", "muted");
  finishPlayback();
}

function completeBattle(battle) {
  if (battle.winner === "player") {
    save = persistSave(localStorage, recordSectorWin(save, battle));
    els.creditsHud.textContent = String(save.credits);
    audio.victory();
    showWinDebrief(battle);
  } else {
    audio.defeat();
    showLoseDebrief(battle);
  }
}

function setOverlayBase({ icon, kicker, title, body, stats, showUpgrades = false }) {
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
  els.upgradeChoices.replaceChildren();
  els.upgradeChoices.hidden = !showUpgrades;
  els.overlayActions.replaceChildren();
  els.overlay.hidden = false;
}

function addOverlayAction(label, testid, kind, onClick, disabled = false) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = `btn ${kind}`;
  button.dataset.testid = testid;
  button.textContent = label;
  button.disabled = disabled;
  button.addEventListener("click", () => {
    audio.click();
    onClick();
  });
  els.overlayActions.append(button);
  return button;
}

function showWinDebrief(battle) {
  const sector = SECTORS[battle.sectorIndex];
  const final = battle.sectorIndex + 1 >= SECTORS.length;
  state.pendingUpgrade = null;
  const stats = [
    ["交戰回合", `${battle.rounds}`],
    ["剩餘生命", `${battle.hpLeft}`],
    ["獲得報酬", `+${sector.reward}`],
  ];
  if (final) {
    setOverlayBase({
      icon: asset("r2_signal"),
      kicker: "遠征完成 · CAMPAIGN CLEAR",
      title: "前哨訊號重新亮起",
      body: "三道閘門全部突破，沉默的訊號塔再次向遠方發出穩定脈衝。你的戰術配置與升級成果已記錄。",
      stats,
    });
    addOverlayAction("完成遠征 · 回到主選單", "finish-campaign", "primary", openMenu);
    return;
  }
  setOverlayBase({
    icon: asset(SQUADS[save.squad].emblem),
    kicker: `${sector.codename} · CLEAR`,
    title: "區段突破",
    body: `下一道電路已開啟。選擇一項永久升級，強化你的小隊後繼續遠征。`,
    stats,
    showUpgrades: true,
  });
  for (const upgradeId of sector.upgrades) {
    const upgrade = UPGRADES[upgradeId];
    const button = document.createElement("button");
    button.type = "button";
    button.className = "upgrade-card";
    button.dataset.testid = `upgrade-${upgradeId}`;
    button.innerHTML = `<span class="ug">${upgrade.glyph}</span><b>${upgrade.name}</b><small>${upgrade.desc}</small>`;
    button.addEventListener("click", () => {
      if (state.pendingUpgrade) return;
      save = persistSave(localStorage, applyUpgrade(save, upgradeId));
      state.pendingUpgrade = upgradeId;
      for (const other of els.upgradeChoices.children) {
        const chosen = other.dataset.testid === `upgrade-${upgradeId}`;
        other.classList.toggle("selected", chosen);
        other.disabled = true;
      }
      audio.select();
      if (nextButton) {
        nextButton.disabled = false;
        nextButton.textContent = "前往下一區段 →";
      }
    });
    els.upgradeChoices.append(button);
  }
  const nextButton = addOverlayAction(
    "選擇升級後繼續 →",
    "next-sector",
    "primary",
    () => {
      if (state.pendingUpgrade) beginSector(battle.sectorIndex + 1);
    },
    true,
  );
}

function showLoseDebrief(battle) {
  setOverlayBase({
    icon: asset("r2_signal"),
    kicker: "訊號中斷 · SIGNAL LOST",
    title: "這次演算沒有通過",
    body: "敵方仍佔據這道電路。調整戰術決策、保留震盪時機，或換個小隊配置再試一次。",
    stats: [
      ["支撐回合", `${battle.rounds}`],
      ["我方剩餘", `${battle.hpLeft}`],
      ["敵方訊號", `${battle.enemy.filter((u) => u.hp > 0).length} 單位`],
    ],
  });
  addOverlayAction("重新演算 ↺", "overlay-retry", "primary", () => beginSector(state.sectorIndex));
  addOverlayAction("返回主選單", "overlay-menu", "ghost", openMenu);
}

function hideOverlay() {
  els.overlay.hidden = true;
  els.upgradeChoices.hidden = true;
  state.pendingUpgrade = null;
}

// ---------------------------------------------------------------------------
// Settings
// ---------------------------------------------------------------------------

function syncSettingsUi() {
  els.settingSfx.checked = save.settings.sfx;
  els.settingMusic.checked = save.settings.music;
  els.settingMotion.checked = save.settings.reducedMotion;
  els.sfxToggle.textContent = `♪ 音效：${save.settings.sfx ? "開" : "關"}`;
  els.sfxToggle.setAttribute("aria-pressed", String(save.settings.sfx));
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

// ---------------------------------------------------------------------------
// Canvas battle renderer
// ---------------------------------------------------------------------------

function positionFor(id) {
  let index = state.displayPlayer.findIndex((u) => u.id === id);
  if (index >= 0) return PLAYER_SLOTS[index] || PLAYER_SLOTS[0];
  index = state.displayEnemy.findIndex((u) => u.id === id);
  if (index >= 0) return ENEMY_SLOTS[index] || ENEMY_SLOTS[0];
  return null;
}

function drawBackground(now) {
  const w = 960;
  const h = 600;
  const t = save.settings.reducedMotion ? 0 : now / 1000;
  const sky = ctx.createLinearGradient(0, 0, 0, h);
  sky.addColorStop(0, "#08061d");
  sky.addColorStop(0.44, "#1b124d");
  sky.addColorStop(0.58, "#0c1738");
  sky.addColorStop(1, "#05101d");
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, w, h);

  const sun = ctx.createRadialGradient(480, 190, 4, 480, 190, 250);
  sun.addColorStop(0, "rgba(255, 113, 177, 0.45)");
  sun.addColorStop(0.35, "rgba(136, 91, 255, 0.18)");
  sun.addColorStop(1, "rgba(60, 40, 150, 0)");
  ctx.fillStyle = sun;
  ctx.fillRect(0, 0, w, 440);

  ctx.save();
  for (let i = 0; i < 46; i += 1) {
    const x = (i * 67 % 953) + 3;
    const y = (i * 31 % 205) + 8;
    const a = 0.22 + (Math.sin(t * 0.8 + i) + 1) * 0.12;
    ctx.globalAlpha = a;
    ctx.fillStyle = i % 3 === 0 ? "#8afbf1" : "#decfff";
    ctx.beginPath();
    ctx.arc(x, y, 0.7 + (i % 3) * 0.45, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();

  // Neon horizon and perspective grid.
  ctx.save();
  ctx.strokeStyle = "rgba(92, 224, 255, 0.3)";
  ctx.lineWidth = 1.3;
  ctx.beginPath();
  ctx.moveTo(0, 214);
  ctx.lineTo(w, 214);
  ctx.stroke();
  ctx.strokeStyle = "rgba(123, 113, 255, 0.22)";
  ctx.lineWidth = 1;
  for (let i = 0; i < 15; i += 1) {
    const y = 224 + i * i * 1.83 + i * 4;
    if (y > h) break;
    ctx.beginPath();
    ctx.moveTo(0, y);
    ctx.lineTo(w, y);
    ctx.globalAlpha = 0.35 + i * 0.035;
    ctx.stroke();
  }
  ctx.globalAlpha = 0.46;
  for (let i = -9; i <= 9; i += 1) {
    ctx.beginPath();
    ctx.moveTo(480, 214);
    ctx.lineTo(480 + i * 122, h);
    ctx.stroke();
  }
  ctx.restore();

  // Isometric squad platforms.
  const platforms = [
    { cx: 252, cy: 436, hw: 212, hh: 94, color: "#55f2e6" },
    { cx: 710, cy: 436, hw: 212, hh: 94, color: "#ff639f" },
  ];
  for (const p of platforms) {
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(p.cx, p.cy - p.hh);
    ctx.lineTo(p.cx + p.hw, p.cy);
    ctx.lineTo(p.cx, p.cy + p.hh);
    ctx.lineTo(p.cx - p.hw, p.cy);
    ctx.closePath();
    const fill = ctx.createLinearGradient(p.cx - p.hw, p.cy - p.hh, p.cx + p.hw, p.cy + p.hh);
    fill.addColorStop(0, "rgba(29, 34, 85, 0.78)");
    fill.addColorStop(1, "rgba(8, 11, 33, 0.86)");
    ctx.fillStyle = fill;
    ctx.fill();
    ctx.strokeStyle = p.color;
    ctx.globalAlpha = 0.65;
    ctx.lineWidth = 2;
    ctx.shadowColor = p.color;
    ctx.shadowBlur = 18;
    ctx.stroke();
    ctx.globalAlpha = 0.28;
    ctx.beginPath();
    ctx.moveTo(p.cx, p.cy - p.hh * 0.68);
    ctx.lineTo(p.cx + p.hw * 0.7, p.cy);
    ctx.lineTo(p.cx, p.cy + p.hh * 0.68);
    ctx.lineTo(p.cx - p.hw * 0.7, p.cy);
    ctx.closePath();
    ctx.stroke();
    ctx.restore();
  }

  // Center lane guide.
  ctx.save();
  ctx.setLineDash([9, 14]);
  ctx.strokeStyle = "rgba(255, 197, 110, 0.22)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(480, 100);
  ctx.lineTo(480, 560);
  ctx.stroke();
  ctx.restore();
}

function hexPath(cx, cy, rx, ry) {
  ctx.beginPath();
  for (let i = 0; i < 6; i += 1) {
    const a = -Math.PI / 2 + (i * Math.PI) / 3;
    const x = cx + Math.cos(a) * rx;
    const y = cy + Math.sin(a) * ry;
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.closePath();
}

function drawUnit(unit, pos, side, idx, now) {
  if (!pos) return;
  const reduced = save.settings.reducedMotion;
  const alive = unit.alive && unit.hp > 0;
  const bob = !reduced && alive ? Math.sin(now * 0.002 + idx * 1.7 + (side === "enemy" ? 1.3 : 0)) * 3.5 : 0;
  let x = pos.x;
  let y = pos.y + bob;
  const fx = state.lastFx;
  if (fx && now - fx.at < 310 && alive) {
    if (fx.kind === "ATTACK" && fx.actorId === unit.id) {
      const targetPos = positionFor(fx.targetId) || { x: 480, y: 380 };
      const dx = targetPos.x - x;
      const dy = targetPos.y - y;
      const len = Math.hypot(dx, dy) || 1;
      const lunge = Math.sin(Math.min(1, (now - fx.at) / 310) * Math.PI) * 24;
      x += (dx / len) * lunge;
      y += (dy / len) * lunge;
    }
    if (fx.kind === "ATTACK" && fx.targetId === unit.id) {
      x += Math.sin((now - fx.at) * 0.12) * 4;
    }
  }
  const main = side === "player" ? "#55f2e6" : "#ff639f";
  const accent = side === "player" ? "#ffc56e" : "#ffb3cf";

  ctx.save();
  ctx.globalAlpha = alive ? 0.44 : 0.16;
  ctx.fillStyle = "#000";
  ctx.beginPath();
  ctx.ellipse(pos.x, pos.y + 44, side === "player" ? 46 : 40, 13, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();

  if (!alive) {
    ctx.save();
    ctx.globalAlpha = 0.36;
    ctx.strokeStyle = "#7773a0";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(pos.x - 16, pos.y - 12);
    ctx.lineTo(pos.x + 16, pos.y + 20);
    ctx.moveTo(pos.x + 16, pos.y - 12);
    ctx.lineTo(pos.x - 16, pos.y + 20);
    ctx.stroke();
    ctx.fillStyle = "#8e88b8";
    ctx.font = "700 11px Consolas, monospace";
    ctx.textAlign = "center";
    ctx.fillText("OFFLINE", pos.x, pos.y + 48);
    ctx.restore();
    return;
  }

  const targetFlash = fx && fx.kind === "ATTACK" && fx.targetId === unit.id && now - fx.at < 220;
  const glow = side === "player" ? "rgba(84,242,230,0.35)" : "rgba(255,99,159,0.35)";

  // Legs.
  ctx.save();
  ctx.strokeStyle = main;
  ctx.lineWidth = 5;
  ctx.lineCap = "round";
  ctx.shadowColor = glow;
  ctx.shadowBlur = 12;
  for (const dx of [-16, 16]) {
    ctx.beginPath();
    ctx.moveTo(x + dx * 0.72, y + 16);
    ctx.lineTo(x + dx * 1.15, y + 42);
    ctx.stroke();
  }
  // Body.
  hexPath(x, y, 34, 34);
  const body = ctx.createLinearGradient(x - 32, y - 34, x + 30, y + 34);
  body.addColorStop(0, side === "player" ? "#194a5b" : "#5a1c49");
  body.addColorStop(1, "#090b23");
  ctx.fillStyle = targetFlash ? "#ffffff" : body;
  ctx.fill();
  ctx.strokeStyle = targetFlash ? "#ffffff" : main;
  ctx.lineWidth = 2.4;
  ctx.stroke();
  // Head and antenna.
  ctx.beginPath();
  ctx.arc(x, y - 34, 11, 0, Math.PI * 2);
  ctx.fillStyle = side === "player" ? "#b8fff9" : "#ffd0e2";
  ctx.fill();
  ctx.strokeStyle = "#08071f";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(x - 5, y - 34);
  ctx.lineTo(x + 5, y - 34);
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(x, y - 45);
  ctx.lineTo(x + (side === "player" ? 6 : -6), y - 66);
  ctx.strokeStyle = accent;
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(x + (side === "player" ? 6 : -6), y - 67, 3.5, 0, Math.PI * 2);
  ctx.fillStyle = accent;
  ctx.fill();
  // Core.
  ctx.beginPath();
  ctx.arc(x, y + 2, 10, 0, Math.PI * 2);
  ctx.fillStyle = unit.support ? accent : main;
  ctx.shadowBlur = 18;
  ctx.fill();
  if (unit.support) {
    ctx.strokeStyle = "#071126";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(x - 4, y + 2);
    ctx.lineTo(x + 4, y + 2);
    ctx.moveTo(x, y - 2);
    ctx.lineTo(x, y + 6);
    ctx.stroke();
  }
  ctx.restore();

  // HP bar and labels.
  const ratio = Math.max(0, Math.min(1, unit.hp / unit.maxHp));
  const barW = 74;
  ctx.save();
  ctx.fillStyle = "rgba(4,5,20,0.82)";
  ctx.beginPath();
  ctx.roundRect(x - barW / 2, pos.y - 68, barW, 7, 4);
  ctx.fill();
  ctx.fillStyle = main;
  ctx.beginPath();
  ctx.roundRect(x - barW / 2 + 1, pos.y - 67, Math.max(0, (barW - 2) * ratio), 5, 3);
  ctx.fill();
  ctx.fillStyle = "rgba(244,240,255,0.84)";
  ctx.font = "600 11px 'Noto Sans TC', 'Microsoft JhengHei', sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(unit.name, pos.x, pos.y + 62);
  ctx.font = "600 9px Consolas, monospace";
  ctx.fillStyle = "rgba(225,219,255,0.64)";
  ctx.fillText(`${unit.hp}/${unit.maxHp}`, pos.x, pos.y + 75);
  ctx.restore();
}

function drawEffects(now) {
  const fx = state.lastFx;
  if (!fx || now - fx.at > 420) return;
  const progress = Math.max(0, Math.min(1, (now - fx.at) / 340));
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  if (fx.kind === "ATTACK") {
    const a = positionFor(fx.actorId);
    const b = positionFor(fx.targetId);
    if (a && b) {
      const color = fx.actorSide === "player" ? "#55f2e6" : "#ff639f";
      ctx.strokeStyle = color;
      ctx.globalAlpha = 0.65 * (1 - progress * 0.6);
      ctx.lineWidth = 3;
      ctx.shadowColor = color;
      ctx.shadowBlur = 16;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y - 10);
      ctx.lineTo(b.x, b.y - 10);
      ctx.stroke();
      const ox = a.x + (b.x - a.x) * Math.min(1, progress * 1.4);
      const oy = a.y - 10 + (b.y - a.y) * Math.min(1, progress * 1.4);
      ctx.beginPath();
      ctx.arc(ox, oy, 8 * (1 - progress * 0.4), 0, Math.PI * 2);
      ctx.fillStyle = color;
      ctx.fill();
    }
  } else if (fx.kind === "HEAL") {
    const p = positionFor(fx.targetId);
    if (p) {
      ctx.strokeStyle = "#8dffa9";
      ctx.lineWidth = 3;
      ctx.globalAlpha = 0.8 * (1 - progress);
      ctx.beginPath();
      ctx.arc(p.x, p.y, 24 + progress * 34, 0, Math.PI * 2);
      ctx.stroke();
    }
  } else if (fx.kind === "PULSE") {
    for (const target of fx.targets || []) {
      const p = positionFor(target.id);
      if (!p) continue;
      ctx.strokeStyle = "#ffc56e";
      ctx.lineWidth = 3;
      ctx.globalAlpha = 0.9 * (1 - progress);
      ctx.beginPath();
      ctx.arc(p.x, p.y, 18 + progress * 58, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.strokeStyle = "#ffc56e";
    ctx.globalAlpha = 0.5 * (1 - progress);
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(710, 400, 60 + progress * 150, 0, Math.PI * 2);
    ctx.stroke();
  }
  ctx.restore();
}

function drawBattlefield(now) {
  drawBackground(now);
  const units = [];
  state.displayPlayer.forEach((unit, index) => units.push({ unit, side: "player", pos: PLAYER_SLOTS[index], index }));
  state.displayEnemy.forEach((unit, index) => units.push({ unit, side: "enemy", pos: ENEMY_SLOTS[index], index }));
  units.sort((a, b) => a.pos.y - b.pos.y);
  for (const row of units) drawUnit(row.unit, row.pos, row.side, row.index, now);
  drawEffects(now);
}

function updateMeters() {
  if (!state.displayPlayer.length || !state.displayEnemy.length) return;
  els.playerHp.textContent = formatHp(state.displayPlayer);
  els.enemyHp.textContent = formatHp(state.displayEnemy);
  const pMorale = state.battle?.playerMorale ?? state.preview?.playerMorale ?? 0;
  const eMorale = state.battle?.enemyMorale ?? state.preview?.enemyMorale ?? 0;
  els.playerMorale.textContent = `士氣 ${pMorale}`;
  els.enemyMorale.textContent = `士氣 ${eMorale}`;
}

function frame(now) {
  if (state.screen === "campaign") {
    if (state.playback) processPlayback(now);
    if (state.displayPlayer.length) {
      if (!state.playback && state.lastFx && now - state.lastFx.at > 500) state.lastFx = null;
      updateMeters();
      drawBattlefield(now);
    }
  }
  requestAnimationFrame(frame);
}

// ---------------------------------------------------------------------------
// Event wiring
// ---------------------------------------------------------------------------

$("#brandBtn").addEventListener("click", openMenu);
$("#startBtn").addEventListener("click", async () => {
  audio.click();
  await audio.unlock();
  save = persistSave(localStorage, startExpedition(save, state.selectedSquad));
  beginSector(0);
});
els.continueBtn.addEventListener("click", async () => {
  audio.click();
  await audio.unlock();
  if (campaignActive(save)) beginSector(save.sector);
});
els.campaignMenuBtn.addEventListener("click", () => {
  audio.click();
  openMenu();
});
els.pulseBtn.addEventListener("click", togglePulse);
els.executeBtn.addEventListener("click", executeBattle);
els.skipBtn.addEventListener("click", skipPlayback);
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
    if (!els.settingsModal.hidden) closeSettings();
    else if (!els.overlay.hidden) {
      if (els.upgradeChoices.hidden || !state.pendingUpgrade) openMenu();
    } else if (state.screen === "campaign" && !state.playback) openMenu();
    return;
  }
  if (state.screen !== "campaign" || !els.overlay.hidden || !els.settingsModal.hidden) return;
  if (event.key === "1" || event.key === "2") {
    const sector = SECTORS[state.sectorIndex];
    const id = sector.decisions[Number(event.key) - 1];
    if (id) selectDecision(id);
  }
  if (event.key === "Enter" && !els.executeBtn.disabled) executeBattle();
});

window.addEventListener(
  "pointerdown",
  () => {
    audio.unlock();
  },
  { once: true },
);

renderMenu();
syncSettingsUi();
showScreen("menu");
requestAnimationFrame(frame);
