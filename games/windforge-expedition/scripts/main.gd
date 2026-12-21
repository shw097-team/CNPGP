extends Node3D
## Windforge Expedition runtime: native 3D presentation, input, audio and save.

const StateScript := preload("res://scripts/core/game_state.gd")
const MODEL_FILES := {
	"windforge_scout": "res://assets/models/windforge_scout.lod0.glb",
	"cinder_hound": "res://assets/models/cinder_hound.lod0.glb",
	"slag_sentry": "res://assets/models/slag_sentry.lod0.glb",
	"mire_colossus": "res://assets/models/mire_colossus.lod0.glb",
	"aether_crystal": "res://assets/models/aether_crystal.lod0.glb",
	"forge_gate": "res://assets/models/forge_gate.lod0.glb",
}
const AUDIO_FILES := {
	"attack": "res://assets/audio/attack.wav",
	"hit": "res://assets/audio/hit.wav",
	"hurt": "res://assets/audio/hurt.wav",
	"upgrade": "res://assets/audio/upgrade.wav",
	"victory": "res://assets/audio/victory.wav",
	"ambient": "res://assets/audio/forge_wind.wav",
}

var state = StateScript.new(71041)
var models: Dictionary = {}
var audio_streams: Dictionary = {}
var actors: Dictionary = {}
var player_actor: Node3D
var actors_root: Node3D
var sfx_player: AudioStreamPlayer
var ambient_player: AudioStreamPlayer
var camera: Camera3D
var hud_label: Label
var banner_label: Label
var helper_label: Label
var _last_attack_serial := 0
var _last_damage_serial := 0
var _last_phase := -1
var _asset_error := false
var _paused := false
var _run_started_clock := 0.0
var _muted := false
var _volume_step := 8
var _fullscreen := false
var _last_hit_serial := 0
var _attack_vfx_timer := 0.0
var _hit_flash_timer := 0.0
var _player_attack_anim_timer := 0.0
var _player_anim: AnimationPlayer
var _attack_vfx: MeshInstance3D
var _move_dir := Vector2.ZERO


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_build_world()
	_load_assets()
	_build_ui()
	_build_attack_vfx()
	_load_settings()
	_apply_settings(false)
	if audio_streams.has("ambient") and not ambient_player.playing:
		ambient_player.play()
	_sync_actors()
	_update_ui()
	if _asset_error:
		push_error("WINDFORGE_ASSET_ERROR")
		get_tree().quit(2)
		return
	print("WINDFORGE_READY phase=%s version=%s" % [state.phase_name(), str(ProjectSettings.get_setting("application/config/version", "unset"))])


func _build_world() -> void:
	var env := WorldEnvironment.new()
	var environment := Environment.new()
	environment.background_mode = Environment.BG_SKY
	var sky := Sky.new()
	var sky_mat := ProceduralSkyMaterial.new()
	sky_mat.sky_top_color = Color(0.05, 0.12, 0.20)
	sky_mat.sky_horizon_color = Color(0.55, 0.34, 0.20)
	sky_mat.ground_bottom_color = Color(0.03, 0.04, 0.05)
	sky_mat.ground_horizon_color = Color(0.24, 0.17, 0.12)
	sky.sky_material = sky_mat
	environment.sky = sky
	environment.fog_enabled = true
	environment.fog_light_color = Color(0.45, 0.28, 0.17)
	environment.fog_density = 0.012
	environment.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
	environment.ambient_light_energy = 0.65
	env.environment = environment
	add_child(env)

	var light := DirectionalLight3D.new()
	light.rotation_degrees = Vector3(-48, -32, 0)
	light.light_color = Color(1.0, 0.82, 0.62)
	light.light_energy = 1.6
	light.shadow_enabled = true
	add_child(light)

	var ground := MeshInstance3D.new()
	var ground_mesh := PlaneMesh.new()
	ground_mesh.size = Vector2(26, 26)
	ground.mesh = ground_mesh
	var ground_mat := StandardMaterial3D.new()
	ground_mat.albedo_color = Color(0.13, 0.12, 0.11)
	ground_mat.roughness = 0.9
	ground.material_override = ground_mat
	add_child(ground)

	var rim_mat := StandardMaterial3D.new()
	rim_mat.albedo_color = Color(0.28, 0.20, 0.16)
	for i in range(-4, 5):
		for side in [-1, 1]:
			var rock := MeshInstance3D.new()
			var box := BoxMesh.new()
			box.size = Vector3(0.7 + 0.1 * (i % 3), 0.4 + 0.2 * ((i + 5) % 4), 0.7)
			rock.mesh = box
			rock.material_override = rim_mat
			rock.position = Vector3(float(i) * 2.8, box.size.y * 0.5, float(side) * 10.4)
			add_child(rock)
			var side_rock := MeshInstance3D.new()
			side_rock.mesh = box.duplicate()
			side_rock.material_override = rim_mat
			side_rock.position = Vector3(float(side) * 10.4, box.size.y * 0.5, float(i) * 2.8)
			add_child(side_rock)

	actors_root = Node3D.new()
	actors_root.name = "Actors"
	add_child(actors_root)
	camera = Camera3D.new()
	camera.name = "MainCamera"
	camera.position = Vector3(0, 8.5, 11.5)
	camera.fov = 54.0
	add_child(camera)
	camera.look_at(Vector3(0, 1.2, 0), Vector3.UP)


