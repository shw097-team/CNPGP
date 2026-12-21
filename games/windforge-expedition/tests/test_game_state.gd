extends GutTest

const StateScript := preload("res://scripts/core/game_state.gd")


func _start_exploring(seed_value: int = 71041):
	var s = StateScript.new(seed_value)
	s.start_run()
	s.step(Vector2.RIGHT, false, 0.1)
	assert_eq(s.phase, s.Phase.EXPLORE)
	return s


func _collect_zone(s) -> void:
	for node in s.nodes:
		if not bool(node["collected"]):
			s.player_pos = Vector2(node["pos"])
			assert_true(s.interact())
	s.player_pos = s.WORKSHOP_POS


func _repair_to(s, level: int) -> void:
	var guard := 0
	while s.repair_level < level and guard < 6:
		guard += 1
		if not s.interact():
			_collect_zone(s)
			assert_true(s.interact())
	assert_true(s.repair_level >= level)


func _enter_combat(s) -> void:
	_collect_zone(s)
	_repair_to(s, s.stage + 1)
	s.player_pos = s.GATE_POS
	assert_true(s.interact())
	assert_eq(s.phase, s.Phase.COMBAT)


func _win_combat(s) -> void:
	var ticks := 0
	while s.phase == s.Phase.COMBAT and ticks < 4000:
		ticks += 1
		if s.enemies.size() > 0:
			s.player_pos = Vector2(s.enemies[0]["pos"])
		s.step(Vector2.ZERO, true, 0.1)
	assert_ne(s.phase, s.Phase.COMBAT)


func _drive_to_extract(s) -> void:
	var guard := 0
	while s.phase != s.Phase.EXTRACT and guard < 5:
		guard += 1
		if s.phase == s.Phase.EXPLORE:
			_enter_combat(s)
		if s.phase == s.Phase.COMBAT:
			_win_combat(s)
		if s.phase == s.Phase.UPGRADE:
			assert_true(s.choose_upgrade(0))
	assert_eq(s.phase, s.Phase.EXTRACT)


func test_tutorial_transitions_to_explore_with_three_resource_kinds() -> void:
	var s = _start_exploring()
	assert_eq(s.nodes.size(), 4)
	assert_eq(s.repair_level, 0)
	assert_true(s.journey_events.has("tutorial_complete"))


func test_collect_and_repair_gates_follow_costs() -> void:
	var s = _start_exploring()
	s.player_pos = s.GATE_POS
	assert_false(s.interact())
	assert_eq(s.phase, s.Phase.EXPLORE)
	s.player_pos = s.WORKSHOP_POS
	assert_false(s.interact())
	_collect_zone(s)
	assert_eq(int(s.resources["scrap"]), 2)
	assert_eq(int(s.resources["aether"]), 2)
	assert_true(s.interact())
	assert_eq(s.repair_level, 1)
	assert_eq(int(s.resources["scrap"]), 0)
	assert_eq(int(s.resources["aether"]), 1)
	s.player_pos = s.GATE_POS
	assert_true(s.interact())
	assert_eq(s.phase, s.Phase.COMBAT)
	assert_eq(s.enemies.size(), 2)


func test_collect_is_idempotent_and_unknown_node_rejected() -> void:
	var s = _start_exploring()
	var node = s.nodes[0]
	s.player_pos = Vector2(node["pos"])
	assert_true(s.interact())
	assert_true(bool(node["collected"]))
	var before := int(s.resources[node["kind"]])
	assert_false(s.interact())
	assert_eq(int(s.resources[node["kind"]]), before)


func test_stage_progression_upgrade_and_boss_spawn() -> void:
	var s = _start_exploring()
	_enter_combat(s)
	_win_combat(s)
	assert_eq(s.phase, s.Phase.UPGRADE)
	assert_true(s.choose_upgrade(0))
	assert_eq(s.phase, s.Phase.EXPLORE)
	assert_eq(s.stage, 1)
	assert_eq(s.upgrades, ["Storm Edge"])
	assert_eq(s.nodes.size(), 6)
	_enter_combat(s)
	_win_combat(s)
	assert_true(s.choose_upgrade(1))
	assert_eq(s.stage, 2)
	_enter_combat(s)
	assert_true(s.boss_spawned)
	assert_eq(s.enemies.size(), 1)
	assert_eq(s.enemies[0]["kind"], "mire_colossus")
	assert_true(s.enemies[0]["boss"])


