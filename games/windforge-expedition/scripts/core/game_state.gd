class_name WindforgeState
extends RefCounted
## Deterministic original Windforge Expedition full core loop.
## Rules live only in this game profile; CNPGP core stays game-neutral.

const SAVE_VERSION := 2
const PLAYER_START := Vector2(0.0, 1.5)
const WORKSHOP_POS := Vector2(0.0, 1.5)
const GATE_POS := Vector2(0.0, -4.5)
const EXTRACT_POS := Vector2(0.0, -3.0)
const ARENA_LIMIT := 12.0
const COLLECT_RADIUS := 1.45
const INTERACT_RADIUS := 1.9
const UPGRADE_OPTIONS: Array[String] = ["Storm Edge", "Ember Heart", "Gale Step"]
const RESOURCE_KINDS: Array[String] = ["scrap", "aether", "gear"]

enum Phase { TITLE, TUTORIAL, EXPLORE, COMBAT, UPGRADE, EXTRACT, DEAD, END }

var phase: int = Phase.TITLE
var seed_value: int = 71041
var rng_state: int = 71041
var time: float = 0.0
var stage: int = 0
var repair_level: int = 0
var resources: Dictionary = {"scrap": 0, "aether": 0, "gear": 0}
var nodes: Array = []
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
var boss_spawned: bool = false
var boss_defeated: bool = false
var journey_complete: bool = false
var message: String = ""
var journey_events: Array[String] = []
var _next_enemy_id: int = 1
var _died_in_combat: bool = false
var last_damage_enemy_id: int = -1
var defeat_serial: int = 0
var last_defeated_kind: String = ""
var last_defeated_pos: Vector2 = Vector2.ZERO


func _init(initial_seed: int = 71041) -> void:
	seed_value = initial_seed
	rng_state = initial_seed & 0x7fffffff
	reset_title()


func _reset_resources() -> void:
	resources = {"scrap": 0, "aether": 0, "gear": 0}


func _repair_costs() -> Array:
	return [
		{"scrap": 2, "aether": 1, "gear": 0},
		{"scrap": 3, "aether": 0, "gear": 2},
		{"scrap": 2, "aether": 2, "gear": 2},
	]


func _zone_nodes(index: int) -> Array:
	if index == 0:
		return [
			{"id": "z0-scrap-a", "kind": "scrap", "pos": Vector2(-3.2, 0.4)},
			{"id": "z0-scrap-b", "kind": "scrap", "pos": Vector2(3.1, 0.7)},
			{"id": "z0-aether-a", "kind": "aether", "pos": Vector2(0.0, 3.2)},
			{"id": "z0-aether-b", "kind": "aether", "pos": Vector2(2.4, 3.4)},
		]
	if index == 1:
		return [
			{"id": "z1-scrap-a", "kind": "scrap", "pos": Vector2(-3.8, -0.8)},
			{"id": "z1-scrap-b", "kind": "scrap", "pos": Vector2(-2.0, 3.0)},
			{"id": "z1-scrap-c", "kind": "scrap", "pos": Vector2(2.9, -2.2)},
			{"id": "z1-gear-a", "kind": "gear", "pos": Vector2(3.6, 0.8)},
			{"id": "z1-gear-b", "kind": "gear", "pos": Vector2(3.3, 3.0)},
			{"id": "z1-aether-a", "kind": "aether", "pos": Vector2(0.0, 3.5)},
		]
	return [
		{"id": "z2-scrap-a", "kind": "scrap", "pos": Vector2(-3.3, 2.2)},
		{"id": "z2-scrap-b", "kind": "scrap", "pos": Vector2(3.3, 2.3)},
		{"id": "z2-aether-a", "kind": "aether", "pos": Vector2(-3.2, -0.2)},
		{"id": "z2-aether-b", "kind": "aether", "pos": Vector2(3.2, -0.2)},
		{"id": "z2-gear-a", "kind": "gear", "pos": Vector2(0.0, 3.5)},
		{"id": "z2-gear-b", "kind": "gear", "pos": Vector2(0.0, -1.2)},
	]