func _load_assets() -> void:
	for id in MODEL_FILES:
		var resource = load(MODEL_FILES[id])
		if resource == null:
			push_error("Missing model: " + str(MODEL_FILES[id]))
			_asset_error = true
		else:
			models[id] = resource
	for id in AUDIO_FILES:
		var stream = load(AUDIO_FILES[id])
		if stream != null:
			audio_streams[id] = stream
	sfx_player = AudioStreamPlayer.new()
	add_child(sfx_player)
	ambient_player = AudioStreamPlayer.new()
	add_child(ambient_player)
	if audio_streams.has("ambient"):
		var ambient = audio_streams["ambient"]
		if ambient is AudioStreamWAV:
			ambient.loop_mode = AudioStreamWAV.LOOP_FORWARD
			ambient.loop_end = int(ambient.get_length() * ambient.mix_rate)
		ambient_player.stream = ambient
		ambient_player.volume_db = -18.0


func _build_ui() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var panel := ColorRect.new()
	panel.color = Color(0.025, 0.04, 0.055, 0.78)
	panel.position = Vector2(24, 22)
	panel.size = Vector2(1040, 164)
	layer.add_child(panel)
	hud_label = Label.new()
	hud_label.position = Vector2(40, 28)
	hud_label.size = Vector2(1008, 150)
	hud_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	hud_label.add_theme_font_size_override("font_size", 18)
	hud_label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	hud_label.add_theme_constant_override("outline_size", 6)
	hud_label.modulate = Color(0.95, 0.90, 0.78)
	layer.add_child(hud_label)

	banner_label = Label.new()
	banner_label.position = Vector2(90, 245)
	banner_label.size = Vector2(1100, 190)
	banner_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	banner_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	banner_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	banner_label.add_theme_font_size_override("font_size", 32)
	banner_label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	banner_label.add_theme_constant_override("outline_size", 10)
	banner_label.modulate = Color(1.0, 0.86, 0.58)
	layer.add_child(banner_label)

	helper_label = Label.new()
	helper_label.position = Vector2(140, 628)
	helper_label.size = Vector2(1000, 64)
	helper_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	helper_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	helper_label.add_theme_font_size_override("font_size", 16)
	helper_label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	helper_label.add_theme_constant_override("outline_size", 5)
	helper_label.modulate = Color(0.78, 0.90, 0.95)
	layer.add_child(helper_label)


func _instance_model(id: String, scale_value: float = 1.0) -> Node3D:
	var packed: PackedScene = models[id]
	var instance: Node3D = packed.instantiate()
	instance.scale = Vector3.ONE * scale_value
	return instance


func _find_animation_player(node: Node) -> AnimationPlayer:
	for child in node.get_children():
		if child is AnimationPlayer:
			return child
		var nested := _find_animation_player(child)
		if nested != null:
			return nested
	return null


func _play_actor_animation(actor: Node3D, animation: String) -> bool:
	var player := actor.find_child("AnimationPlayer", true, false) as AnimationPlayer
	if player == null:
		player = _find_animation_player(actor)
	if player == null or not player.has_animation(animation):
		return false
	player.play(animation)
	return true


func _build_attack_vfx() -> void:
	_attack_vfx = MeshInstance3D.new()
	_attack_vfx.name = "AttackVFX"
	var mesh := CylinderMesh.new()
	mesh.top_radius = 1.0
	mesh.bottom_radius = 1.0
	mesh.height = 0.05
	mesh.radial_segments = 24
	_attack_vfx.mesh = mesh
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.albedo_color = Color(1.0, 0.52, 0.16, 0.55)
	mat.emission_enabled = true
	mat.emission = Color(1.0, 0.42, 0.10)
	mat.emission_energy_multiplier = 1.4
	_attack_vfx.material_override = mat
	_attack_vfx.visible = false
	add_child(_attack_vfx)


