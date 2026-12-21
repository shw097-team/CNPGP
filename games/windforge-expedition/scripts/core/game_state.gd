class_name WindforgeState
extends RefCounted
## Pure, game-specific fixed-step state for the original Windforge Expedition slice.
## Core CNPGP code never imports this file; it lives only inside this game profile.

const SAVE_VERSION := 1
const PLAYER_START := Vector2(0.0, 2.0)
const ARENA_LIMIT := 9.0
const UPGRADE_OPTIONS: Array[String] = ["Storm Edge", "Ember Heart", "Gale Step"]

enum Phase { TITLE, TUTORIAL, PLAYING, UPGRADE, DEAD, END }

var phase: int = Phase.TITLE
var seed_value: int = 71041
var rng_state: int = 71041
var time: float = 0.0
var stage: int = 0
var player_pos: Vector2 = PLAYER_START
var player_hp: float = 100.0
var player_max_hp: float = 100.0
var attack_damage: float = 34.0
var attack_range: float = 2.9
var move_speed: float = 4.6
var attack_cd: float = 0.38
var attack_timer: float = 0.0
var attack_serial: int = 0
var damage_serial: int = 0
var hit_serial: int = 0
var kills: int = 0
var enemies: Array = []
var upgrades: Array[String] = []
var stage_was_boss: Array[bool] = [false, false, false]
var boss_spawned: bool = false
var boss_defeated: bool = false
var journey_complete: bool = false
var message: String = ""
var journey_events: Array[String] = []
var _next_enemy_id: int = 1


func _init(initial_seed: int = 71041) -> void:
	seed_value = initial_seed
	rng_state = initial_seed & 0x7fffffff
	reset_title()


func reset_title() -> void:
	phase = Phase.TITLE
	rng_state = seed_value & 0x7fffffff
	time = 0.0
	stage = 0
	player_pos = PLAYER_START
	player_max_hp = 100.0
	player_hp = player_max_hp
	attack_damage = 34.0
	attack_range = 2.9
	move_speed = 4.6
	attack_cd = 0.38
	hit_serial = 0
	attack_timer = 0.0
	kills = 0
	enemies = []
	upgrades = []
	boss_spawned = false
	boss_defeated = false
	journey_complete = false
	journey_events = []
	_next_enemy_id = 1
	message = "Windforge Expedition — original procedural 3D slice"


func start_run() -> void:
	reset_title()
	phase = Phase.TUTORIAL
	message = "Tutorial: WASD move • SPACE strike • enter the Cinder Patrol"
	journey_events.append("run_started")


func _rand01() -> float:
	rng_state = (rng_state * 1103515245 + 12345) % 2147483648
	return float(rng_state % 10000) / 10000.0


func _spawn_enemy(kind: String, pos: Vector2) -> void:
	var data: Dictionary = {
		"id": _next_enemy_id,
		"kind": kind,
		"pos": pos,
		"hp": 44.0,
		"max_hp": 48.0,
		"speed": 1.85,
		"damage": 11.0,
		"range": 1.15,
		"cooldown": 0.65,
		"attack_timer": 0.42 + _rand01() * 0.25,
		"boss": false,
	}
	_next_enemy_id += 1
	if kind == "slag_sentry":
		data["hp"] = 64.0
		data["max_hp"] = 64.0
		data["speed"] = 1.35
		data["damage"] = 13.0
		data["range"] = 1.4
		data["cooldown"] = 0.85
	elif kind == "mire_colossus":
		data["hp"] = 260.0
		data["max_hp"] = 260.0
		data["speed"] = 1.15
		data["damage"] = 22.0
		data["range"] = 2.2
		data["cooldown"] = 0.9
		data["boss"] = true
	if stage > 0 and kind != "mire_colossus":
		var mult := 1.0 + 0.25 * float(stage)
		data["hp"] = float(data["hp"]) * mult
		data["max_hp"] = float(data["max_hp"]) * mult
		data["damage"] = float(data["damage"]) * (1.0 + 0.12 * float(stage))
	enemies.append(data)
	journey_events.append("spawn:" + kind)


func _spawn_stage(index: int) -> void:
	if index == 0:
		_spawn_enemy("cinder_hound", Vector2(-3.4, -1.6))
		_spawn_enemy("slag_sentry", Vector2(3.4, -1.6))
		message = "Stage I — break the Cinder Patrol"
	elif index == 1:
		_spawn_enemy("cinder_hound", Vector2(-3.8, 2.2))
		_spawn_enemy("slag_sentry", Vector2(3.8, 2.2))
		message = "Stage II — the slag wardens answer"
	elif index == 2:
		_spawn_enemy("mire_colossus", player_pos + Vector2(0.0, -2.8))
		boss_spawned = true
		message = "Final forge — Mire Colossus awakens"