func reset_title() -> void:
	phase = Phase.TITLE
	rng_state = seed_value & 0x7fffffff
	time = 0.0
	stage = 0
	repair_level = 0
	_reset_resources()
	nodes = []
	player_pos = PLAYER_START
	player_max_hp = 100.0
	player_hp = player_max_hp
	attack_damage = 34.0
	attack_range = 2.9
	move_speed = 4.6
	attack_cd = 0.38
	attack_timer = 0.0
	attack_serial = 0
	damage_serial = 0
	hit_serial = 0
	kills = 0
	enemies = []
	upgrades = []
	boss_spawned = false
	boss_defeated = false
	journey_complete = false
	message = "Windforge Expedition — original procedural 3D action-workshop demo"
	journey_events = []
	_next_enemy_id = 1
	_died_in_combat = false
	last_damage_enemy_id = -1
	defeat_serial = 0
	last_defeated_kind = ""
	last_defeated_pos = Vector2.ZERO


func start_run() -> void:
	reset_title()
	phase = Phase.TUTORIAL
	message = "Tutorial: WASD move to scout • E interact/collect/repair/enter • SPACE strike"
	journey_events.append("run_started")


func _rand01() -> float:
	rng_state = (rng_state * 1103515245 + 12345) % 2147483648
	return float(rng_state % 10000) / 10000.0


func _spawn_nodes(index: int, collected_ids: Array) -> void:
	nodes = []
	for spec in _zone_nodes(index):
		var kind := str(spec["kind"])
		nodes.append({
			"id": str(spec["id"]),
			"kind": kind,
			"pos": Vector2(spec["pos"]),
			"collected": collected_ids.has(str(spec["id"])),
		})


func _collected_node_ids() -> Array:
	var out: Array = []
	for node in nodes:
		if bool(node["collected"]):
			out.append(str(node["id"]))
	return out


func _spawn_explore_zone(index: int, collected_ids: Array = []) -> void:
	stage = index
	phase = Phase.EXPLORE
	player_pos = WORKSHOP_POS
	enemies = []
	attack_timer = 0.0
	_spawn_nodes(index, collected_ids)
	var names: Array[String] = ["Cinder approaches", "Slag Wardens' gate", "The Mire Colossus"]
	message = "Zone %d — gather scrap/aether/gear, repair the workshop [E], then open the gate" % (index + 1)
	if index == 2:
		message = "Zone 3 — prepare the final forge: repair level 3, then face the Mire Colossus"


func _collected_for_index() -> Array:
	return []