func _sync_actors() -> void:
	if player_actor == null:
		player_actor = _instance_model("windforge_scout", 1.0)
		player_actor.name = "PlayerActor"
		actors_root.add_child(player_actor)
		_player_anim = _find_animation_player(player_actor)
		_play_actor_animation(player_actor, "Idle")
	var gate = actors_root.get_node_or_null("ForgeGate")
	if gate == null:
		gate = _instance_model("forge_gate", 1.0)
		gate.name = "ForgeGate"
		gate.position = Vector3(0, 0, -8.8)
		actors_root.add_child(gate)
	for crystal_name in ["AetherCrystalA", "AetherCrystalB"]:
		if actors_root.get_node_or_null(crystal_name) == null:
			var crystal := _instance_model("aether_crystal", 0.9)
			crystal.name = crystal_name
			crystal.position = Vector3(-2.2 if crystal_name.ends_with("A") else 2.2, 0.0, -2.6)
			actors_root.add_child(crystal)

	var live_ids: Dictionary = {}
	for enemy in state.enemies:
		var e: Dictionary = enemy
		var key := "enemy_%d" % int(e["id"])
		live_ids[key] = true
		if not actors.has(key):
			var kind := str(e["kind"])
			var actor := _instance_model(kind, 1.0 if kind != "mire_colossus" else 1.15)
			actor.name = key
			actor.set_meta("base_scale", actor.scale)
			actors_root.add_child(actor)
			_play_actor_animation(actor, "Idle")
			actors[key] = actor
		var enemy_actor: Node3D = actors[key]
		var p: Vector2 = e["pos"]
		enemy_actor.position = Vector3(p.x, 0.0, p.y)
		var to_player := Vector2(state.player_pos.x - p.x, state.player_pos.y - p.y)
		if to_player.length() > 0.05:
			enemy_actor.rotation.y = atan2(to_player.x, to_player.y) + PI
		var base_scale: Vector3 = enemy_actor.get_meta("base_scale", Vector3.ONE)
		enemy_actor.scale = base_scale * (1.12 if _hit_flash_timer > 0.0 else 1.0)
	for key in actors.keys():
		var key_name := str(key)
		if not live_ids.has(key_name):
			var old_actor: Node = actors[key_name]
			old_actor.queue_free()
			actors.erase(key_name)

	player_actor.position = Vector3(state.player_pos.x, 0.0, state.player_pos.y)
	if _move_dir.length() > 0.1:
		player_actor.rotation.y = atan2(_move_dir.x, _move_dir.y) + PI
	camera.position = Vector3(state.player_pos.x, 8.5, state.player_pos.y + 11.0)
	camera.look_at(Vector3(state.player_pos.x, 1.1, state.player_pos.y - 1.0), Vector3.UP)


func _play_sfx(id: String) -> void:
	if not audio_streams.has(id):
		return
	sfx_player.stream = audio_streams[id]
	sfx_player.play()


func _load_settings() -> void:
	if not FileAccess.file_exists("user://windforge_settings.json"):
		return
	var file := FileAccess.open("user://windforge_settings.json", FileAccess.READ)
	if file == null:
		return
	var raw := file.get_as_text()
	file.close()
	var parser := JSON.new()
	if parser.parse(raw) != OK:
		return
	var parsed = parser.data
	if typeof(parsed) == TYPE_DICTIONARY:
		_muted = bool(parsed.get("muted", false))
		_volume_step = clamp(int(parsed.get("volume_step", 8)), 0, 10)
		_fullscreen = bool(parsed.get("fullscreen", false))


func _save_settings() -> void:
	var file := FileAccess.open("user://windforge_settings.json", FileAccess.WRITE)
	if file != null:
		file.store_string(JSON.stringify(settings_snapshot(), "\t"))
		file.close()


func _apply_settings(initial: bool = false) -> void:
	var linear := 0.0 if _muted else float(_volume_step) / 10.0
	var sfx_db := linear_to_db(maxf(linear, 0.001)) if linear > 0.0 else -80.0
	sfx_player.volume_db = sfx_db
	ambient_player.volume_db = (-18.0 + sfx_db) if linear > 0.0 else -80.0
	if not initial and DisplayServer.get_name() != "headless":
		DisplayServer.window_set_mode(
			DisplayServer.WINDOW_MODE_FULLSCREEN if _fullscreen else DisplayServer.WINDOW_MODE_WINDOWED
		)


