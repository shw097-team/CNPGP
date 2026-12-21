extends SceneTree
## Executes the 40 preregistered Windforge gameplay/negative cases without a
## rendering window. The real rendered journey is a separate capture runner.

const StateScript := preload("res://scripts/core/game_state.gd")

var results: Array = []
var failures: int = 0


func _start_exploring(seed_value: int = 71041):
	var s = StateScript.new(seed_value)
	s.start_run()
	s.step(Vector2.RIGHT, false, 0.1)
	return s


func _collect_zone(s) -> void:
	for node in s.nodes:
		if not bool(node["collected"]):
			s.player_pos = Vector2(node["pos"])
			s.interact()
	s.player_pos = s.WORKSHOP_POS


func _repair_to(s, level: int) -> void:
	var guard := 0
	while s.repair_level < level and guard < 6:
		guard += 1
		if not s.interact():
			_collect_zone(s)
			s.interact()


func _enter_combat(s) -> void:
	_collect_zone(s)
	_repair_to(s, s.stage + 1)
	s.player_pos = s.GATE_POS
	s.interact()


func _win_combat(s) -> void:
	var ticks := 0
	while s.phase == s.Phase.COMBAT and ticks < 5000:
		ticks += 1
		if s.enemies.size() > 0:
			s.player_pos = Vector2(s.enemies[0]["pos"])
		s.step(Vector2.ZERO, true, 0.1)


func _drive_to_extract(s) -> void:
	var guard := 0
	while s.phase != s.Phase.EXTRACT and guard < 6:
		guard += 1
		if s.phase == s.Phase.EXPLORE or s.phase == s.Phase.TUTORIAL:
			if s.phase == s.Phase.TUTORIAL:
				s.step(Vector2.RIGHT, false, 0.1)
			_enter_combat(s)
		if s.phase == s.Phase.COMBAT:
			_win_combat(s)
		if s.phase == s.Phase.UPGRADE:
			s.choose_upgrade(0)


func _record(case_id: String, condition: bool, detail: String = "") -> void:
	if not condition:
		failures += 1
	results.append({
		"id": case_id,
		"passed": condition,
		"detail": detail,
		"claim_scope": "TEST_ENV_ONLY_LOCAL_RUNTIME",
	})