func test_full_loop_reaches_end_only_after_extraction() -> void:
	var s = _start_exploring()
	_drive_to_extract(s)
	assert_eq(s.upgrades.size(), 3)
	assert_true(s.boss_defeated)
	assert_false(s.journey_complete)
	assert_false(s.interact())
	s.player_pos = s.EXTRACT_POS
	assert_true(s.interact())
	assert_eq(s.phase, s.Phase.END)
	assert_true(s.journey_complete)
	assert_true(s.journey_events.has("journey_end"))
	assert_true(s.journey_events.has("workshop_repaired:3"))


func test_death_retry_restores_combat_and_full_hp() -> void:
	var s = _start_exploring()
	_enter_combat(s)
	var ticks := 0
	while s.phase != s.Phase.DEAD and ticks < 4000:
		ticks += 1
		s.step(Vector2.ZERO, false, 0.1)
	assert_eq(s.phase, s.Phase.DEAD)
	assert_false(s.can_save())
	assert_true(s.retry())
	assert_eq(s.phase, s.Phase.COMBAT)
	assert_eq(s.player_hp, s.player_max_hp)
	assert_true(s.enemies.size() >= 2)
	assert_false(s.retry())


func test_save_load_explore_and_combat_roundtrip_strict() -> void:
	var s = _start_exploring(71041)
	s.player_pos = Vector2(s.nodes[0]["pos"])
	assert_true(s.interact())
	var saved = JSON.parse_string(JSON.stringify(s.save_dict()))
	var restored = StateScript.new(1)
	assert_true(restored.load_save(saved))
	assert_eq(restored.phase, restored.Phase.EXPLORE)
	assert_eq(restored.resources, s.resources)
	assert_eq(restored.nodes.size(), s.nodes.size())
	assert_eq(restored.repair_level, 0)
	for bad_phase in ["TITLE", "NOPE"]:
		var wrong: Dictionary = saved.duplicate(true)
		wrong["phase"] = bad_phase
		assert_false(restored.load_save(wrong))
	var wrong_schema: Dictionary = saved.duplicate(true)
	wrong_schema["schema_version"] = 1
	assert_false(restored.load_save(wrong_schema))
	var wrong_stage: Dictionary = saved.duplicate(true)
	wrong_stage["stage"] = 2
	assert_false(restored.load_save(wrong_stage))
	var wrong_res: Dictionary = saved.duplicate(true)
	wrong_res["resources"] = {"scrap": 1000, "aether": 0, "gear": 0}
	assert_false(restored.load_save(wrong_res))
	assert_false(restored.load_save_json("{broken"))
	assert_eq(restored.phase, restored.Phase.EXPLORE)

	var c = _start_exploring()
	_enter_combat(c)
	c.step(Vector2.ZERO, false, 0.2)
	var combat_save = JSON.parse_string(JSON.stringify(c.save_dict()))
	var restored_combat = StateScript.new(1)
	assert_true(restored_combat.load_save(combat_save))
	assert_eq(restored_combat.phase, restored_combat.Phase.COMBAT)
	assert_eq(restored_combat.stage, 0)
	assert_eq(restored_combat.enemies.size(), 2)


func test_replay_determinism_and_seed_divergence() -> void:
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
	assert_eq(a.signature(), b.signature())
	assert_ne(a.signature(), c.signature())


func test_multiple_seeds_complete_full_loop() -> void:
	for seed_value in [1, 42, 71041, 99991]:
		var s = _start_exploring(seed_value)
		_drive_to_extract(s)
		s.player_pos = s.EXTRACT_POS
		assert_true(s.interact())
		assert_eq(s.phase, s.Phase.END, "seed must complete: %d" % seed_value)
		assert_eq(s.upgrades.size(), 3)


func test_upgrade_math_and_invalid_choices() -> void:
	var s = _start_exploring()
	_enter_combat(s)
	_win_combat(s)
	assert_false(s.choose_upgrade(-1))
	assert_false(s.choose_upgrade(99))
	assert_true(s.choose_upgrade(2))
	assert_almost_eq(s.move_speed, 5.8, 0.001)
	assert_almost_eq(s.attack_cd, 0.3192, 0.001)
	assert_eq(s.attack_damage, 34.0)