func _attack() -> void:
	attack_serial += 1
	attack_timer = attack_cd
	var remaining: Array = []
	var hit_any := false
	for enemy in enemies:
		var e: Dictionary = enemy
		if Vector2(e["pos"]).distance_to(player_pos) <= attack_range:
			e["hp"] = float(e["hp"]) - attack_damage
			hit_any = true
			if float(e["hp"]) <= 0.0:
				kills += 1
				journey_events.append("defeat:" + str(e["kind"]))
			else:
				remaining.append(e)
		else:
			remaining.append(e)
	enemies = remaining
	if hit_any:
		hit_serial += 1
	if enemies.is_empty() and phase == Phase.PLAYING:
		_enter_upgrade()


func _enter_upgrade() -> void:
	phase = Phase.UPGRADE
	journey_events.append("upgrade_gate:%d" % stage)
	if stage == 0:
		message = "Choose upgrade I: [1] Storm Edge  [2] Ember Heart  [3] Gale Step"
	elif stage == 1:
		message = "Choose upgrade II: [1] Storm Edge  [2] Ember Heart  [3] Gale Step"
	else:
		boss_defeated = true
		message = "Mire Colossus falls — choose the final boon [1/2/3]"


func choose_upgrade(choice: int) -> bool:
	if phase != Phase.UPGRADE or choice < 0 or choice >= UPGRADE_OPTIONS.size():
		return false
	var selected := UPGRADE_OPTIONS[choice]
	upgrades.append(selected)
	journey_events.append("upgrade:" + selected)
	if selected == "Storm Edge":
		attack_damage += 7.0
		attack_range += 0.15
	elif selected == "Ember Heart":
		player_max_hp += 30.0
		player_hp = minf(player_max_hp, player_hp + 50.0)
	else:
		move_speed += 1.2
		attack_cd = maxf(0.22, attack_cd * 0.84)
	if stage < 2:
		stage += 1
		phase = Phase.PLAYING
		_spawn_stage(stage)
		journey_events.append("stage_started:%d" % stage)
	else:
		phase = Phase.END
		journey_complete = true
		message = "Expedition complete — the forge wind is free"
		journey_events.append("journey_end")
	return true


func retry() -> bool:
	if phase != Phase.DEAD:
		return false
	player_hp = player_max_hp
	enemies = []
	attack_timer = 0.0
	phase = Phase.PLAYING
	_spawn_stage(stage)
	journey_events.append("retry:%d" % stage)
	return true


func phase_name() -> String:
	return ["TITLE", "TUTORIAL", "PLAYING", "UPGRADE", "DEAD", "END"][phase]


func step(input: Vector2, action: bool, dt: float) -> void:
	var delta := clampf(dt, 0.0, 0.1)
	if phase == Phase.TITLE or phase == Phase.UPGRADE or phase == Phase.DEAD or phase == Phase.END:
		return
	time += delta
	if phase == Phase.TUTORIAL:
		if action or input.length() > 0.1:
			phase = Phase.PLAYING
			stage = 0
			message = "Stage I — break the Cinder Patrol"
			journey_events.append("tutorial_complete")
			_spawn_stage(0)
		return

	var direction := input.limit_length(1.0)
	if direction.length() > 0.01:
		player_pos += direction * move_speed * delta
		player_pos.x = clampf(player_pos.x, -ARENA_LIMIT, ARENA_LIMIT)
		player_pos.y = clampf(player_pos.y, -ARENA_LIMIT, ARENA_LIMIT)
	attack_timer = maxf(0.0, attack_timer - delta)
	if action and attack_timer <= 0.0:
		_attack()
	if phase != Phase.PLAYING:
		return

	for enemy in enemies:
		var e: Dictionary = enemy
		e["attack_timer"] = maxf(0.0, float(e["attack_timer"]) - delta)
		var offset: Vector2 = player_pos - Vector2(e["pos"])
		var distance := offset.length()
		if distance > float(e["range"]):
			e["pos"] = Vector2(e["pos"]) + offset.normalized() * float(e["speed"]) * delta
		elif float(e["attack_timer"]) <= 0.0:
			e["attack_timer"] = float(e["cooldown"])
			_damage_player(float(e["damage"]))
			if phase == Phase.DEAD:
				return
	var min_dist := 0.85
	for i in range(enemies.size()):
		var p := Vector2(enemies[i]["pos"])
		var d_player := p - player_pos
		if d_player.length() < min_dist:
			var n := d_player.normalized() if d_player.length() > 0.001 else Vector2.RIGHT
			p = player_pos + n * min_dist
		for j in range(i):
			var other := Vector2(enemies[j]["pos"])
			var d_other := p - other
			if d_other.length() < min_dist:
				var n2 := d_other.normalized() if d_other.length() > 0.001 else Vector2.RIGHT
				p = other + n2 * min_dist
				enemies[j]["pos"] = other - n2 * min_dist * 0.35
		enemies[i]["pos"] = Vector2(clampf(p.x, -ARENA_LIMIT, ARENA_LIMIT), clampf(p.y, -ARENA_LIMIT, ARENA_LIMIT))


