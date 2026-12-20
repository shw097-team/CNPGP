// Pure, deterministic domain logic for Spectrum Harbor (no DOM access).

export const SAVE_KEY = "cnpgp.spectrum-harbor.save.v1";

// Initial boards are offline-generated from a hidden solution sequence. The game
// itself never needs to know the solution, only the initial visible state.
export const LEVELS = Object.freeze([
  {
    id: "tide-gate",
    name: "潮汐閘口",
    size: 4,
    budget: 6,
    par: 2,
    initial: "0011010110001101",
    blurb: "先從最小的港門熱身。",
    art: "r1_tide",
  },
  {
    id: "lantern-row",
    name: "燈籠長堤",
    size: 4,
    budget: 7,
    par: 3,
    initial: "0111000101000011",
    blurb: "長堤上的燈彼此呼應，別急著連點同一處。",
    art: "r1_lantern",
  },
  {
    id: "moon-pier",
    name: "月影碼頭",
    size: 4,
    budget: 8,
    par: 4,
    initial: "1000000100000010",
    blurb: "月光把角落照得特別清楚。",
    art: "r1_compass",
  },
  {
    id: "fog-bell",
    name: "霧鐘廣場",
    size: 5,
    budget: 9,
    par: 4,
    initial: "0000110000011010001100001",
    blurb: "五乘五的霧陣，聆聽鐘聲的方向。",
    art: "r1_crest",
  },
  {
    id: "grand-beacon",
    name: "大燈塔",
    size: 5,
    budget: 10,
    par: 5,
    initial: "0001100000100000000010000",
    blurb: "最後一段航程。讓整座港灣為你亮起。",
    art: "r1_star",
  },
]);

const DIRECTIONS = Object.freeze([
  [0, 0],
  [1, 0],
  [-1, 0],
  [0, 1],
  [0, -1],
]);

export function parseBoard(level) {
  const bits = level.initial.split("").map((c) => (c === "1" ? 1 : 0));
  if (bits.length !== level.size * level.size) {
    throw new Error("Level initial board has wrong size");
  }
  return bits;
}

export function toggleAt(mask, size, index) {
  const next = mask.map((v) => (v ? 1 : 0));
  const row = Math.floor(index / size);
  const col = index % size;
  for (const [dr, dc] of DIRECTIONS) {
    const r = row + dr;
    const c = col + dc;
    if (r >= 0 && r < size && c >= 0 && c < size) {
      next[r * size + c] ^= 1;
    }
  }
  return next;
}

export function isSolved(mask) {
  return mask.length > 0 && mask.every((v) => v === 1);
}

export function remainingMoves(level, usedMoves) {
  return Math.max(0, level.budget - usedMoves);
}

export function formatTime(ms) {
  const total = Math.max(0, Math.floor(ms / 1000));
  const minutes = String(Math.floor(total / 60)).padStart(2, "0");
  const seconds = String(total % 60).padStart(2, "0");
  return `${minutes}:${seconds}`;
}

export function defaultSave() {
  return {
    schema: 1,
    unlocked: 1,
    completed: [],
    best: {},
    settings: { sfx: true, music: true, reducedMotion: false },
  };
}

function isBool(v) {
  return typeof v === "boolean";
}

export function normalizeSave(raw) {
  const base = defaultSave();
  if (!raw || typeof raw !== "object" || raw.schema !== 1) return base;
  const size = LEVELS.length;
  const unlocked = Number.isInteger(raw.unlocked) ? Math.min(size, Math.max(1, raw.unlocked)) : 1;
  const validIds = new Set(LEVELS.map((l) => l.id));
  const completed = Array.isArray(raw.completed)
    ? [...new Set(raw.completed.filter((id) => validIds.has(id)))]
    : [];
  const best = {};
  if (raw.best && typeof raw.best === "object") {
    for (const level of LEVELS) {
      const rec = raw.best[level.id];
      if (
        rec &&
        typeof rec === "object" &&
        Number.isInteger(rec.moves) &&
        rec.moves >= 0 &&
        Number.isFinite(rec.timeMs) &&
        rec.timeMs >= 0
      ) {
        best[level.id] = { moves: rec.moves, timeMs: Math.floor(rec.timeMs) };
      }
    }
  }
  const settings = base.settings;
  if (raw.settings && typeof raw.settings === "object") {
    if (isBool(raw.settings.sfx)) settings.sfx = raw.settings.sfx;
    if (isBool(raw.settings.music)) settings.music = raw.settings.music;
    if (isBool(raw.settings.reducedMotion)) settings.reducedMotion = raw.settings.reducedMotion;
  }
  return { schema: 1, unlocked, completed, best, settings };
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

export function persistSave(storage, state) {
  storage.setItem(SAVE_KEY, JSON.stringify(normalizeSave(state)));
  return state;
}

export function nextLevelIndex(current) {
  return current + 1 < LEVELS.length ? current + 1 : -1;
}

export function completionSummary(save) {
  const count = save.completed.length;
  if (count === 0) return `已點亮 0 / ${LEVELS.length} 段港灣`;
  if (count === LEVELS.length) return `航程完成 · ${LEVELS.length} / ${LEVELS.length} 段港灣全亮`;
  return `已點亮 ${count} / ${LEVELS.length} 段港灣`;
}

export function recordWin(save, level, moves, timeMs) {
  const next = normalizeSave(save);
  const index = LEVELS.findIndex((l) => l.id === level.id);
  if (!next.completed.includes(level.id)) next.completed.push(level.id);
  next.unlocked = Math.max(next.unlocked, Math.min(LEVELS.length, index + 2));
  const old = next.best[level.id];
  if (!old || moves < old.moves || (moves === old.moves && timeMs < old.timeMs)) {
    next.best[level.id] = { moves, timeMs: Math.floor(timeMs) };
  }
  return next;
}

export function starRating(level, moves) {
  if (moves <= level.par) return 3;
  if (moves <= level.par + 2) return 2;
  return 1;
}
