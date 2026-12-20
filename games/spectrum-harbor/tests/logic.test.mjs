import assert from "node:assert/strict";
import test from "node:test";
import {
  LEVELS,
  completionSummary,
  defaultSave,
  formatTime,
  isSolved,
  loadSave,
  normalizeSave,
  parseBoard,
  recordWin,
  remainingMoves,
  starRating,
  toggleAt,
} from "../src/logic.js";

const SOLUTIONS = {
  "tide-gate": [[0, 0], [2, 2]],
  "lantern-row": [[1, 0], [2, 2], [3, 1]],
  "moon-pier": [[0, 3], [1, 1], [2, 3], [3, 0]],
  "fog-bell": [[0, 1], [1, 3], [3, 0], [4, 2]],
  "grand-beacon": [[0, 0], [1, 2], [2, 4], [3, 1], [4, 3]],
};

test("every level has a valid size and is solvable by its independent solution", () => {
  for (const level of LEVELS) {
    let mask = parseBoard(level);
    assert.equal(mask.length, level.size * level.size);
    for (const [r, c] of SOLUTIONS[level.id]) {
      mask = toggleAt(mask, level.size, r * level.size + c);
    }
    assert.equal(isSolved(mask), true, level.id);
    assert.ok(level.budget >= SOLUTIONS[level.id].length);
    assert.equal(level.par, SOLUTIONS[level.id].length);
  }
});

test("toggle is self-inverse and respects board boundaries", () => {
  const level = LEVELS[0];
  const initial = parseBoard(level);
  for (let i = 0; i < initial.length; i += 1) {
    assert.deepEqual(toggleAt(toggleAt(initial, level.size, i), level.size, i), initial);
  }
  const corner = toggleAt(initial, level.size, 0);
  let diff = 0;
  for (let i = 0; i < corner.length; i += 1) diff += corner[i] !== initial[i] ? 1 : 0;
  assert.equal(diff, 3); // corner toggles self, right, down
});

test("move budget, time formatting and star thresholds", () => {
  const level = LEVELS[0];
  assert.equal(remainingMoves(level, 0), level.budget);
  assert.equal(remainingMoves(level, 999), 0);
  assert.equal(formatTime(0), "00:00");
  assert.equal(formatTime(61_999), "01:01");
  assert.equal(starRating(level, level.par), 3);
  assert.equal(starRating(level, level.par + 2), 2);
  assert.equal(starRating(level, level.budget), 1);
});

test("corrupt or foreign save is normalized to a safe default without throwing", () => {
  const fakeStorage = {
    getItem() {
      return "{not-json";
    },
  };
  assert.deepEqual(loadSave(fakeStorage), defaultSave());
  const dirty = normalizeSave({
    schema: 1,
    unlocked: 999,
    completed: ["tide-gate", "unknown", "tide-gate"],
    best: { "tide-gate": { moves: 4, timeMs: 1200 }, unknown: { moves: 1 } },
    settings: { sfx: "yes", music: false },
  });
  assert.equal(dirty.unlocked, LEVELS.length);
  assert.deepEqual(dirty.completed, ["tide-gate"]);
  assert.equal(dirty.best["tide-gate"].moves, 4);
  assert.equal("unknown" in dirty.best, false);
  assert.equal(dirty.settings.sfx, true);
  assert.equal(dirty.settings.music, false);
});

test("win recording unlocks next level and only improves best score", () => {
  let save = defaultSave();
  save = recordWin(save, LEVELS[0], 4, 5000);
  assert.equal(save.unlocked, 2);
  assert.deepEqual(save.completed, ["tide-gate"]);
  assert.deepEqual(save.best["tide-gate"], { moves: 4, timeMs: 5000 });
  save = recordWin(save, LEVELS[0], 5, 1000);
  assert.deepEqual(save.best["tide-gate"], { moves: 4, timeMs: 5000 });
  save = recordWin(save, LEVELS[0], 4, 900);
  assert.equal(save.best["tide-gate"].timeMs, 900);
  assert.equal(completionSummary(defaultSave()), "已點亮 0 / 5 段港灣");
});
