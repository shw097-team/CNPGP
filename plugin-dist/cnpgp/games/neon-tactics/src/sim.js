// Pure, deterministic tactical auto-battler simulation (no DOM access).
// The same core rules run under Node tests and the browser playback layer.

export const SAVE_KEY = "cnpgp.neon-tactics.save.v1";

export const SQUADS = Object.freeze({
  aegis: {
    id: "aegis",
    name: "鐵壁衛隊",
    tag: "AEGIS",
    emblem: "r2_aegis",
    color: "#f5b760",
    summary: "高耐久與護甲，適合穩健推進。",
    morale: 66,
    teamArmor: 2,
    teamHp: 15,
    units: [
      { id: "p-aegis-1", name: "壁壘甲", hp: 122, atk: 12, armor: 4, speed: 1, support: false },
      { id: "p-aegis-2", name: "盾衛乙", hp: 108, atk: 11, armor: 4, speed: 1, support: false },
      { id: "p-aegis-3", name: "鏈核", hp: 86, atk: 9, armor: 2, speed: 2, support: true },
    ],
  },
  vector: {
    id: "vector",
    name: "疾風打擊",
    tag: "VECTOR",
    emblem: "r2_vector",
    color: "#70e0d0",
    summary: "高速連擊與側翼爆發，先手壓制。",
    morale: 62,
    teamArmor: 0,
    teamHp: 0,
    units: [
      { id: "p-vector-1", name: "鋒刃甲", hp: 86, atk: 17, armor: 1, speed: 3, support: false },
      { id: "p-vector-2", name: "弧光乙", hp: 84, atk: 16, armor: 1, speed: 3, support: false },
      { id: "p-vector-3", name: "回聲", hp: 72, atk: 12, armor: 0, speed: 4, support: true },
    ],
  },
  cipher: {
    id: "cipher",
    name: "諧振支援",
    tag: "CIPHER",
    emblem: "r2_cipher",
    color: "#ff9a71",
    summary: "高士氣、支援鏈與持續修復。",
    morale: 80,
    teamArmor: 1,
    teamHp: 6,
    units: [
      { id: "p-cipher-1", name: "諧振官", hp: 86, atk: 12, armor: 1, speed: 2, support: true },
      { id: "p-cipher-2", name: "修復師", hp: 82, atk: 10, armor: 1, speed: 2, support: true },
      { id: "p-cipher-3", name: "脈衝手", hp: 78, atk: 14, armor: 0, speed: 3, support: false },
    ],
  },
});

export const DECISIONS = Object.freeze({
  hold: {
    id: "hold",
    name: "穩定陣線",
    glyph: "◈",
    desc: "全隊護甲 +4，士氣 +2。",
    effect: "armor+4 · morale+2",
  },
  flank: {
    id: "flank",
    name: "側翼突擊",
    glyph: "➤",
    desc: "全隊攻擊 +25%，我方取得先手。",
    effect: "atk×1.25 · first",
  },
  overclock: {
    id: "overclock",
    name: "過載火力",
    glyph: "ϟ",
    desc: "全隊攻擊 +35%，士氣 -8。",
    effect: "atk×1.35 · morale-8",
  },
  scan: {
    id: "scan",
    name: "弱點掃描",
    glyph: "◎",
    desc: "敵方全體護甲 -2，持續本場戰鬥。",
    effect: "enemy armor-2",
  },
  rally: {
    id: "rally",
    name: "戰術鼓舞",
    glyph: "✶",
    desc: "士氣 +12，全隊戰前修復 10% 生命。",
    effect: "morale+12 · heal 10%",
  },
});

