extends GutTest

const StateScript := preload("res://scripts/core/game_state.gd")


func _start_playing(seed_value: int = 71041):
	var s = StateScript.new(seed_value)
	s.start_run()
	s.step(Vector2.ZERO, true, 0.1)
	assert_eq(s.phase, s.Phase.PLAYING)
	return s


func _drive_to_end(s) -> void:
	var ticks := 0
	while s.phase != s.Phase.END and ticks < 4000:
		ticks += 1
		if s.phase == s.Phase.UPGRADE:
			assert_true(s.choose_upgrade(0))
		elif s.phase == s.Phase.PLAYING:
			s.step(Vector2.ZERO, true, 0.1)
	assert_eq(s.phase, s.Phase.END, "journey should finish within bounded ticks")


func test_tutorial_to_stage0_spawns_two_archetypes_and_has_original_copy() -> void:
	var s = StateScript.new(71041)
	assert_eq(s.phase, s.Phase.TITLE)
	s.start_run()
	assert_eq(s.phase, s.Phase.TUTORIAL)
	s.step(Vector2.RIGHT, false, 0.1)
	assert_eq(s.phase, s.Phase.PLAYING)
	assert_eq(s.enemies.size(), 2)
	assert_eq(s.enemies[0]["kind"], "cinder_hound")
	assert_eq(s.enemies[1]["kind"], "slag_sentry")
	assert_true(s.journey_events.has("tutorial_complete"))
	assert_true("Windforge" in s.message or "Stage" in s.message)


func test_deterministic_replay_and_changed_input_diverges() -> void:
	var a = _start_playing(71041)
	var b = _start_playing(71041)
	var c = _start_playing(71042)
	var pattern := [Vector2(1, 0), Vector2(0, 1), Vector2(-1, 0), Vector2(0, -1)]
	for tick in range(120):
		var v: Vector2 = pattern[tick % pattern.size()]
		var act := tick % 7 == 0
		a.step(v, act, 0.05)
		b.step(v, act, 0.05)
		c.step(v, act, 0.05)
	assert_eq(a.signature(), b.signature())
	assert_ne(a.signature(), c.signature())


func test_full_slice_end_uses_three_upgrades_boss_and_complete_events() -> void:
	var s = _start_playing(71041)
	_drive_to_end(s)
	assert_eq(s.upgrades.size(), 3)
	assert_eq(s.kills, 5)
	assert_true(s.boss_spawned)
	assert_true(s.boss_defeated)
	assert_true(s.journey_complete)
	assert_true(s.journey_events.has("journey_end"))
	assert_true(s.journey_events.has("defeat:mire_colossus"))


func test_death_without_attack_and_retry_restores_current_stage() -> void:
	var s = _start_playing(71041)
	var ticks := 0
	while s.phase != s.Phase.DEAD and ticks < 3000:
		ticks += 1
		s.step(Vector2.ZERO, false, 0.1)
	assert_eq(s.phase, s.Phase.DEAD)
	assert_true(s.journey_events.has("player_death:0"))
	assert_true(s.retry())
	assert_eq(s.phase, s.Phase.PLAYING)
	assert_eq(s.enemies.size(), 2)
	assert_eq(s.player_hp, s.player_max_hp)
	assert_true(s.journey_events.has("retry:0"))


func test_upgrade_entry_validation_and_boss_spawn_after_two_choices() -> void:
	var s = _start_playing(71041)
	var ticks := 0
	while s.phase != s.Phase.UPGRADE and ticks < 1000:
		ticks += 1
		s.step(Vector2.ZERO, true, 0.1)
	assert_eq(s.phase, s.Phase.UPGRADE)
	assert_false(s.choose_upgrade(-1))
	assert_false(s.choose_upgrade(3))
	assert_true(s.choose_upgrade(0))
	assert_eq(s.stage, 1)
	ticks = 0
	while s.phase != s.Phase.UPGRADE and ticks < 1500:
		ticks += 1
		s.step(Vector2.ZERO, true, 0.1)
	assert_eq(s.phase, s.Phase.UPGRADE)
	assert_true(s.choose_upgrade(0))
	assert_eq(s.stage, 2)
	assert_true(s.boss_spawned)
	assert_eq(s.enemies.size(), 1)
	assert_eq(s.enemies[0]["kind"], "mire_colossus")
	assert_true(s.enemies[0]["boss"])


func test_save_roundtrip_and_malformed_or_old_schema_rejection() -> void:
	var s = _start_playing(71041)
	var ticks := 0
	while s.phase != s.Phase.UPGRADE and ticks < 1000:
		ticks += 1
		s.step(Vector2.ZERO, true, 0.1)
	assert_true(s.choose_upgrade(1))
	var payload = JSON.parse_string(JSON.stringify(s.save_dict()))
	var restored = StateScript.new(1)
	assert_true(restored.load_save(payload))
	assert_eq(restored.phase, restored.Phase.PLAYING)
	assert_eq(restored.stage, 1)
	assert_eq(restored.upgrades, ["Ember Heart"])
	assert_eq(restored.player_max_hp, 130.0)
	assert_eq(restored.enemies.size(), 2)
	assert_true(restored.journey_events.has("save_loaded:1"))

	var bad_version: Dictionary = payload.duplicate(true)
	bad_version["schema_version"] = 0
	assert_false(restored.load_save(bad_version))
	var bad_hp: Dictionary = payload.duplicate(true)
	bad_hp["player_hp"] = 9999
	assert_false(restored.load_save(bad_hp))
	var dead_hp: Dictionary = payload.duplicate(true)
	dead_hp["player_hp"] = 0.0
	assert_false(restored.load_save(dead_hp))
	var missing: Dictionary = payload.duplicate(true)
	missing.erase("upgrades")
	assert_false(restored.load_save(missing))
	assert_false(restored.load_save_json("{not valid json"))
	assert_false(restored.load_save("not a dictionary"))
	assert_eq(restored.phase, restored.Phase.PLAYING)
	assert_eq(restored.stage, 1)


func test_upgrade_math_and_stage_bounds_are_consistent() -> void:
	var s = _start_playing(71041)
	var ticks := 0
	while s.phase != s.Phase.UPGRADE and ticks < 1000:
		ticks += 1
		s.step(Vector2.ZERO, true, 0.1)
	assert_true(s.choose_upgrade(2))
	assert_almost_eq(s.move_speed, 5.8, 0.001)
	assert_almost_eq(s.attack_cd, 0.3192, 0.001)
	assert_eq(s.player_max_hp, 100.0)
	assert_eq(s.attack_damage, 34.0)
	assert_true(s.choose_upgrade(99) == false)


func test_multiple_seeds_remain_winnable_while_idle_is_lethal() -> void:
	for seed_value in [1, 2, 42, 71041, 99991]:
		var active = _start_playing(seed_value)
		_drive_to_end(active)
		assert_eq(active.phase, active.Phase.END, "seed should be winnable: %d" % seed_value)
		var idle = _start_playing(seed_value)
		var ticks := 0
		while idle.phase != idle.Phase.DEAD and ticks < 2000:
			ticks += 1
			idle.step(Vector2.ZERO, false, 0.1)
		assert_eq(idle.phase, idle.Phase.DEAD, "idle player should be defeated: %d" % seed_value)
		assert_true(idle.kills == 0)