func settings_snapshot() -> Dictionary:
	return {
		"muted": _muted,
		"volume_step": _volume_step,
		"volume_percent": 0 if _muted else _volume_step * 10,
		"fullscreen": _fullscreen,
		"display_driver": DisplayServer.get_name(),
	}


func _save_game() -> bool:
	if state.phase != state.Phase.PLAYING:
		return false
	var file := FileAccess.open("user://windforge_save.json", FileAccess.WRITE)
	if file == null:
		return false
	file.store_string(JSON.stringify(state.save_dict(), "\t"))
	file.close()
	return true


func _load_game() -> bool:
	if not FileAccess.file_exists("user://windforge_save.json"):
		return false
	var file := FileAccess.open("user://windforge_save.json", FileAccess.READ)
	if file == null:
		return false
	var raw := file.get_as_text()
	file.close()
	return state.load_save_json(raw)


func _unhandled_input(event: InputEvent) -> void:
	if not (event is InputEventKey):
		return
	var key_event := event as InputEventKey
	if not key_event.pressed or key_event.echo:
		return
	var key: int = key_event.keycode if key_event.keycode != 0 else key_event.physical_keycode
	if state.phase == state.Phase.TITLE and key == KEY_ENTER:
		state.start_run()
		_run_started_clock = 0.0
		print("WINDFORGE_JOURNEY_STARTED")
	elif state.phase == state.Phase.UPGRADE:
		if key == KEY_1 or key == KEY_2 or key == KEY_3:
			var choice := 0 if key == KEY_1 else (1 if key == KEY_2 else 2)
			if state.choose_upgrade(choice):
				_save_game()
				_last_phase = -1
				if state.phase == state.Phase.END:
					_play_sfx("victory")
					_finish_journey()
				else:
					_play_sfx("upgrade")
	elif state.phase == state.Phase.DEAD and key == KEY_R:
		if state.retry():
			_play_sfx("upgrade")
			_save_game()
			_last_phase = -1
	elif key == KEY_F5:
		_save_game()
	elif key == KEY_F9:
		if _load_game():
			_last_phase = -1
			_play_sfx("upgrade")
	elif key == KEY_ESCAPE:
		if state.phase == state.Phase.PLAYING or state.phase == state.Phase.TUTORIAL:
			_paused = not _paused
		else:
			get_tree().quit(0)
	elif key == KEY_P and state.phase == state.Phase.PLAYING:
		_paused = not _paused
	elif key == KEY_Q:
		get_tree().quit(0)
	elif key == KEY_M:
		_muted = not _muted
		_apply_settings()
		_save_settings()
		print("WINDFORGE_SETTINGS_UPDATED %s" % JSON.stringify(settings_snapshot()))
	elif key == KEY_MINUS or key == KEY_KP_SUBTRACT:
		_volume_step = max(0, _volume_step - 1)
		_apply_settings()
		_save_settings()
		print("WINDFORGE_SETTINGS_UPDATED %s" % JSON.stringify(settings_snapshot()))
	elif key == KEY_EQUAL or key == KEY_KP_ADD:
		_volume_step = min(10, _volume_step + 1)
		_apply_settings()
		_save_settings()
		print("WINDFORGE_SETTINGS_UPDATED %s" % JSON.stringify(settings_snapshot()))
	elif key == KEY_F11:
		_fullscreen = not _fullscreen
		_apply_settings()
		_save_settings()
		print("WINDFORGE_SETTINGS_UPDATED %s" % JSON.stringify(settings_snapshot()))


func _finish_journey() -> void:
	var receipt := state.save_dict()
	receipt["journey_events"] = state.journey_events
	receipt["phase"] = state.phase_name()
	receipt["journey_complete"] = state.journey_complete
	receipt["generated_at_unix"] = Time.get_unix_time_from_system()
	var file := FileAccess.open("user://journey_receipt.json", FileAccess.WRITE)
	if file != null:
		file.store_string(JSON.stringify(receipt, "\t"))
		file.close()
	print("WINDFORGE_JOURNEY_COMPLETE events=%d" % state.journey_events.size())