func _initialize() -> void:
	var s = StateScript.new(71041)
	_record("WF-CASE-01", s.phase == s.Phase.TITLE, "initial phase=%s" % s.phase_name())

	s = StateScript.new(71041)
	s.start_run()
	_record("WF-CASE-02", s.phase == s.Phase.TUTORIAL and s.journey_events.has("run_started"), "phase=%s" % s.phase_name())
	s.step(Vector2.RIGHT, false, 0.1)
	_record("WF-CASE-03", s.phase == s.Phase.EXPLORE and s.stage == 0, "phase=%s" % s.phase_name())

	s = _start_exploring()
	var kinds := {}
	for node in s.nodes:
		kinds[str(node["kind"])] = true
	_record("WF-CASE-04", s.nodes.size() >= 4 and kinds.size() >= 2, "nodes=%d kinds=%d" % [s.nodes.size(), kinds.size()])

	s = _start_exploring()
	var scrap_count := 0
	var aether_count := 0
	for node in s.nodes:
		if str(node["kind"]) == "scrap":
			scrap_count += 1
		elif str(node["kind"]) == "aether":
			aether_count += 1
	var target_node: Dictionary = {}
	for node in s.nodes:
		if str(node["kind"]) == "scrap" and not bool(node["collected"]):
			target_node = node
			break
	s.player_pos = Vector2(target_node["pos"])
	s.interact()
	_record("WF-CASE-05", int(s.resources["scrap"]) == 1 and bool(target_node["collected"]), "scrap=%d" % int(s.resources["scrap"]))
	var reset_s = _start_exploring()
	var aether_node: Dictionary = {}
	for node in reset_s.nodes:
		if str(node["kind"]) == "aether":
			aether_node = node
			break
	reset_s.player_pos = Vector2(aether_node["pos"])
	reset_s.interact()
	_record("WF-CASE-06", int(reset_s.resources["aether"]) == 1, "aether=%d" % int(reset_s.resources["aether"]))
	var before_scrap := int(s.resources["scrap"])
	var again := s.interact()
	_record("WF-CASE-07", (not again) and int(s.resources["scrap"]) == before_scrap, "idempotent=%s" % str(not again))

	s = _start_exploring()
	s.player_pos = s.WORKSHOP_POS
	var no_cost_repair := s.interact()
	_record("WF-CASE-08", (not no_cost_repair) and s.repair_level == 0, "repair_level=%d" % s.repair_level)
	_collect_zone(s)
	var paid := s.interact()
	_record("WF-CASE-09", paid and s.repair_level == 1 and int(s.resources["scrap"]) == 0 and int(s.resources["aether"]) == 1, "repair=%d resources=%s" % [s.repair_level, str(s.resources)])

	s = _start_exploring()
	s.player_pos = s.GATE_POS
	var gate_locked := s.interact()
	_record("WF-CASE-10", (not gate_locked) and s.phase == s.Phase.EXPLORE, "phase=%s" % s.phase_name())
	_collect_zone(s)
	_repair_to(s, 1)
	s.player_pos = s.GATE_POS
	var gate_open := s.interact()
	_record("WF-CASE-11", gate_open and s.phase == s.Phase.COMBAT, "phase=%s" % s.phase_name())
	_record("WF-CASE-12", s.enemies.size() == 2 and str(s.enemies[0]["kind"]) != str(s.enemies[1]["kind"]), "enemies=%s" % str([s.enemies[0]["kind"], s.enemies[1]["kind"]]))

	var hp_before := float(s.enemies[0]["hp"])
	var serial_before: int = int(s.attack_serial)
	s.player_pos = Vector2(s.enemies[0]["pos"])
	s.step(Vector2.ZERO, true, 0.1)
	_record("WF-CASE-13", float(s.enemies[0]["hp"]) < hp_before and s.attack_serial == serial_before + 1, "hp=%s" % str(s.enemies[0]["hp"]) if s.enemies.size() > 0 else "defeated")
	_win_combat(s)
	_record("WF-CASE-14", s.phase == s.Phase.UPGRADE, "phase=%s" % s.phase_name())
	var bad_low := s.choose_upgrade(-1)
	var bad_high := s.choose_upgrade(9)
	_record("WF-CASE-15", (not bad_low) and (not bad_high) and s.phase == s.Phase.UPGRADE, "phase=%s" % s.phase_name())
	var dmg_before: float = float(s.attack_damage)
	var range_before: float = float(s.attack_range)
	var chosen := s.choose_upgrade(0)
	_record("WF-CASE-16", chosen and is_equal_approx(s.attack_damage, dmg_before + 7.0) and is_equal_approx(s.attack_range, range_before + 0.15), "damage=%s range=%s" % [str(s.attack_damage), str(s.attack_range)])
	_record("WF-CASE-17", s.phase == s.Phase.EXPLORE and s.stage == 1 and s.nodes.size() == 6, "phase=%s stage=%d nodes=%d" % [s.phase_name(), s.stage, s.nodes.size()])

	_collect_zone(s)
	var zone1_res: Dictionary = s.resources.duplicate(true)
	s.player_pos = s.WORKSHOP_POS
	var repair2 := s.interact()
	_record("WF-CASE-18", repair2 and s.repair_level == 2 and int(zone1_res["gear"]) == 2, "repair=%d res=%s" % [s.repair_level, str(zone1_res)])
	s.player_pos = s.GATE_POS
	s.interact()
	_record("WF-CASE-19", s.phase == s.Phase.COMBAT and s.stage == 1 and s.enemies.size() == 3, "phase=%s enemies=%d" % [s.phase_name(), s.enemies.size()])

	# Death/retry cases.
	s = _start_exploring()
	_enter_combat(s)
	var death_ticks := 0
	while s.phase != s.Phase.DEAD and death_ticks < 4000:
		death_ticks += 1
		s.step(Vector2.ZERO, false, 0.1)
	_record("WF-CASE-20", s.phase == s.Phase.DEAD, "phase=%s ticks=%d" % [s.phase_name(), death_ticks])
	_record("WF-CASE-21", not s.can_save(), "can_save=%s" % str(s.can_save()))
	var retry_ok := s.retry()
	_record("WF-CASE-22", retry_ok and s.phase == s.Phase.COMBAT and s.player_hp == s.player_max_hp and s.enemies.size() == 2, "phase=%s hp=%s enemies=%d" % [s.phase_name(), str(s.player_hp), s.enemies.size()])
	_record("WF-CASE-23", not s.retry(), "retry outside dead rejected")

	# Second upgrade and boss zone.
	_win_combat(s)
	s.choose_upgrade(0)
	_enter_combat(s)
	_win_combat(s)
	s.choose_upgrade(0)
	_record("WF-CASE-24", s.phase == s.Phase.EXPLORE and s.stage == 2 and s.nodes.size() == 6, "stage=%d nodes=%d" % [s.stage, s.nodes.size()])
	_collect_zone(s)
	var repair3 := s.interact()
	_record("WF-CASE-25", repair3 and s.repair_level == 3, "repair=%d" % s.repair_level)
	s.player_pos = s.GATE_POS
	s.interact()
	_record("WF-CASE-26", s.phase == s.Phase.COMBAT and s.enemies.size() == 1 and str(s.enemies[0]["kind"]) == "mire_colossus" and bool(s.enemies[0]["boss"]), "enemies=%d" % s.enemies.size())
	_win_combat(s)
	_record("WF-CASE-27", s.phase == s.Phase.UPGRADE and s.boss_defeated, "phase=%s boss_defeated=%s" % [s.phase_name(), str(s.boss_defeated)])
	s.choose_upgrade(0)
	_record("WF-CASE-28", s.phase == s.Phase.EXTRACT and not s.journey_complete, "phase=%s" % s.phase_name())
	s.player_pos = Vector2(3.0, 3.0)
	var early_extract := s.interact()
	_record("WF-CASE-29", (not early_extract) and s.phase == s.Phase.EXTRACT, "phase=%s" % s.phase_name())
	s.player_pos = s.EXTRACT_POS
	var extracted := s.interact()
	_record("WF-CASE-30", extracted and s.phase == s.Phase.END, "phase=%s" % s.phase_name())
	_record("WF-CASE-31", s.journey_complete and s.journey_events.has("journey_end"), "events=%d" % s.journey_events.size())

	# Save/load cases.
	s = _start_exploring(71041)
	s.player_pos = Vector2(s.nodes[0]["pos"])
	s.interact()
	var explore_raw := JSON.stringify(s.save_dict())
	var restored = StateScript.new(1)
	var ok_explore := restored.load_save_json(explore_raw)
	var explore_same: bool = ok_explore and restored.phase == restored.Phase.EXPLORE and restored.resources == s.resources and restored.repair_level == s.repair_level and restored.nodes.size() == s.nodes.size()
	_record("WF-CASE-32", explore_same, "explore roundtrip=%s" % str(explore_same))

	s = _start_exploring(71041)
	_enter_combat(s)
	s.step(Vector2.ZERO, false, 0.2)
	var combat_raw := JSON.stringify(s.save_dict())
	var restored_c = StateScript.new(1)
	var ok_combat := restored_c.load_save_json(combat_raw)
	var combat_same: bool = ok_combat and restored_c.phase == restored_c.Phase.COMBAT and restored_c.stage == s.stage and restored_c.enemies.size() == s.enemies.size()
	_record("WF-CASE-33", combat_same, "combat roundtrip=%s" % str(combat_same))
	_record("WF-CASE-34", not restored_c.load_save_json("{ broken json"), "malformed rejected")
	var bad_schema: Dictionary = s.save_dict()
	bad_schema["schema_version"] = 1
	_record("WF-CASE-35", not restored_c.load_save(bad_schema), "old schema rejected")
	var bad_stage: Dictionary = s.save_dict()
	bad_stage["stage"] = 2
	var bad_resources: Dictionary = s.save_dict()
	bad_resources["resources"] = {"scrap": 1000, "aether": 0, "gear": 0}
	var bad_upgrades: Dictionary = s.save_dict()
	bad_upgrades["upgrades"] = ["NotARealBoon"]
	_record("WF-CASE-36", (not restored_c.load_save(bad_stage)) and (not restored_c.load_save(bad_resources)) and (not restored_c.load_save(bad_upgrades)), "tamper rejected")

	# Determinism.
	var a = _start_exploring(71041)
	var b = _start_exploring(71041)
	var c = _start_exploring(71042)
	var pattern := [Vector2(1, 0), Vector2(0, 1), Vector2(-1, 0), Vector2(0, -1)]
	for tick in range(80):
		var v: Vector2 = pattern[tick % pattern.size()]
		var act := tick % 5 == 0
		a.step(v, act, 0.05)
		b.step(v, act, 0.05)
		c.step(v, act, 0.05)
	_record("WF-CASE-37", a.signature() == b.signature(), "same seed signature equal")
	_record("WF-CASE-38", a.signature() != c.signature(), "changed seed signature differs")
	var all_seeds_ok := true
	var seed_detail := []
	for seed_value in [1, 42, 71041, 99991]:
		var ms = _start_exploring(seed_value)
		_drive_to_extract(ms)
		if ms.phase != ms.Phase.EXTRACT:
			all_seeds_ok = false
		ms.player_pos = ms.EXTRACT_POS
		ms.interact()
		if ms.phase != ms.Phase.END or not ms.journey_complete:
			all_seeds_ok = false
		seed_detail.append("%d:%s" % [seed_value, ms.phase_name()])
	_record("WF-CASE-39", all_seeds_ok, " ".join(seed_detail))
	var title_state = StateScript.new(71041)
	var tutorial_state = StateScript.new(71041)
	tutorial_state.start_run()
	var can_save_ok := (not title_state.can_save()) and (not tutorial_state.can_save()) and tutorial_state.can_save() == false
	tutorial_state.step(Vector2.RIGHT, false, 0.1)
	can_save_ok = can_save_ok and tutorial_state.can_save() == true
	_record("WF-CASE-40", can_save_ok, "can_save TITLE/TUTORIAL/EXPLORE")

	var passed := 0
	for row in results:
		if bool(row["passed"]):
			passed += 1
	var out = {
		"schema_version": 1,
		"kind": "CNPGP_WINDFORGE_GAMEPLAY_CASES_RESULT",
		"claim_scope": "TEST_ENV_ONLY_LOCAL_RUNTIME",
		"formal_qualification": false,
		"host_authenticity_verified": false,
		"total": results.size(),
		"passed": passed,
		"failed": results.size() - passed,
		"ok": failures == 0 and results.size() == 40,
		"cases": results,
	}
	var path := ProjectSettings.globalize_path("user://gameplay-cases-results.json")
	var file := FileAccess.open("user://gameplay-cases-results.json", FileAccess.WRITE)
	if file != null:
		file.store_string(JSON.stringify(out, "\t"))
		file.close()
	print("WINDFORGE_GAMEPLAY_CASES_RESULT %s passed=%d total=%d" % [path, passed, results.size()])
	quit(0 if out["ok"] else 1)
