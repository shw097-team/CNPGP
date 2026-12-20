import assert from "node:assert/strict";
import test from "node:test";
import {
  SECTORS,
  SQUADS,
  applyUpgrade,
  campaignActive,
  createBattle,
  defaultSave,
  loadSave,
  normalizeSave,
  recordSectorWin,
  startExpedition,
} from "../src/sim.js";

test("same seed and inputs produce identical deterministic battle", () => {
  const input = {
    squadId: "aegis",
    sectorIndex: 1,
    decisionId: "overclock",
    usePulse: true,
    upgrades: { armor: 1, strike: 1, resolve: 0 },
    seed: 424242,
  };
  const a = createBattle(input);
  const b = createBattle(input);
  assert.deepEqual(a.events, b.events);
  assert.equal(a.winner, b.winner);
  assert.equal(a.rounds, b.rounds);
  assert.equal(a.hpLeft, b.hpLeft);
  assert.ok(a.events.some((e) => e.type === "ATTACK"));
  assert.ok(a.events.some((e) => e.type === "ROUND"));
});

test("different seed changes the stochastic attack sequence", () => {
  const base = { squadId: "vector", sectorIndex: 0, decisionId: "flank", usePulse: false, upgrades: null };
  const a = createBattle({ ...base, seed: 1 });
  const b = createBattle({ ...base, seed: 2 });
  assert.notDeepEqual(a.events, b.events);
});

test("every squad can complete the three-sector campaign through the normal progression", () => {
  for (const squadId of Object.keys(SQUADS)) {
    let save = startExpedition(defaultSave(), squadId);
    assert.equal(campaignActive(save) || save.sector === 0, true);
    for (const sector of SECTORS) {
      const battle = createBattle({
        squadId,
        sectorIndex: sector.index,
        decisionId: sector.decisions[0],
        usePulse: true,
        upgrades: save.upgrades,
      });
      assert.equal(battle.winner, "player", `${squadId}/${sector.id}`);
      save = recordSectorWin(save, battle);
      if (sector.upgrades.length) save = applyUpgrade(save, sector.upgrades[0]);
    }
    assert.equal(save.sector, SECTORS.length);
    assert.ok(save.completed.includes("campaign"));
    assert.equal(save.credits, SECTORS.reduce((s, x) => s + x.reward, 0));
    assert.equal(campaignActive(save), false);
  }
});

test("a real losing battle is possible and does not grant rewards", () => {
  const battle = createBattle({
    squadId: "cipher",
    sectorIndex: 2,
    decisionId: "rally",
    usePulse: false,
    upgrades: { armor: 0, strike: 0, resolve: 0 },
  });
  assert.equal(battle.winner, "enemy");
  const save = { ...defaultSave(), squad: "cipher", sector: 2 };
  const after = recordSectorWin(save, battle);
  assert.equal(after.credits, 0);
  assert.equal(after.sector, 2);
  assert.equal(after.completed.includes("campaign"), false);
});

test("decision availability and invalid squads fail closed", () => {
  assert.throws(() => createBattle({ squadId: "unknown", sectorIndex: 0, decisionId: null }));
  assert.throws(() => createBattle({ squadId: "aegis", sectorIndex: 0, decisionId: "scan" }));
  const allowed = createBattle({ squadId: "aegis", sectorIndex: 0, decisionId: "flank" });
  assert.equal(allowed.decisionId, "flank");
});

test("hold decision raises armor and pulse damages every enemy", () => {
  const preview = createBattle({ squadId: "aegis", sectorIndex: 0, decisionId: null });
  const hold = createBattle({ squadId: "aegis", sectorIndex: 0, decisionId: "hold", usePulse: false });
  assert.equal(hold.initialPlayer[0].armor, preview.initialPlayer[0].armor + 4);
  const pulse = createBattle({ squadId: "aegis", sectorIndex: 0, decisionId: "hold", usePulse: true });
  const pulseEvent = pulse.events.find((e) => e.type === "PULSE");
  assert.ok(pulseEvent);
  assert.equal(pulseEvent.targets.length, 3);
  assert.ok(pulseEvent.targets.every((t) => t.hpLeft === t.hpLeft && t.damage > 0));
});

test("corrupt save falls back safely and upgrades survive normalized reload", () => {
  assert.deepEqual(
    loadSave({
      getItem() {
        return "{broken";
      },
    }),
    defaultSave(),
  );
  const dirty = normalizeSave({
    schema: 1,
    squad: "no-such-squad",
    sector: 99,
    credits: -5,
    upgrades: { armor: 99, strike: "x", resolve: 2 },
    completed: ["campaign", 7],
    best: { "outer-gate": { rounds: 3, hpLeft: 120.9, credits: 120 }, bad: { rounds: 1 } },
    settings: { sfx: false, music: "yes", reducedMotion: true },
  });
  assert.equal(dirty.squad, null);
  assert.equal(dirty.sector, 3);
  assert.equal(dirty.credits, 0);
  assert.equal(dirty.upgrades.armor, 3);
  assert.equal(dirty.upgrades.strike, 0);
  assert.equal(dirty.upgrades.resolve, 2);
  assert.deepEqual(dirty.completed, ["campaign"]);
  assert.equal(dirty.best["outer-gate"].hpLeft, 120);
  assert.equal("bad" in dirty.best, false);
  assert.equal(dirty.settings.sfx, false);
  assert.equal(dirty.settings.music, true);
  assert.equal(dirty.settings.reducedMotion, true);
});