func _process(delta: float) -> void:
	if _asset_error:
		return
	var input_vec := Vector2.ZERO
	if not _paused:
		input_vec.x = (1.0 if Input.is_physical_key_pressed(KEY_D) else 0.0) - (1.0 if Input.is_physical_key_pressed(KEY_A) else 0.0)
		input_vec.y = (1.0 if Input.is_physical_key_pressed(KEY_S) else 0.0) - (1.0 if Input.is_physical_key_pressed(KEY_W) else 0.0)
	var action := Input.is_physical_key_pressed(KEY_SPACE) or Input.is_physical_key_pressed(KEY_J)
	_move_dir = input_vec.limit_length(1.0)
	if (state.phase == state.Phase.TUTORIAL or state.phase == state.Phase.PLAYING) and not _paused:
		state.step(input_vec, action, delta)
		_run_started_clock += delta
	if state.attack_serial != _last_attack_serial:
		_last_attack_serial = state.attack_serial
		_play_sfx("attack")
		_player_attack_anim_timer = 0.24
		if _player_anim != null and _player_anim.has_animation("Attack"):
			_player_anim.play("Attack")
		_attack_vfx_timer = 0.18
		_attack_vfx.visible = true
		_attack_vfx.scale = Vector3.ONE * 0.55
		_attack_vfx.position = Vector3(state.player_pos.x, 0.12, state.player_pos.y)
	if state.hit_serial != _last_hit_serial:
		_last_hit_serial = state.hit_serial
		_hit_flash_timer = 0.12
		_play_sfx("hit")
	if state.damage_serial != _last_damage_serial:
		_last_damage_serial = state.damage_serial
		_play_sfx("hurt")
	_player_attack_anim_timer = maxf(0.0, _player_attack_anim_timer - delta)
	if _player_attack_anim_timer == 0.0 and _player_anim != null and _player_anim.has_animation("Idle"):
		if _player_anim.current_animation != "Idle":
			_player_anim.play("Idle")
	_attack_vfx_timer = maxf(0.0, _attack_vfx_timer - delta)
	if _attack_vfx_timer > 0.0:
		_attack_vfx.position = Vector3(state.player_pos.x, 0.12, state.player_pos.y)
		_attack_vfx.scale = Vector3.ONE * (0.55 + (0.18 - _attack_vfx_timer) * 3.0)
	else:
		_attack_vfx.visible = false
	_hit_flash_timer = maxf(0.0, _hit_flash_timer - delta)
	_sync_actors()
	_update_ui()


func _update_ui() -> void:
	var boss_hp := ""
	for enemy in state.enemies:
		var e: Dictionary = enemy
		if bool(e["boss"]):
			boss_hp = "  •  BOSS %d/%d" % [int(e["hp"]), int(e["max_hp"])]
	var audio_status := "AUDIO MUTED" if _muted else "VOL %d0%%" % _volume_step
	hud_label.text = "WINDFORGE EXPEDITION\nHP %d/%d  •  STAGE %d/3  •  UPGRADES %d/3  •  KILLS %d%s\n%s  •  %s" % [
		int(state.player_hp), int(state.player_max_hp), state.stage + 1, state.upgrades.size(), state.kills, boss_hp, state.message, audio_status
	]
	if state.phase == state.Phase.TITLE:
		banner_label.text = "WINDFORGE EXPEDITION\n[ENTER] Begin   [Q] Quit"
		helper_label.text = "WASD move • SPACE strike • M mute • +/- volume • F11 fullscreen"
	elif state.phase == state.Phase.TUTORIAL:
		banner_label.text = "TUTORIAL\nWASD to move • SPACE to strike"
		helper_label.text = "Move or strike to enter the Cinder Patrol"
	elif state.phase == state.Phase.UPGRADE:
		banner_label.text = "FORGE BOON\n[1] Storm Edge   [2] Ember Heart   [3] Gale Step"
		helper_label.text = "Choose one permanent upgrade"
	elif state.phase == state.Phase.DEAD:
		banner_label.text = "FALLEN IN THE FORGE\nPress R to retry"
		helper_label.text = "Save/load and upgrade progress are retained"
	elif state.phase == state.Phase.END:
		banner_label.text = "EXPEDITION COMPLETE\nWindforge is free   [Q] Quit"
		helper_label.text = "Mire Colossus defeated • 3 boons claimed • journey saved"
	else:
		banner_label.text = ""
		helper_label.text = "WASD move • SPACE strike • F5 save • F9 load • P pause • ESC quit"
	if _paused and (state.phase == state.Phase.PLAYING or state.phase == state.Phase.TUTORIAL):
		banner_label.text = "PAUSED\n[P/ESC] Resume  [M] Mute  [+/-] Volume  [F11] Fullscreen  [Q] Quit"
		helper_label.text = "Audio: %s • Volume %d%% • Fullscreen: %s" % [
			"muted" if _muted else "on",
			0 if _muted else _volume_step * 10,
			"on" if _fullscreen else "off",
		]