export const SECTORS = Object.freeze([
  {
    id: "outer-gate",
    index: 0,
    name: "外環閘門",
    codename: "SECTOR 01 · OUTER GATE",
    brief: "突破哨兵巡邏網，為遠征建立第一個落腳點。",
    reward: 120,
    seed: 1001,
    decisions: ["hold", "flank"],
    upgrades: ["armor", "strike"],
    enemy: {
      morale: 48,
      units: [
        { id: "e-1", name: "哨兵 α", hp: 68, atk: 10, armor: 1, speed: 2, support: false },
        { id: "e-2", name: "哨兵 β", hp: 62, atk: 10, armor: 1, speed: 2, support: false },
        { id: "e-3", name: "巡邏核", hp: 56, atk: 9, armor: 0, speed: 3, support: true },
      ],
    },
  },
  {
    id: "reactor-walk",
    index: 1,
    name: "熔芯迴廊",
    codename: "SECTOR 02 · REACTOR WALK",
    brief: "敵方重裝單位進駐，走廊內的每一次決策都會被放大。",
    reward: 180,
    seed: 1002,
    decisions: ["overclock", "scan"],
    upgrades: ["strike", "resolve"],
    enemy: {
      morale: 58,
      units: [
        { id: "e-1", name: "熔芯衛士", hp: 96, atk: 14, armor: 3, speed: 1, support: false },
        { id: "e-2", name: "爆裂蜘蛛", hp: 72, atk: 15, armor: 1, speed: 3, support: false },
        { id: "e-3", name: "訊號干擾器", hp: 64, atk: 10, armor: 1, speed: 2, support: true },
      ],
    },
  },
  {
    id: "core-spire",
    index: 2,
    name: "核心尖塔",
    codename: "SECTOR 03 · CORE SPIRE",
    brief: "切斷核心守衛的支援鏈，完成這次遠征。",
    reward: 300,
    seed: 1003,
    decisions: ["rally", "hold"],
    upgrades: [],
    enemy: {
      morale: 64,
      units: [
        { id: "e-1", name: "核心守衛", hp: 142, atk: 17, armor: 4, speed: 2, support: false },
        { id: "e-2", name: "光弧節點", hp: 82, atk: 14, armor: 2, speed: 3, support: false },
        { id: "e-3", name: "中繼核", hp: 70, atk: 11, armor: 1, speed: 1, support: true },
      ],
    },
  },
]);

export const UPGRADES = Object.freeze({
  armor: { id: "armor", name: "合金鍍層", desc: "全隊護甲 +2", glyph: "⬡" },
  strike: { id: "strike", name: "相位彈芯", desc: "全隊攻擊 +2", glyph: "⌁" },
  resolve: { id: "resolve", name: "共振核心", desc: "全隊生命 +12、士氣 +5", glyph: "✦" },
});

function clamp(v, lo, hi) {
  return Math.min(hi, Math.max(lo, v));
}

export function defaultSave() {
  return {
    schema: 1,
    squad: null,
    sector: 0,
    credits: 0,
    upgrades: { armor: 0, strike: 0, resolve: 0 },
    completed: [],
    best: {},
    settings: { sfx: true, music: true, reducedMotion: false },
  };
}

export function normalizeSave(raw) {
  const base = defaultSave();
  if (!raw || typeof raw !== "object" || raw.schema !== 1) return base;
  if (raw.squad && Object.hasOwn(SQUADS, raw.squad)) base.squad = raw.squad;
  base.sector = Number.isInteger(raw.sector) ? clamp(raw.sector, 0, 3) : 0;
  base.credits = Number.isFinite(raw.credits) && raw.credits >= 0 ? Math.floor(raw.credits) : 0;
  if (raw.upgrades && typeof raw.upgrades === "object") {
    for (const id of Object.keys(UPGRADES)) {
      const n = raw.upgrades[id];
      base.upgrades[id] = Number.isInteger(n) ? clamp(n, 0, 3) : 0;
    }
  }
  base.completed = Array.isArray(raw.completed) ? [...new Set(raw.completed.filter((x) => typeof x === "string"))] : [];
  if (raw.best && typeof raw.best === "object") {
    for (const s of SECTORS) {
      const rec = raw.best[s.id];
      if (rec && Number.isInteger(rec.rounds) && rec.rounds >= 0 && Number.isFinite(rec.hpLeft)) {
        base.best[s.id] = { rounds: rec.rounds, hpLeft: Math.floor(rec.hpLeft), credits: Math.max(0, Math.floor(rec.credits || 0)) };
      }
    }
  }
  if (raw.settings && typeof raw.settings === "object") {
    for (const key of ["sfx", "music", "reducedMotion"]) {
      if (typeof raw.settings[key] === "boolean") base.settings[key] = raw.settings[key];
    }
  }
  return base;
}

export function loadSave(storage) {
  try {
    const text = storage.getItem(SAVE_KEY);
    if (!text) return defaultSave();
    return normalizeSave(JSON.parse(text));
  } catch {
    return defaultSave();
  }
}

export function persistSave(storage, save) {
  const normalized = normalizeSave(save);
  storage.setItem(SAVE_KEY, JSON.stringify(normalized));
  return normalized;
}

export function createRng(seed) {
  let state = (Number(seed) || 1) >>> 0;
  return () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 0x100000000;
  };
}

function cloneUnits(units, side) {
  return units.map((u) => ({ ...u, side, maxHp: u.hp, alive: u.hp > 0 }));
}

function living(units) {
  return units.filter((u) => u.alive);
}

function teamMoraleMultiplier(morale) {
  return 0.86 + clamp(morale, 0, 100) / 320;
}

function supportBonus(units) {
  return living(units).filter((u) => u.support).length;
}