func _damage_player(amount: float) -> void:
	player_hp = maxf(0.0, player_hp - amount)
	damage_serial += 1
	if player_hp <= 0.0 and phase == Phase.PLAYING:
		phase = Phase.DEAD
		message = "The forge claimed you — press R to retry"
		journey_events.append("player_death:%d" % stage)


func save_dict() -> Dictionary:
	return {
		"schema_version": SAVE_VERSION,
		"seed": seed_value,
		"stage": stage,
		"player_hp": player_hp,
		"player_max_hp": player_max_hp,
		"attack_damage": attack_damage,
		"attack_range": attack_range,
		"move_speed": move_speed,
		"attack_cd": attack_cd,
		"kills": kills,
		"upgrades": upgrades.duplicate(),
		"boss_spawned": boss_spawned,
		"boss_defeated": boss_defeated,
	}


func load_save(payload: Variant) -> bool:
	if typeof(payload) != TYPE_DICTIONARY:
		return false
	var data: Dictionary = payload
	if not data.has("schema_version") or int(data["schema_version"]) != SAVE_VERSION:
		return false
	for key in ["stage", "player_hp", "player_max_hp", "attack_damage", "attack_range", "move_speed", "attack_cd", "kills", "upgrades"]:
		if not data.has(key):
			return false
	if not (data["upgrades"] is Array):
		return false
	var saved_upgrades: Array = data["upgrades"]
	if saved_upgrades.size() > 3:
		return false
	for item in saved_upgrades:
		if typeof(item) != TYPE_STRING or not UPGRADE_OPTIONS.has(str(item)):
			return false
	var new_stage := int(data["stage"])
	if new_stage < 0 or new_stage > 2:
		return false
	var new_max_hp := float(data["player_max_hp"])
	var new_hp := float(data["player_hp"])
	var new_damage := float(data["attack_damage"])
	var new_range := float(data["attack_range"])
	var new_speed := float(data["move_speed"])
	var new_cd := float(data["attack_cd"])
	var new_kills := int(data["kills"])
	if new_max_hp < 80.0 or new_max_hp > 500.0 or new_hp <= 0.0 or new_hp > new_max_hp:
		return false
	if new_damage < 20.0 or new_damage > 150.0 or new_range < 1.5 or new_range > 8.0:
		return false
	if new_speed < 2.0 or new_speed > 12.0 or new_cd < 0.2 or new_cd > 1.0 or new_kills < 0 or new_kills > 100:
		return false
	if not is_equal_approx(new_max_hp, 100.0 + 30.0 * saved_upgrades.count("Ember Heart")):
		return false
	if not is_equal_approx(new_damage, 34.0 + 7.0 * saved_upgrades.count("Storm Edge")):
		return false
	if not is_equal_approx(new_speed, 4.6 + 1.2 * saved_upgrades.count("Gale Step")):
		return false
	if not is_equal_approx(new_range, 2.9 + 0.15 * saved_upgrades.count("Storm Edge")):
		return false
	if not is_equal_approx(new_cd, 0.38 * pow(0.84, saved_upgrades.count("Gale Step"))):
		return false
	if saved_upgrades.size() != new_stage:
		return false
	if bool(data.get("boss_spawned", false)) and new_stage < 2:
		return false

	seed_value = int(data.get("seed", 71041))
	rng_state = seed_value & 0x7fffffff
	stage = new_stage
	player_pos = PLAYER_START
	player_hp = new_hp
	player_max_hp = new_max_hp
	attack_damage = new_damage
	attack_range = new_range
	move_speed = new_speed
	attack_cd = new_cd
	kills = new_kills
	upgrades.clear()
	for item in saved_upgrades:
		upgrades.append(str(item))
	boss_spawned = bool(data.get("boss_spawned", false))
	boss_defeated = bool(data.get("boss_defeated", false))
	journey_complete = false
	enemies = []
	attack_timer = 0.0
	phase = Phase.PLAYING
	message = "Save restored — stage %d" % (stage + 1)
	_spawn_stage(stage)
	journey_events.append("save_loaded:%d" % stage)
	return true


func load_save_json(raw: String) -> bool:
	var parser := JSON.new()
	if parser.parse(raw) != OK:
		return false
	return load_save(parser.data)


func signature() -> String:
	var enemy_rows: Array = []
	for enemy in enemies:
		var e: Dictionary = enemy
		enemy_rows.append({
			"kind": str(e["kind"]),
			"pos": [snappedf(Vector2(e["pos"]).x, 0.001), snappedf(Vector2(e["pos"]).y, 0.001)],
			"hp": snappedf(float(e["hp"]), 0.001),
			"timer": snappedf(float(e["attack_timer"]), 0.001),
		})
	return JSON.stringify({
		"seed": seed_value,
		"phase": phase,
		"stage": stage,
		"time": snappedf(time, 0.001),
		"player_pos": [snappedf(player_pos.x, 0.001), snappedf(player_pos.y, 0.001)],
		"player_hp": snappedf(player_hp, 0.001),
		"kills": kills,
		"upgrades": upgrades,
		"enemies": enemy_rows,
	})