func _spawn_enemy(kind: String, pos: Vector2) -> void:
	var data: Dictionary = {
		"id": _next_enemy_id,
		"kind": kind,
		"pos": pos,
		"hp": 44.0,
		"max_hp": 44.0,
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
		var mult := 1.0 + 0.20 * float(stage)
		data["hp"] = float(data["hp"]) * mult
		data["max_hp"] = float(data["max_hp"]) * mult
		data["damage"] = float(data["damage"]) * (1.0 + 0.10 * float(stage))
	enemies.append(data)
	journey_events.append("spawn:" + kind)


func _spawn_combat_enemies() -> void:
	enemies = []
	_next_enemy_id = 1
	if stage == 0:
		_spawn_enemy("cinder_hound", Vector2(-2.8, -2.0))
		_spawn_enemy("slag_sentry", Vector2(2.8, -2.0))
	elif stage == 1:
		_spawn_enemy("cinder_hound", Vector2(-3.2, -2.2))
		_spawn_enemy("slag_sentry", Vector2(3.2, -2.0))
		_spawn_enemy("cinder_hound", Vector2(0.0, -3.5))
	else:
		_spawn_enemy("mire_colossus", Vector2(0.0, -2.5))
		boss_spawned = true


func _stage_enemy_kinds(index: int) -> Array:
	if index == 0:
		return ["cinder_hound", "slag_sentry"]
	if index == 1:
		return ["cinder_hound", "slag_sentry", "cinder_hound"]
	return ["mire_colossus"]


func _enter_combat() -> void:
	phase = Phase.COMBAT
	attack_timer = 0.0
	_spawn_combat_enemies()
	journey_events.append("combat_started:%d" % stage)
	message = "Combat %d — strike [SPACE], watch HP, and clear every enemy" % (stage + 1)


func _enter_upgrade() -> void:
	phase = Phase.UPGRADE
	if stage == 2:
		boss_defeated = true
		journey_events.append("boss_defeated")
		message = "Mire Colossus falls — claim the final forge boon [1/2/3]"
	else:
		message = "Forge boon ready: [1] Storm Edge  [2] Ember Heart  [3] Gale Step"
	journey_events.append("upgrade_gate:%d" % stage)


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
				defeat_serial += 1
				last_defeated_kind = str(e["kind"])
				last_defeated_pos = Vector2(e["pos"])
				journey_events.append("defeat:" + str(e["kind"]))
			else:
				remaining.append(e)
		else:
			remaining.append(e)
	enemies = remaining
	if hit_any:
		hit_serial += 1
	if enemies.is_empty() and phase == Phase.COMBAT:
		_enter_upgrade()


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
	if upgrades.size() < 3:
		_spawn_explore_zone(upgrades.size())
		journey_events.append("stage_started:%d" % stage)
	else:
		phase = Phase.EXTRACT
		player_pos = Vector2(0.0, 0.8)
		journey_complete = false
		journey_events.append("extract_ready")
		message = "The forge wind is unchained — return to the extraction lift [E]"
	return true


func _resource_text(cost: Dictionary) -> String:
	return "scrap %d, aether %d, gear %d" % [int(cost["scrap"]), int(cost["aether"]), int(cost["gear"])]


func _can_pay(cost: Dictionary) -> bool:
	for kind in RESOURCE_KINDS:
		if int(resources.get(kind, 0)) < int(cost.get(kind, 0)):
			return false
	return true


func _pay(cost: Dictionary) -> void:
	for kind in RESOURCE_KINDS:
		resources[kind] = int(resources.get(kind, 0)) - int(cost.get(kind, 0))


func _nearest_node(radius: float) -> Dictionary:
	var best: Dictionary = {}
	var best_dist := radius
	for node in nodes:
		if bool(node["collected"]):
			continue
		var dist := Vector2(node["pos"]).distance_to(player_pos)
		if dist <= best_dist:
			best = node
			best_dist = dist
	return best


func _explore_interact() -> bool:
	var node := _nearest_node(COLLECT_RADIUS)
	if not node.is_empty():
		node["collected"] = true
		var kind := str(node["kind"])
		resources[kind] = int(resources.get(kind, 0)) + 1
		journey_events.append("node_collected:%s:%s" % [kind, node["id"]])
		message = "Collected %s — total %s=%d" % [kind, kind, int(resources[kind])]
		return true
	if player_pos.distance_to(WORKSHOP_POS) <= INTERACT_RADIUS:
		if repair_level >= 3:
			message = "Workshop already fully repaired (level 3)"
			return false
		var cost: Dictionary = _repair_costs()[repair_level]
		if not _can_pay(cost):
			message = "Repair level %d needs %s" % [repair_level + 1, _resource_text(cost)]
			return false
		_pay(cost)
		repair_level += 1
		journey_events.append("workshop_repaired:%d" % repair_level)
		message = "Workshop repaired to level %d" % repair_level
		if repair_level >= stage + 1:
			message += " — the breach gate is powered"
		return true
	if player_pos.distance_to(GATE_POS) <= INTERACT_RADIUS:
		if repair_level >= stage + 1:
			journey_events.append("gate_entered:%d" % stage)
			_enter_combat()
			return true
		message = "Gate locked: repair the workshop to level %d first" % (stage + 1)
		return false
	message = "Move to a resource node, the workshop, or the breach gate, then press E"
	return false


func _try_extract() -> bool:
	if player_pos.distance_to(EXTRACT_POS) <= INTERACT_RADIUS:
		phase = Phase.END
		journey_complete = true
		message = "Expedition complete — extracted with the forge wind freed"
		journey_events.append("journey_end")
		return true
	message = "Return to the extraction lift near the arena center, then press E"
	return false


func interact() -> bool:
	if phase == Phase.EXPLORE:
		return _explore_interact()
	if phase == Phase.EXTRACT:
		return _try_extract()
	return false


func retry() -> bool:
	if phase != Phase.DEAD:
		return false
	player_hp = player_max_hp
	enemies = []
	attack_timer = 0.0
	if _died_in_combat:
		_died_in_combat = false
		_enter_combat()
	else:
		phase = Phase.EXPLORE
		player_pos = WORKSHOP_POS
	journey_events.append("retry:%d" % stage)
	return true


func phase_name() -> String:
	return ["TITLE", "TUTORIAL", "EXPLORE", "COMBAT", "UPGRADE", "EXTRACT", "DEAD", "END"][phase]


func can_save() -> bool:
	return [Phase.EXPLORE, Phase.COMBAT, Phase.UPGRADE, Phase.EXTRACT].has(phase)


func step(input: Vector2, action: bool, dt: float) -> void:
	var delta := clampf(dt, 0.0, 0.1)
	if phase == Phase.TUTORIAL:
		if action or input.length() > 0.1:
			journey_events.append("tutorial_complete")
			_spawn_explore_zone(0)
		return
	if phase == Phase.TITLE or phase == Phase.UPGRADE or phase == Phase.DEAD or phase == Phase.END:
		return
	time += delta
	var direction := input.limit_length(1.0)
	if direction.length() > 0.01:
		player_pos += direction * move_speed * delta
		player_pos.x = clampf(player_pos.x, -ARENA_LIMIT, ARENA_LIMIT)
		player_pos.y = clampf(player_pos.y, -ARENA_LIMIT, ARENA_LIMIT)
	if phase != Phase.COMBAT:
		return
	attack_timer = maxf(0.0, attack_timer - delta)
	if action and attack_timer <= 0.0:
		_attack()
	if phase != Phase.COMBAT:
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
			_damage_player(float(e["damage"]), int(e["id"]))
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


func _damage_player(amount: float, enemy_id: int = -1) -> void:
	last_damage_enemy_id = enemy_id
	player_hp = maxf(0.0, player_hp - amount)
	damage_serial += 1
	if player_hp <= 0.0 and phase == Phase.COMBAT:
		_died_in_combat = true
		phase = Phase.DEAD
		message = "The forge claimed you — press R to retry the current encounter"
		journey_events.append("player_death:%d" % stage)


func save_dict() -> Dictionary:
	var enemy_state: Array = []
	if phase == Phase.COMBAT:
		for enemy in enemies:
			var e: Dictionary = enemy
			enemy_state.append({
				"kind": str(e["kind"]),
				"pos": [float(Vector2(e["pos"]).x), float(Vector2(e["pos"]).y)],
				"hp": float(e["hp"]),
				"attack_timer": float(e["attack_timer"]),
			})
	return {
		"schema_version": SAVE_VERSION,
		"seed": seed_value,
		"phase": phase_name(),
		"stage": stage,
		"repair_level": repair_level,
		"resources": resources.duplicate(true),
		"player_pos": [player_pos.x, player_pos.y],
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
		"collected": _collected_node_ids(),
		"enemy_state": enemy_state,
	}


func load_save(payload: Variant) -> bool:
	if typeof(payload) != TYPE_DICTIONARY:
		return false
	var data: Dictionary = payload
	if not data.has("schema_version") or int(data["schema_version"]) != SAVE_VERSION:
		return false
	for key in ["phase", "stage", "repair_level", "resources", "player_hp", "player_max_hp", "attack_damage", "attack_range", "move_speed", "attack_cd", "kills", "upgrades"]:
		if not data.has(key):
			return false
	if typeof(data["resources"]) != TYPE_DICTIONARY or typeof(data["upgrades"]) != TYPE_ARRAY:
		return false
	if typeof(data["phase"]) != TYPE_STRING:
		return false
	var saved_phase := str(data["phase"])
	if not ["EXPLORE", "COMBAT", "UPGRADE", "EXTRACT", "END"].has(saved_phase):
		return false
	var saved_upgrades: Array = data["upgrades"]
	if saved_upgrades.size() > 3:
		return false
	for item in saved_upgrades:
		if typeof(item) != TYPE_STRING or not UPGRADE_OPTIONS.has(str(item)):
			return false
	var new_stage := int(data["stage"])
	var new_repair := int(data["repair_level"])
	if new_stage < 0 or new_stage > 2 or new_repair < 0 or new_repair > 3:
		return false
	if new_stage != min(saved_upgrades.size(), 2):
		return false
	if saved_phase == "COMBAT" and new_repair < new_stage + 1:
		return false
	var saved_resources: Dictionary = data["resources"]
	if saved_resources.keys().size() != 3 or not saved_resources.has("scrap") or not saved_resources.has("aether") or not saved_resources.has("gear"):
		return false
	for kind in RESOURCE_KINDS:
		var val := int(saved_resources[kind])
		if val < 0 or val > 999:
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
	if bool(data.get("boss_spawned", false)) and new_stage < 2:
		return false
	var saved_pos: Array = data.get("player_pos", [PLAYER_START.x, PLAYER_START.y])
	if saved_pos.size() != 2:
		return false
	var new_pos := Vector2(clampf(float(saved_pos[0]), -ARENA_LIMIT, ARENA_LIMIT), clampf(float(saved_pos[1]), -ARENA_LIMIT, ARENA_LIMIT))
	var collected: Array = data.get("collected", [])
	if typeof(collected) != TYPE_ARRAY:
		return false
	var enemy_state: Array = data.get("enemy_state", [])
	if typeof(enemy_state) != TYPE_ARRAY:
		return false
	if saved_phase == "COMBAT":
		var expected_kinds: Array = _stage_enemy_kinds(new_stage)
		if enemy_state.size() != expected_kinds.size():
			return false
		for idx in range(enemy_state.size()):
			var es = enemy_state[idx]
			if typeof(es) != TYPE_DICTIONARY:
				return false
			if str(es.get("kind", "")) != str(expected_kinds[idx]):
				return false
			var es_pos = es.get("pos")
			if typeof(es_pos) != TYPE_ARRAY or es_pos.size() != 2:
				return false
			if not is_finite(float(es_pos[0])) or not is_finite(float(es_pos[1])):
				return false
			var es_hp := float(es.get("hp", -1.0))
			var es_timer := float(es.get("attack_timer", -1.0))
			if es_hp <= 0.0 or es_hp > 1000.0 or es_timer < 0.0 or es_timer > 10.0:
				return false
	seed_value = int(data.get("seed", 71041))
	rng_state = seed_value & 0x7fffffff
	time = 0.0
	stage = new_stage
	repair_level = new_repair
	resources = {"scrap": int(saved_resources["scrap"]), "aether": int(saved_resources["aether"]), "gear": int(saved_resources["gear"])}
	player_pos = new_pos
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
	journey_complete = saved_phase == "END"
	attack_timer = 0.0
	_died_in_combat = false
	nodes = []
	enemies = []
	if saved_phase == "EXPLORE":
		phase = Phase.EXPLORE
		_spawn_nodes(stage, collected)
	elif saved_phase == "COMBAT":
		phase = Phase.COMBAT
		_spawn_combat_enemies()
		for idx in range(enemy_state.size()):
			var es: Dictionary = enemy_state[idx]
			enemies[idx]["pos"] = Vector2(clampf(float(es["pos"][0]), -ARENA_LIMIT, ARENA_LIMIT), clampf(float(es["pos"][1]), -ARENA_LIMIT, ARENA_LIMIT))
			enemies[idx]["hp"] = float(es["hp"])
			enemies[idx]["attack_timer"] = float(es["attack_timer"])
	elif saved_phase == "UPGRADE":
		phase = Phase.UPGRADE
	elif saved_phase == "EXTRACT":
		phase = Phase.EXTRACT
	else:
		phase = Phase.END
	message = "Save restored — %s / zone %d" % [phase_name(), stage + 1]
	journey_events.append("save_loaded:%s:%d" % [phase_name(), stage])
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
	var node_rows: Array = []
	for node in nodes:
		node_rows.append({"id": str(node["id"]), "collected": bool(node["collected"])})
	return JSON.stringify({
		"seed": seed_value,
		"phase": phase,
		"stage": stage,
		"repair_level": repair_level,
		"resources": resources,
		"time": snappedf(time, 0.001),
		"player_pos": [snappedf(player_pos.x, 0.001), snappedf(player_pos.y, 0.001)],
		"player_hp": snappedf(player_hp, 0.001),
		"kills": kills,
		"upgrades": upgrades,
		"enemies": enemy_rows,
		"nodes": node_rows,
	})