function applyUpgradeStats(units, upgrades) {
  const armor = upgrades?.armor || 0;
  const strike = upgrades?.strike || 0;
  const resolve = upgrades?.resolve || 0;
  for (const u of units) {
    u.maxHp += resolve * 12;
    u.hp = u.maxHp;
    u.atk += strike * 2;
    u.armor += armor * 2;
  }
}

function healUnit(target, amount, events, round) {
  if (!target.alive) return;
  const before = target.hp;
  target.hp = Math.min(target.maxHp, target.hp + amount);
  if (target.hp > before) {
    events.push({ type: "HEAL", round, target: target.id, amount: target.hp - before, hpLeft: target.hp });
  }
}

export function createBattle({ squadId, sectorIndex, decisionId = null, usePulse = false, upgrades = null, seed = null }) {
  const squad = SQUADS[squadId];
  const sector = SECTORS[sectorIndex];
  if (!squad) throw new Error(`Unknown squad: ${squadId}`);
  if (!sector) throw new Error(`Unknown sector: ${sectorIndex}`);
  if (decisionId !== null && !sector.decisions.includes(decisionId)) {
    throw new Error(`Decision ${decisionId} is not available in ${sector.id}`);
  }
  const rng = createRng(seed ?? sector.seed);
  const player = cloneUnits(squad.units, "player");
  const enemy = cloneUnits(sector.enemy.units, "enemy");
  applyUpgradeStats(player, upgrades);
  const decision = decisionId ? DECISIONS[decisionId] : null;
  let playerMorale = clamp(squad.morale + (upgrades?.resolve || 0) * 5, 0, 100);
  let enemyMorale = sector.enemy.morale;
  let playerFirst = false;
  for (const u of player) {
    u.hp = Math.min(u.maxHp, u.hp + squad.teamHp);
    u.armor += squad.teamArmor;
  }

  const events = [];
  if (decision) {
    if (decision.id === "hold") {
      player.forEach((u) => (u.armor += 4));
      playerMorale = clamp(playerMorale + 2, 0, 100);
    } else if (decision.id === "flank") {
      player.forEach((u) => (u.atk = Math.round(u.atk * 1.25 * 100) / 100));
      playerFirst = true;
    } else if (decision.id === "overclock") {
      player.forEach((u) => (u.atk = Math.round(u.atk * 1.35 * 100) / 100));
      playerMorale = clamp(playerMorale - 8, 0, 100);
    } else if (decision.id === "scan") {
      enemy.forEach((u) => (u.armor = Math.max(0, u.armor - 2)));
    } else if (decision.id === "rally") {
      playerMorale = clamp(playerMorale + 12, 0, 100);
      player.forEach((u) => {
        const before = u.hp;
        u.hp = Math.min(u.maxHp, u.hp + Math.ceil(u.maxHp * 0.1));
        if (u.hp > before) events.push({ type: "HEAL", round: 0, target: u.id, amount: u.hp - before, hpLeft: u.hp });
      });
    }
  }
  const initialPlayer = player.map((u) => ({ ...u }));
  const initialEnemy = enemy.map((u) => ({ ...u }));

  if (usePulse) {
    const damage = 10 + supportBonus(player) * 4 + Math.floor((upgrades?.strike || 0) / 2);
    const targets = enemy
      .filter((u) => u.alive)
      .map((u) => {
        u.hp = Math.max(0, u.hp - damage);
        if (u.hp === 0) u.alive = false;
        return { id: u.id, damage, hpLeft: u.hp };
      });
    events.push({ type: "PULSE", round: 0, damage, targets });
  }

  let round = 0;
  const maxRounds = 12;
  const applyDownEffect = (lost, side) => {
    if (side === "player") enemyMorale = clamp(enemyMorale + 3, 0, 100);
    else playerMorale = clamp(playerMorale + 4, 0, 100);
    void lost;
  };

  while (living(player).length && living(enemy).length && round < maxRounds) {
    round += 1;
    events.push({ type: "ROUND", round });
    // Support chain heals the most injured living ally once per round.
    for (const supportUnit of living(player).filter((u) => u.support)) {
      const candidates = living(player).filter((u) => u.hp < u.maxHp).sort((a, b) => a.hp / a.maxHp - b.hp / b.maxHp);
      if (candidates.length) healUnit(candidates[0], 4 + supportBonus(player) * 2, events, round);
    }
    for (const supportUnit of living(enemy).filter((u) => u.support)) {
      const candidates = living(enemy).filter((u) => u.hp < u.maxHp).sort((a, b) => a.hp / a.maxHp - b.hp / b.maxHp);
      if (candidates.length) healUnit(candidates[0], 3 + supportBonus(enemy), events, round);
    }

    const order = [...living(player), ...living(enemy)].sort((a, b) => {
      if (b.speed !== a.speed) return b.speed - a.speed;
      if (a.side !== b.side) {
        const aFirst = (a.side === "player" && playerFirst) || (a.side === "enemy" && !playerFirst);
        return aFirst ? -1 : 1;
      }
      return a.id.localeCompare(b.id);
    });

    for (const actor of order) {
      if (!actor.alive) continue;
      const ownSide = actor.side === "player" ? player : enemy;
      const foeSide = actor.side === "player" ? enemy : player;
      const foes = living(foeSide);
      if (!foes.length) break;
      const ownMorale = actor.side === "player" ? playerMorale : enemyMorale;
      const supportAtk = supportBonus(ownSide) * (actor.support ? 1 : 2);
      const variance = 0.92 + rng() * 0.16;
      const target = foes[Math.floor(rng() * foes.length) % foes.length];
      const raw = (actor.atk + supportAtk) * teamMoraleMultiplier(ownMorale) * variance;
      const damage = Math.max(1, Math.round(raw - target.armor));
      target.hp = Math.max(0, target.hp - damage);
      const wasAlive = target.alive;
      if (target.hp === 0) target.alive = false;
      events.push({
        type: "ATTACK",
        round,
        actor: actor.id,
        actorSide: actor.side,
        target: target.id,
        targetSide: target.side,
        damage,
        hpLeft: target.hp,
      });
      if (wasAlive && !target.alive) {
        events.push({ type: "DOWN", round, unit: target.id, side: target.side });
        applyDownEffect(target, target.side);
      }
      if (!living(foeSide).length) break;
    }
  }

  let winner;
  if (!living(player).length && living(enemy).length) winner = "enemy";
  else if (!living(enemy).length && living(player).length) winner = "player";
  else if (!living(enemy).length) winner = "player";
  else if (!living(player).length) winner = "enemy";
  else {
    const playerHp = living(player).reduce((s, u) => s + u.hp, 0);
    const enemyHp = living(enemy).reduce((s, u) => s + u.hp, 0);
    winner = playerHp > enemyHp ? "player" : "enemy";
  }
  const hpLeft = living(player).reduce((s, u) => s + u.hp, 0);
  return {
    squadId,
    sectorIndex,
    decisionId,
    usePulse,
    seed: seed ?? sector.seed,
    winner,
    rounds: round,
    playerMorale,
    enemyMorale,
    initialPlayer,
    initialEnemy,
    player,
    enemy,
    hpLeft,
    events,
    creditsReward: winner === "player" ? sector.reward : 0,
  };
}

export function startExpedition(save, squadId) {
  const normalized = normalizeSave(save);
  if (!Object.hasOwn(SQUADS, squadId)) throw new Error("Unknown squad");
  normalized.squad = squadId;
  normalized.sector = 0;
  normalized.credits = 0;
  normalized.upgrades = { armor: 0, strike: 0, resolve: 0 };
  normalized.completed = [];
  return normalized;
}

export function recordSectorWin(save, battle) {
  const normalized = normalizeSave(save);
  const sector = SECTORS[battle.sectorIndex];
  if (!sector || battle.winner !== "player") return normalized;
  normalized.credits += sector.reward;
  const prev = normalized.best[sector.id];
  const candidate = { rounds: battle.rounds, hpLeft: battle.hpLeft, credits: sector.reward };
  if (!prev || candidate.rounds < prev.rounds || (candidate.rounds === prev.rounds && candidate.hpLeft > prev.hpLeft)) {
    normalized.best[sector.id] = candidate;
  }
  if (battle.sectorIndex + 1 >= SECTORS.length) {
    normalized.sector = SECTORS.length;
    if (!normalized.completed.includes("campaign")) normalized.completed.push("campaign");
  } else {
    normalized.sector = battle.sectorIndex + 1;
  }
  return normalized;
}

export function applyUpgrade(save, upgradeId) {
  const normalized = normalizeSave(save);
  if (!Object.hasOwn(UPGRADES, upgradeId)) throw new Error("Unknown upgrade");
  if (normalized.upgrades[upgradeId] >= 3) throw new Error("Upgrade capped");
  normalized.upgrades[upgradeId] += 1;
  return normalized;
}

export function campaignActive(save) {
  return Boolean(save.squad) && save.sector > 0 && save.sector < SECTORS.length && !save.completed.includes("campaign");
}

export function formatHp(units) {
  const alive = units.filter((u) => u.alive);
  const cur = alive.reduce((sum, u) => sum + u.hp, 0);
  const max = units.reduce((sum, u) => sum + u.maxHp, 0);
  return `${cur}/${max}`;
}
