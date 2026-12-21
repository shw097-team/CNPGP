extends Node3D
## Windforge Expedition runtime: native 3D presentation, complete
## action-workshop loop, input, save/load, audio, and switchable art profiles.

const StateScript := preload("res://scripts/core/game_state.gd")
const ArtDirection := preload("res://scripts/art_direction.gd")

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
	"pickup": "res://assets/audio/pickup.wav",
	"gate_open": "res://assets/audio/gate_open.wav",
	"boss_horn": "res://assets/audio/boss_horn.wav",
	"combat_drone": "res://assets/audio/combat_drone.wav",
}

var state = StateScript.new(71041)
var models: Dictionary = {}
var audio_streams: Dictionary = {}
var actors: Dictionary = {}
var node_actors: Dictionary = {}
var player_actor: Node3D
var workshop_actor: Node3D
var gate_actor: Node3D
var actors_root: Node3D
var sfx_player: AudioStreamPlayer
var ambient_player: AudioStreamPlayer
var music_player: AudioStreamPlayer
var camera: Camera3D
var decor_root: Node3D
var ember_meshes: Array[MeshInstance3D] = []
var hud_label: Label
var banner_label: Label
var helper_label: Label
var hp_bar: ProgressBar
var boss_bar: ProgressBar
var overlay_panel: ColorRect
var zone_pips: Array[ColorRect] = []
var art_profile := "painted-frontier"
var art_switches := 0
var _last_attack_serial := 0
var _last_damage_serial := 0
var _last_hit_serial := 0
var _last_phase := -1
var _asset_error := false
var _paused := false
var _muted := false
var _volume_step := 8
var _fullscreen := false
var _attack_vfx_timer := 0.0
var _hit_flash_timer := 0.0
var _player_attack_anim_timer := 0.0
var _player_anim: AnimationPlayer
var _attack_vfx: MeshInstance3D
var _move_dir := Vector2.ZERO
var _journey_emitted := false
var _held_keys: Dictionary = {}
var _perf_draw_calls_max := 0
var _perf_primitives_max := 0
var _perf_frames_sampled := 0
var _capture_queue: Array = []
var _capture_scheduled := false
var _capture_count := 0
var _sfx_plays := 0
var _frame_time_samples: Array[float] = []
var _animation_plays := 0
var _enemy_attack_animations := 0
var _last_input_event_usec := 0
var _pending_input_latency := false
var _input_latency_samples: Array[float] = []
var _audio_cue_events := 0
var _audio_sync_groups: Dictionary = {}
var _audio_sync_skew_max := 0
var _music_signature := ""
var _last_zone_applied := -1
var _enemy_attack_until: Dictionary = {}
var _last_defeat_serial := 0
var _death_effects: Array = []
var _enemy_death_animations := 0
var _music_play_events := 0
var _boss_horn_played := false


func _parse_cli_art_profile() -> String:
	var env_profile := OS.get_environment("WINDFORGE_ART_PROFILE")
	if env_profile.strip_edges() != "":
		return ArtDirection.normalize(env_profile)
	for arg in OS.get_cmdline_user_args():
		var text := str(arg)
		if text.begins_with("--art-profile="):
			return ArtDirection.normalize(text.trim_prefix("--art-profile="))
	return "painted-frontier"


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	if DisplayServer.get_name() != "headless":
		DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
	art_profile = _parse_cli_art_profile()
	DirAccess.make_dir_recursive_absolute("user://captures")
	_build_world()
	_build_decor()
	_load_assets()
	_build_ui()
	_build_attack_vfx()
	_load_settings()
	_apply_settings(false)
	if audio_streams.has("ambient") and not ambient_player.playing:
		ambient_player.play()
	_sync_actors()
	_sync_music()
	_apply_art_profile(false)
	_update_ui()
	if _asset_error:
		push_error("WINDFORGE_ASSET_ERROR")
		get_tree().quit(2)
		return
	print("WINDFORGE_READY phase=%s version=%s art_profile=%s" % [
		state.phase_name(),
		str(ProjectSettings.get_setting("application/config/version", "unset")),
		art_profile,
	])


func _build_world() -> void:
	var world_env := WorldEnvironment.new()
	world_env.name = "WorldEnv"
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
	world_env.environment = environment
	add_child(world_env)

	var light := DirectionalLight3D.new()
	light.name = "SunLight"
	light.rotation_degrees = Vector3(-48, -32, 0)
	light.light_color = Color(1.0, 0.82, 0.62)
	light.light_energy = 1.6
	light.shadow_enabled = true
	light.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_2_SPLITS
	light.directional_shadow_max_distance = 28.0
	light.shadow_bias = 0.035
	add_child(light)

	var ground := MeshInstance3D.new()
	ground.name = "Ground"
	var ground_mesh := PlaneMesh.new()
	ground_mesh.size = Vector2(28, 28)
	ground.mesh = ground_mesh
	var ground_mat := StandardMaterial3D.new()
	ground_mat.albedo_color = Color(0.13, 0.12, 0.11)
	ground_mat.roughness = 0.95
	ground.material_override = ground_mat
	add_child(ground)

	var rim_root := Node3D.new()
	rim_root.name = "RimRocks"
	add_child(rim_root)
	var rim_mat := StandardMaterial3D.new()
	rim_mat.albedo_color = Color(0.28, 0.20, 0.16)
	for i in range(-4, 5):
		for side in [-1, 1]:
			var rock := MeshInstance3D.new()
			var box := BoxMesh.new()
			box.size = Vector3(0.7 + 0.1 * (i % 3), 0.4 + 0.2 * ((i + 5) % 4), 0.7)
			rock.mesh = box
			rock.material_override = rim_mat
			rock.position = Vector3(float(i) * 2.8, box.size.y * 0.5, float(side) * 10.8)
			rim_root.add_child(rock)
			var side_rock := MeshInstance3D.new()
			side_rock.mesh = box.duplicate()
			side_rock.material_override = rim_mat
			side_rock.position = Vector3(float(side) * 10.8, box.size.y * 0.5, float(i) * 2.8)
			rim_root.add_child(side_rock)

	var lift := MeshInstance3D.new()
	lift.name = "ExtractionLift"
	var lift_mesh := CylinderMesh.new()
	lift_mesh.top_radius = 1.35
	lift_mesh.bottom_radius = 1.45
	lift_mesh.height = 0.12
	lift_mesh.radial_segments = 24
	lift.mesh = lift_mesh
	lift.position = Vector3(state.EXTRACT_POS.x, 0.07, state.EXTRACT_POS.y)
	lift.visible = false
	add_child(lift)

	actors_root = Node3D.new()
	actors_root.name = "Actors"
	add_child(actors_root)
	camera = Camera3D.new()
	camera.name = "MainCamera"
	camera.position = Vector3(0, 9.8, 12.5)
	camera.fov = 54.0
	add_child(camera)
	camera.look_at(Vector3(0, 1.1, -0.5), Vector3.UP)


func _decor_mesh(parent: Node3D, mesh: Mesh, material: Material, pos: Vector3, rot: Vector3 = Vector3.ZERO, scale_value: Vector3 = Vector3.ONE) -> MeshInstance3D:
	var node := MeshInstance3D.new()
	node.mesh = mesh
	node.material_override = material
	node.position = pos
	node.rotation_degrees = rot
	node.scale = scale_value
	parent.add_child(node)
	return node


func _build_decor() -> void:
	decor_root = Node3D.new()
	decor_root.name = "Decor"
	add_child(decor_root)
	var stone := StandardMaterial3D.new()
	stone.albedo_color = Color(0.19, 0.18, 0.17)
	stone.roughness = 0.92
	var dark_metal := StandardMaterial3D.new()
	dark_metal.albedo_color = Color(0.12, 0.14, 0.17)
	dark_metal.metallic = 0.45
	dark_metal.roughness = 0.55
	var lamp := StandardMaterial3D.new()
	lamp.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	lamp.albedo_color = Color(1.0, 0.55, 0.20)
	lamp.emission_enabled = true
	lamp.emission = Color(1.0, 0.42, 0.12)
	lamp.emission_energy_multiplier = 2.2
	var rune := StandardMaterial3D.new()
	rune.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	rune.albedo_color = Color(0.45, 0.85, 0.92)
	rune.emission_enabled = true
	rune.emission = Color(0.28, 0.70, 0.80)
	rune.emission_energy_multiplier = 0.85

	var pillar := CylinderMesh.new()
	pillar.top_radius = 0.26
	pillar.bottom_radius = 0.38
	pillar.height = 3.6
	pillar.radial_segments = 8
	var pillar_ring := [
		Vector3(-6.6, 1.8, -6.2), Vector3(6.6, 1.8, -6.2),
		Vector3(-8.6, 1.8, 0.8), Vector3(8.6, 1.8, 0.8),
		Vector3(-6.2, 1.8, 6.0), Vector3(6.2, 1.8, 6.0),
	]
	for i in range(pillar_ring.size()):
		var p: Vector3 = pillar_ring[i]
		_decor_mesh(decor_root, pillar, stone, p, Vector3(0, i * 23.0, 0), Vector3(1, 1 + 0.12 * (i % 2), 1))
		var cap := BoxMesh.new()
		cap.size = Vector3(0.72, 0.26, 0.72)
		_decor_mesh(decor_root, cap, stone, p + Vector3(0, 1.92, 0), Vector3(0, i * 17.0, 0))
		var lamp_box := BoxMesh.new()
		lamp_box.size = Vector3(0.30, 0.16, 0.30)
		var lp := _decor_mesh(decor_root, lamp_box, lamp, p + Vector3(0, 1.62, 0))
		lp.name = "BrazierLamp%d" % i

	var ridge_mesh := PrismMesh.new()
	ridge_mesh.left_to_right = 0.72
	ridge_mesh.size = Vector3(7.5, 4.2, 1.4)
	var ridge_positions = [
		Vector3(-11.5, 2.0, -10.0), Vector3(-4.0, 2.7, -11.0), Vector3(4.2, 2.3, -11.2),
		Vector3(11.8, 2.1, -10.2), Vector3(-9.0, 1.4, -13.2), Vector3(9.0, 1.6, -13.2),
	]
	for i in range(ridge_positions.size()):
		var rp: Vector3 = ridge_positions[i]
		_decor_mesh(decor_root, ridge_mesh, dark_metal, rp, Vector3(0, 8.0 * (i - 2), 0), Vector3(1, 0.88 + 0.11 * (i % 3), 1))

	var ring_mesh := TorusMesh.new()
	ring_mesh.inner_radius = 2.35
	ring_mesh.outer_radius = 2.46
	ring_mesh.rings = 24
	ring_mesh.ring_segments = 6
	_decor_mesh(decor_root, ring_mesh, rune, Vector3(0, 0.035, 1.5), Vector3.ZERO, Vector3(1, 0.35, 1))
	ring_mesh.inner_radius = 4.55
	ring_mesh.outer_radius = 4.64
	_decor_mesh(decor_root, ring_mesh, rune, Vector3(0, 0.032, -3.0), Vector3.ZERO, Vector3(1, 0.28, 1))
	var spoke := BoxMesh.new()
	spoke.size = Vector3(0.12, 0.035, 3.9)
	for i in range(8):
		_decor_mesh(decor_root, spoke, dark_metal, Vector3(sin(i * PI / 4.0) * 3.4, 0.03, -3.0 + cos(i * PI / 4.0) * 3.4), Vector3(0, i * 45.0, 0))

	var anvil_base := BoxMesh.new()
	anvil_base.size = Vector3(1.05, 0.38, 0.62)
	_decor_mesh(decor_root, anvil_base, dark_metal, Vector3(1.35, 0.25, 1.78), Vector3(0, -18, 0))
	var anvil_horn := PrismMesh.new()
	anvil_horn.size = Vector3(0.68, 0.34, 0.46)
	_decor_mesh(decor_root, anvil_horn, lamp, Vector3(2.04, 0.50, 1.78), Vector3(0, 72, 0))
	var crate := BoxMesh.new()
	crate.size = Vector3(0.64, 0.64, 0.64)
	for i in range(4):
		_decor_mesh(decor_root, crate, stone, Vector3(-1.55 - 0.12 * i, 0.32, 1.55 + 0.78 * (i % 2)), Vector3(0, 13.0 * i, 0))

	var ember_mesh := SphereMesh.new()
	ember_mesh.radius = 0.045
	ember_mesh.height = 0.09
	ember_mesh.radial_segments = 6
	ember_mesh.rings = 3
	for i in range(24):
		var angle := float(i) * 2.399963
		var radius := 2.2 + float(i % 7) * 0.86
		var pos := Vector3(cos(angle) * radius, 0.9 + float(i % 5) * 0.66, -2.2 + sin(angle) * radius)
		var ember := _decor_mesh(decor_root, ember_mesh, lamp, pos)
		ember.name = "Ember%d" % i
		ember.set_meta("base_pos", pos)
		ember.set_meta("phase", float(i) * 0.77)
		ember_meshes.append(ember)

	# Three visibly distinct zone prop sets; only the active stage is shown.
	for zone_idx in range(3):
		var zone_group := Node3D.new()
		zone_group.name = "ZoneDecor%d" % zone_idx
		zone_group.visible = zone_idx == 0
		decor_root.add_child(zone_group)
		if zone_idx == 0:
			var chain := CylinderMesh.new()
			chain.top_radius = 0.035
			chain.bottom_radius = 0.035
			chain.height = 2.4
			chain.radial_segments = 5
			for i in range(6):
				var ang := i * TAU / 6.0 + 0.35
				_decor_mesh(zone_group, chain, lamp, Vector3(cos(ang) * 5.8, 2.8, sin(ang) * 5.8 - 1.4), Vector3(12, 0, 8))
			var brazier := CylinderMesh.new()
			brazier.top_radius = 0.46
			brazier.bottom_radius = 0.26
			brazier.height = 0.75
			brazier.radial_segments = 10
			for i in range(3):
				var bp := Vector3(-4.4 + i * 4.4, 0.38, 4.2)
				_decor_mesh(zone_group, brazier, dark_metal, bp)
				var zone_lamp_mesh := BoxMesh.new()
				zone_lamp_mesh.size = Vector3(0.30, 0.16, 0.30)
				_decor_mesh(zone_group, zone_lamp_mesh, lamp, bp + Vector3(0, 0.48, 0), Vector3.ZERO, Vector3(0.75, 0.65, 0.75))
		elif zone_idx == 1:
			var spire := PrismMesh.new()
			spire.size = Vector3(0.72, 2.8, 0.72)
			for i in range(7):
				var ang := i * TAU / 7.0
				var pos := Vector3(cos(ang) * 6.5, 1.4 + 0.35 * (i % 2), sin(ang) * 6.5 - 1.0)
				_decor_mesh(zone_group, spire, rune, pos, Vector3(0, i * 26.0, 0), Vector3(1, 0.8 + 0.22 * (i % 3), 1))
		else:
			var monolith := BoxMesh.new()
			monolith.size = Vector3(0.95, 3.4, 0.62)
			for i in range(5):
				var ang := i * TAU / 5.0 + 0.2
				var pos := Vector3(cos(ang) * 6.2, 1.7, sin(ang) * 6.2 - 1.2)
				_decor_mesh(zone_group, monolith, dark_metal, pos, Vector3(0, i * 33.0, 0))
				var rune_strip := BoxMesh.new()
				rune_strip.size = Vector3(0.14, 2.1, 0.08)
				_decor_mesh(zone_group, rune_strip, lamp, pos + Vector3(0, 0.1, 0.33), Vector3(0, i * 33.0, 0))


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
		else:
			push_error("Missing audio: " + str(AUDIO_FILES[id]))
			_asset_error = true
	sfx_player = AudioStreamPlayer.new()
	add_child(sfx_player)
	ambient_player = AudioStreamPlayer.new()
	add_child(ambient_player)
	music_player = AudioStreamPlayer.new()
	add_child(music_player)
	if audio_streams.has("ambient"):
		var ambient = audio_streams["ambient"]
		if ambient is AudioStreamWAV:
			ambient.loop_mode = AudioStreamWAV.LOOP_FORWARD
			ambient.loop_end = int(ambient.get_length() * ambient.mix_rate)
		ambient_player.stream = ambient
		ambient_player.volume_db = -18.0
	if audio_streams.has("combat_drone"):
		var drone = audio_streams["combat_drone"]
		if drone is AudioStreamWAV:
			drone.loop_mode = AudioStreamWAV.LOOP_FORWARD
			drone.loop_end = int(drone.get_length() * drone.mix_rate)
		music_player.stream = drone
		music_player.volume_db = -24.0


func _build_ui() -> void:
	var layer := CanvasLayer.new()
	layer.name = "UILayer"
	add_child(layer)
	var panel := ColorRect.new()
	panel.name = "HudPanel"
	panel.color = Color(0.025, 0.04, 0.055, 0.78)
	panel.position = Vector2(24, 18)
	panel.size = Vector2(1232, 172)
	layer.add_child(panel)
	hud_label = Label.new()
	hud_label.name = "HudLabel"
	hud_label.position = Vector2(40, 24)
	hud_label.size = Vector2(870, 160)
	hud_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	hud_label.add_theme_font_size_override("font_size", 18)
	hud_label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	hud_label.add_theme_constant_override("outline_size", 6)
	hud_label.modulate = Color(0.95, 0.90, 0.78)
	layer.add_child(hud_label)

	banner_label = Label.new()
	banner_label.name = "BannerLabel"
	banner_label.position = Vector2(60, 240)
	banner_label.size = Vector2(1160, 200)
	banner_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	banner_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	banner_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	banner_label.add_theme_font_size_override("font_size", 32)
	banner_label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	banner_label.add_theme_constant_override("outline_size", 10)
	banner_label.modulate = Color(1.0, 0.86, 0.58)
	layer.add_child(banner_label)

	helper_label = Label.new()
	helper_label.name = "HelperLabel"
	helper_label.position = Vector2(100, 632)
	helper_label.size = Vector2(1080, 68)
	helper_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	helper_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	helper_label.add_theme_font_size_override("font_size", 16)
	helper_label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	helper_label.add_theme_constant_override("outline_size", 5)
	helper_label.modulate = Color(0.78, 0.90, 0.95)
	layer.add_child(helper_label)

	overlay_panel = ColorRect.new()
	overlay_panel.name = "MenuOverlayPanel"
	overlay_panel.position = Vector2(300, 250)
	overlay_panel.size = Vector2(680, 180)
	overlay_panel.color = Color(0.015, 0.022, 0.035, 0.78)
	overlay_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	layer.add_child(overlay_panel)
	layer.move_child(overlay_panel, 0)

	var top_accent := ColorRect.new()
	top_accent.name = "TopAccent"
	top_accent.position = Vector2(0, 0)
	top_accent.size = Vector2(1280, 6)
	top_accent.color = Color(0.94, 0.66, 0.28, 0.92)
	top_accent.mouse_filter = Control.MOUSE_FILTER_IGNORE
	layer.add_child(top_accent)

	var bottom_accent := ColorRect.new()
	bottom_accent.name = "BottomAccent"
	bottom_accent.position = Vector2(0, 714)
	bottom_accent.size = Vector2(1280, 6)
	bottom_accent.color = Color(0.20, 0.50, 0.62, 0.88)
	bottom_accent.mouse_filter = Control.MOUSE_FILTER_IGNORE
	layer.add_child(bottom_accent)

	hp_bar = ProgressBar.new()
	hp_bar.name = "HpBar"
	hp_bar.position = Vector2(920, 34)
	hp_bar.size = Vector2(290, 22)
	hp_bar.show_percentage = false
	hp_bar.max_value = 100.0
	hp_bar.value = 100.0
	layer.add_child(hp_bar)

	boss_bar = ProgressBar.new()
	boss_bar.name = "BossBar"
	boss_bar.position = Vector2(920, 64)
	boss_bar.size = Vector2(290, 16)
	boss_bar.show_percentage = false
	boss_bar.max_value = 260.0
	boss_bar.visible = false
	layer.add_child(boss_bar)

	for i in range(3):
		var pip := ColorRect.new()
		pip.name = "ZonePip%d" % i
		pip.position = Vector2(40 + i * 44, 160)
		pip.size = Vector2(34, 8)
		pip.color = Color(0.18, 0.22, 0.24, 0.95)
		pip.mouse_filter = Control.MOUSE_FILTER_IGNORE
		layer.add_child(pip)
		zone_pips.append(pip)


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
	if animation == "Idle" or animation == "Walk":
		var anim := player.get_animation(animation)
		if anim != null:
			anim.loop_mode = Animation.LOOP_LINEAR
	player.play(animation)
	return true


func _build_attack_vfx() -> void:
	_attack_vfx = MeshInstance3D.new()
	_attack_vfx.name = "AttackVFX"
	var mesh := CylinderMesh.new()
	mesh.top_radius = 1.05
	mesh.bottom_radius = 1.05
	mesh.height = 0.05
	mesh.radial_segments = 24
	_attack_vfx.mesh = mesh
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.albedo_color = Color(1.0, 0.52, 0.16, 0.62)
	mat.emission_enabled = true
	mat.emission = Color(1.0, 0.42, 0.10)
	mat.emission_energy_multiplier = 1.4
	_attack_vfx.material_override = mat
	_attack_vfx.visible = false
	add_child(_attack_vfx)


func _style_actor(actor: Node3D, role: String = "actor") -> void:
	if actor == null:
		return
	if actor == workshop_actor:
		role = "prop"
	elif actor == gate_actor:
		role = "prop"
	elif actor == player_actor:
		role = "player"
	ArtDirection.style_subtree(actor, art_profile, role)


func _sync_actors() -> void:
	if player_actor == null:
		player_actor = _instance_model("windforge_scout", 1.0)
		player_actor.name = "PlayerActor"
		actors_root.add_child(player_actor)
		_player_anim = _find_animation_player(player_actor)
		if _player_anim != null:
			for loop_name in ["Idle", "Walk"]:
				if _player_anim.has_animation(loop_name):
					var loop_anim := _player_anim.get_animation(loop_name)
					if loop_anim != null:
						loop_anim.loop_mode = Animation.LOOP_LINEAR
			if not _player_anim.animation_started.is_connected(_on_player_anim_started):
				_player_anim.animation_started.connect(_on_player_anim_started)
		_play_actor_animation(player_actor, "Idle")
		_style_actor(player_actor, "player")

	if workshop_actor == null:
		workshop_actor = _instance_model("forge_gate", 0.68)
		workshop_actor.name = "Workshop"
		workshop_actor.position = Vector3(state.WORKSHOP_POS.x, 0.0, state.WORKSHOP_POS.y)
		actors_root.add_child(workshop_actor)
		_style_actor(workshop_actor, "prop")

	if gate_actor == null:
		gate_actor = _instance_model("forge_gate", 0.85)
		gate_actor.name = "ForgeGate"
		gate_actor.position = Vector3(state.GATE_POS.x, 0.0, state.GATE_POS.y)
		actors_root.add_child(gate_actor)
		_style_actor(gate_actor, "prop")

	var live_nodes: Dictionary = {}
	if state.phase == state.Phase.EXPLORE:
		for node in state.nodes:
			if bool(node["collected"]):
				continue
			var node_id := str(node["id"])
			var key := "node_" + node_id
			live_nodes[key] = true
			if not node_actors.has(key):
				var kind := str(node["kind"])
				var scale_value := 0.55 if kind == "scrap" else (0.76 if kind == "aether" else 0.66)
				var crystal := _instance_model("aether_crystal", scale_value)
				crystal.name = key
				crystal.set_meta("kind", kind)
				actors_root.add_child(crystal)
				node_actors[key] = crystal
				_style_actor(crystal, "prop")
			var np: Vector2 = node["pos"]
			var crystal_actor: Node3D = node_actors[key]
			crystal_actor.position = Vector3(np.x, 0.0, np.y)
			crystal_actor.rotation.y += 0.01
	for key in node_actors.keys():
		if not live_nodes.has(str(key)):
			var old_node: Node = node_actors[key]
			old_node.queue_free()
			node_actors.erase(key)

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
			if kind == "mire_colossus" and not _boss_horn_played:
				_boss_horn_played = true
				_play_sfx("boss_horn")
			var enemy_anim_player := _find_animation_player(actor)
			if enemy_anim_player != null and not enemy_anim_player.animation_started.is_connected(_on_enemy_anim_started):
				enemy_anim_player.animation_started.connect(_on_enemy_anim_started)
			_play_actor_animation(actor, "Idle")
			_style_actor(actor, "enemy")
			actors[key] = actor
		var enemy_actor: Node3D = actors[key]
		var p: Vector2 = e["pos"]
		var previous_enemy_pos := enemy_actor.position
		enemy_actor.position = Vector3(p.x, 0.0, p.y)
		var to_player := Vector2(state.player_pos.x - p.x, state.player_pos.y - p.y)
		if to_player.length() > 0.05:
			enemy_actor.rotation.y = atan2(to_player.x, to_player.y) + PI
		var base_scale: Vector3 = enemy_actor.get_meta("base_scale", Vector3.ONE)
		enemy_actor.scale = base_scale * (1.12 if _hit_flash_timer > 0.0 else 1.0)
		if int(_enemy_attack_until.get(key, -1)) <= Engine.get_frames_drawn():
			var enemy_moved := previous_enemy_pos.distance_to(enemy_actor.position) > 0.012
			var enemy_wanted := "Walk" if enemy_moved else "Idle"
			var enemy_anim := enemy_actor.find_child("AnimationPlayer", true, false) as AnimationPlayer
			if enemy_anim == null:
				enemy_anim = _find_animation_player(enemy_actor)
			if enemy_anim != null and enemy_anim.has_animation(enemy_wanted) and enemy_anim.current_animation != enemy_wanted:
				_play_actor_animation(enemy_actor, enemy_wanted)
		if _enemy_attack_until.get(key, -1) > Engine.get_frames_drawn() + 1:
			enemy_actor.set_meta("attacking", true)
		else:
			enemy_actor.set_meta("attacking", false)
	for key in actors.keys():
		var key_name := str(key)
		if not live_ids.has(key_name):
			var old_actor: Node = actors[key_name]
			old_actor.queue_free()
			actors.erase(key_name)

	player_actor.position = Vector3(state.player_pos.x, 0.0, state.player_pos.y)
	if _move_dir.length() > 0.1:
		player_actor.rotation.y = atan2(_move_dir.x, _move_dir.y) + PI
	camera.position = Vector3(state.player_pos.x, 9.8, state.player_pos.y + 12.2)
	camera.look_at(Vector3(state.player_pos.x, 1.1, state.player_pos.y - 0.8), Vector3.UP)
	var lift := get_node_or_null("ExtractionLift") as MeshInstance3D
	if lift != null:
		lift.visible = state.phase == state.Phase.EXTRACT
	if _last_zone_applied != state.stage:
		_last_zone_applied = state.stage
		ArtDirection.apply_zone_theme(self, art_profile, state.stage)


func _mark_audio_sync(group: String) -> void:
	if not _audio_sync_groups.has(group):
		return
	var entry: Dictionary = _audio_sync_groups[group]
	if bool(entry.get("resolved", false)):
		return
	var frame := Engine.get_frames_drawn()
	var skew := absi(frame - int(entry.get("frame", frame)))
	entry["resolved"] = true
	entry["skew_frames"] = skew
	_audio_sync_skew_max = maxi(_audio_sync_skew_max, skew)


func _on_player_anim_started(anim_name: StringName) -> void:
	if str(anim_name) == "Attack":
		_mark_audio_sync("attack:player")


func _on_enemy_anim_started(anim_name: StringName) -> void:
	if str(anim_name) == "Attack":
		_mark_audio_sync("hurt:enemy")


func _play_sfx(id: String, sync_group: String = "") -> void:
	if not audio_streams.has(id):
		return
	sfx_player.stream = audio_streams[id]
	sfx_player.play()
	_sfx_plays += 1
	_audio_cue_events += 1
	if sync_group != "":
		_audio_sync_groups[sync_group] = {
			"frame": Engine.get_frames_drawn(),
			"cue": id,
			"tick_usec": Time.get_ticks_usec(),
			"resolved": false,
		}


func _sync_music() -> void:
	if music_player == null or not audio_streams.has("combat_drone"):
		return
	var signature := state.phase_name()
	if signature == _music_signature:
		return
	_music_signature = signature
	if state.phase == state.Phase.COMBAT or state.phase == state.Phase.UPGRADE:
		if not music_player.playing:
			music_player.play()
			_music_play_events += 1
	else:
		if music_player.playing:
			music_player.stop()


func _quit_clean() -> void:
	if sfx_player != null:
		sfx_player.stop()
		sfx_player.stream = null
	if ambient_player != null:
		ambient_player.stop()
		ambient_player.stream = null
	if music_player != null:
		music_player.stop()
		music_player.stream = null
	get_tree().quit(0)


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
	music_player.volume_db = (-22.0 + sfx_db) if linear > 0.0 else -80.0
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
		"art_profile": art_profile,
	}


func _apply_art_profile(announce: bool = true) -> void:
	var info: Dictionary = ArtDirection.apply_scene(self, art_profile)
	ArtDirection.apply_zone_theme(self, art_profile, state.stage)
	ArtDirection.style_subtree(actors_root, art_profile, "actor")
	if player_actor != null:
		ArtDirection.style_subtree(player_actor, art_profile, "player")
	if workshop_actor != null:
		ArtDirection.style_subtree(workshop_actor, art_profile, "prop")
	if gate_actor != null:
		ArtDirection.style_subtree(gate_actor, art_profile, "prop")
	if announce:
		art_switches += 1
		print("WINDFORGE_ART_PROFILE=%s shader=%s switches=%d" % [
			info.get("profile", art_profile), info.get("shader", ""), art_switches
		])
	_update_ui()


func _save_game() -> bool:
	if not state.can_save():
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
	if not state.load_save_json(raw):
		return false
	_last_phase = -1
	_sync_actors()
	_update_ui()
	return true


func _finish_journey() -> void:
	if _journey_emitted:
		return
	_journey_emitted = true
	var receipt: Dictionary = state.save_dict()
	receipt["journey_events"] = state.journey_events
	receipt["phase"] = state.phase_name()
	receipt["journey_complete"] = state.journey_complete
	receipt["art_profile"] = art_profile
	receipt["art_switches"] = art_switches
	receipt["generated_at_unix"] = Time.get_unix_time_from_system()
	var file := FileAccess.open("user://journey_receipt.json", FileAccess.WRITE)
	if file != null:
		file.store_string(JSON.stringify(receipt, "\t"))
		file.close()
	print("WINDFORGE_JOURNEY_COMPLETE events=%d art_profile=%s" % [state.journey_events.size(), art_profile])


func _unhandled_input(event: InputEvent) -> void:
	if not (event is InputEventKey):
		return
	var key_event := event as InputEventKey
	var key: int = key_event.keycode if key_event.keycode != 0 else key_event.physical_keycode
	var tracked := [KEY_W, KEY_A, KEY_S, KEY_D, KEY_SPACE, KEY_J]
	if tracked.has(key):
		_held_keys[key] = key_event.pressed
		if not key_event.pressed or key_event.echo:
			return
	elif not key_event.pressed or key_event.echo:
		return
	_last_input_event_usec = Time.get_ticks_usec()
	_pending_input_latency = true
	if state.phase == state.Phase.TITLE and key == KEY_ENTER:
		state.start_run()
		_paused = false
		_play_sfx("upgrade")
		print("WINDFORGE_JOURNEY_STARTED")
	elif state.phase == state.Phase.END and key == KEY_ENTER:
		state.start_run()
		_journey_emitted = false
		_paused = false
		_last_zone_applied = -1
		_boss_horn_played = false
		_play_sfx("upgrade")
		print("WINDFORGE_NEW_EXPEDITION_STARTED")
	elif key == KEY_E:
		var prev_phase: int = state.phase
		var prev_repair: int = state.repair_level
		var prev_resources: Dictionary = state.resources.duplicate()
		if state.interact():
			if state.repair_level > prev_repair:
				_play_sfx("upgrade")
			elif prev_phase == state.Phase.EXPLORE and state.phase == state.Phase.EXPLORE and state.resources != prev_resources:
				_play_sfx("pickup")
			elif prev_phase == state.Phase.EXPLORE and state.phase == state.Phase.COMBAT:
				_play_sfx("gate_open")
			elif state.phase == state.Phase.END:
				_play_sfx("victory")
			_last_phase = -1
			_sync_actors()
			if state.phase == state.Phase.END:
				_finish_journey()
		_update_ui()
	elif state.phase == state.Phase.UPGRADE:
		if key == KEY_1 or key == KEY_2 or key == KEY_3:
			var choice := 0 if key == KEY_1 else (1 if key == KEY_2 else 2)
			if state.choose_upgrade(choice):
				_save_game()
				_last_phase = -1
				_play_sfx("upgrade")
				_sync_actors()
				if state.phase == state.Phase.EXTRACT:
					_play_sfx("victory")
	elif state.phase == state.Phase.DEAD and key == KEY_R:
		if state.retry():
			_play_sfx("upgrade")
			_save_game()
			_last_phase = -1
			_sync_actors()
	elif key == KEY_F5:
		_save_game()
	elif key == KEY_F9:
		if _load_game():
			_play_sfx("upgrade")
	elif key == KEY_ESCAPE:
		if state.phase == state.Phase.EXPLORE or state.phase == state.Phase.TUTORIAL or state.phase == state.Phase.COMBAT:
			_paused = not _paused
		else:
			_quit_clean()
	elif key == KEY_P and [state.Phase.EXPLORE, state.Phase.COMBAT, state.Phase.TUTORIAL].has(state.phase):
		_paused = not _paused
	elif key == KEY_Q:
		_quit_clean()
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
	elif key == KEY_F2:
		art_profile = ArtDirection.next_profile(art_profile)
		_apply_art_profile(true)


func _process(delta: float) -> void:
	if _asset_error:
		return
	_frame_time_samples.append(clampf(delta, 0.0, 1.0))
	if _frame_time_samples.size() > 600:
		_frame_time_samples.pop_front()
	var input_vec := Vector2.ZERO
	if not _paused:
		input_vec.x = (1.0 if bool(_held_keys.get(KEY_D, false)) else 0.0) - (1.0 if bool(_held_keys.get(KEY_A, false)) else 0.0)
		input_vec.y = (1.0 if bool(_held_keys.get(KEY_S, false)) else 0.0) - (1.0 if bool(_held_keys.get(KEY_W, false)) else 0.0)
	var action := bool(_held_keys.get(KEY_SPACE, false)) or bool(_held_keys.get(KEY_J, false))
	_move_dir = input_vec.limit_length(1.0)
	var pre_pos: Vector2 = state.player_pos
	var pre_phase: int = state.phase
	var pre_attack: int = state.attack_serial
	var pre_events: int = state.journey_events.size()
	if [state.Phase.TUTORIAL, state.Phase.EXPLORE, state.Phase.COMBAT, state.Phase.EXTRACT].has(state.phase) and not _paused:
		state.step(input_vec, action, delta)
	if _pending_input_latency and (state.player_pos != pre_pos or state.attack_serial != pre_attack or state.phase != pre_phase or state.journey_events.size() != pre_events):
		var latency_ms := float(Time.get_ticks_usec() - _last_input_event_usec) / 1000.0
		_input_latency_samples.append(clampf(latency_ms, 0.0, 1000.0))
		if _input_latency_samples.size() > 600:
			_input_latency_samples.pop_front()
		_pending_input_latency = false
	if state.attack_serial != _last_attack_serial:
		_last_attack_serial = state.attack_serial
		_play_sfx("attack", "attack:player")
		_player_attack_anim_timer = 0.24
		if _player_anim != null and _player_anim.has_animation("Attack"):
			_player_anim.play("Attack")
			_animation_plays += 1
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
		_play_sfx("hurt", "hurt:enemy")
		var attacker_key := "enemy_%d" % int(state.last_damage_enemy_id)
		var attacker: Node3D = actors.get(attacker_key, null) as Node3D
		if attacker == null and not actors.is_empty():
			attacker = actors.values()[0] as Node3D
			attacker_key = str(actors.keys()[0])
		if attacker != null:
			_enemy_attack_until[attacker_key] = Engine.get_frames_drawn() + 20
			if _play_actor_animation(attacker, "Attack"):
				_enemy_attack_animations += 1
	_sync_music()
	self._player_attack_anim_timer = maxf(0.0, self._player_attack_anim_timer - delta)
	if self._player_attack_anim_timer <= 0.0 and _player_anim != null:
		var wanted_anim := "Idle"
		if state.phase == state.Phase.DEAD and _player_anim.has_animation("Death"):
			wanted_anim = "Death"
		elif _move_dir.length() > 0.1 and _player_anim.has_animation("Walk"):
			wanted_anim = "Walk"
		if _player_anim.has_animation(wanted_anim) and _player_anim.current_animation != wanted_anim:
			_player_anim.play(wanted_anim)
			_animation_plays += 1
	if state.defeat_serial != _last_defeat_serial:
		_last_defeat_serial = state.defeat_serial
		if state.last_defeated_kind != "" and models.has(state.last_defeated_kind):
			var corpse := _instance_model(state.last_defeated_kind, 1.0)
			if corpse != null:
				corpse.name = "Defeated_%d" % state.defeat_serial
				corpse.position = Vector3(state.last_defeated_pos.x, 0.0, state.last_defeated_pos.y)
				actors_root.add_child(corpse)
				_style_actor(corpse, "enemy")
				if _play_actor_animation(corpse, "Death"):
					_enemy_death_animations += 1
				_death_effects.append({"node": corpse, "until": Engine.get_frames_drawn() + 95})
	for death_idx in range(_death_effects.size() - 1, -1, -1):
		var death_effect: Dictionary = _death_effects[death_idx]
		if Engine.get_frames_drawn() >= int(death_effect["until"]):
			var dead_node: Node3D = death_effect["node"]
			if is_instance_valid(dead_node):
				dead_node.queue_free()
			_death_effects.remove_at(death_idx)
	_attack_vfx_timer = maxf(0.0, _attack_vfx_timer - delta)
	if _attack_vfx_timer > 0.0:
		_attack_vfx.position = Vector3(state.player_pos.x, 0.12, state.player_pos.y)
		_attack_vfx.scale = Vector3.ONE * (0.55 + (0.18 - _attack_vfx_timer) * 3.0)
	else:
		_attack_vfx.visible = false
	_hit_flash_timer = maxf(0.0, _hit_flash_timer - delta)
	var anim_time := Time.get_ticks_msec() / 1000.0
	for ember in ember_meshes:
		var base_pos: Vector3 = ember.get_meta("base_pos")
		var phase_value: float = ember.get_meta("phase")
		ember.position = base_pos + Vector3(sin(anim_time * 0.9 + phase_value) * 0.28, sin(anim_time * 1.7 + phase_value) * 0.34, cos(anim_time * 0.7 + phase_value) * 0.20)
	if workshop_actor != null:
		workshop_actor.position.y = 0.04 * sin(anim_time * 2.1)
	if gate_actor != null:
		gate_actor.position.y = 0.03 * sin(anim_time * 1.7 + 1.0)
	for crystal_key in node_actors.keys():
		var crystal_node: Node3D = node_actors[crystal_key]
		crystal_node.position.y = 0.08 + 0.06 * sin(anim_time * 2.6 + float(str(crystal_key).length()))
	_sync_actors()
	_update_ui()
	if state.phase == state.Phase.END and not _journey_emitted:
		_finish_journey()
	if DisplayServer.get_name() != "headless":
		var draw_calls := int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
		var primitives := int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME))
		_perf_draw_calls_max = maxi(_perf_draw_calls_max, draw_calls)
		_perf_primitives_max = maxi(_perf_primitives_max, primitives)
		_perf_frames_sampled += 1
		_schedule_capture_if_needed()


func _schedule_capture_if_needed() -> void:
	if _capture_scheduled or _capture_queue.is_empty():
		return
	_capture_scheduled = true
	RenderingServer.frame_post_draw.connect(_capture_after_draw, CONNECT_ONE_SHOT)


func request_capture(label: String) -> bool:
	if label.strip_edges() == "":
		return false
	for ch in label:
		if not ((ch >= "a" and ch <= "z") or (ch >= "A" and ch <= "Z") or (ch >= "0" and ch <= "9") or ch == "-" or ch == "_"):
			return false
	_capture_queue.append(label)
	_schedule_capture_if_needed()
	return true


func _capture_after_draw() -> void:
	_capture_scheduled = false
	if _capture_queue.is_empty():
		return
	var label := str(_capture_queue.pop_front())
	var image := get_viewport().get_texture().get_image()
	var path := "user://captures/%s.png" % label
	var err := image.save_png(path)
	_capture_count += 1
	print("WINDFORGE_CAPTURE label=%s path=%s width=%d height=%d err=%d" % [
		label, path, image.get_width(), image.get_height(), err
	])
	_schedule_capture_if_needed()


func rendering_snapshot() -> Dictionary:
	var sample_sorted := _frame_time_samples.duplicate()
	sample_sorted.sort()
	var sample_count := sample_sorted.size()
	var mean_s := 0.0
	if sample_count > 0:
		for value in sample_sorted:
			mean_s += value
		mean_s /= float(sample_count)
	var p95_s: float = 0.0
	var max_s: float = 0.0
	if sample_count > 0:
		p95_s = float(sample_sorted[mini(sample_count - 1, maxi(0, int(ceil(float(sample_count) * 0.95)) - 1))])
		max_s = float(sample_sorted[sample_count - 1])
	var lat_sorted := _input_latency_samples.duplicate()
	lat_sorted.sort()
	var lat_count := lat_sorted.size()
	var lat_mean := 0.0
	var lat_p95 := 0.0
	var lat_max := 0.0
	if lat_count > 0:
		for value in lat_sorted:
			lat_mean += value
		lat_mean /= float(lat_count)
		lat_p95 = float(lat_sorted[mini(lat_count - 1, maxi(0, int(ceil(float(lat_count) * 0.95)) - 1))])
		lat_max = float(lat_sorted[lat_count - 1])
	var sync_total := _audio_sync_groups.size()
	var sync_resolved := 0
	for key in _audio_sync_groups:
		if bool(_audio_sync_groups[key].get("resolved", false)):
			sync_resolved += 1
	return {
		"display_driver": DisplayServer.get_name(),
		"renderer": RenderingServer.get_current_rendering_method(),
		"rendering_driver": RenderingServer.get_current_rendering_driver_name(),
		"adapter": RenderingServer.get_video_adapter_name(),
		"vendor": RenderingServer.get_video_adapter_vendor(),
		"art_profile": art_profile,
		"draw_calls_max": _perf_draw_calls_max,
		"primitives_max": _perf_primitives_max,
		"frames_sampled": _perf_frames_sampled,
		"frames_drawn": Engine.get_frames_drawn(),
		"fps_monitor": Performance.get_monitor(Performance.TIME_FPS),
		"frame_time_ms_mean": roundi(int(mean_s * 1000000.0)) / 1000.0,
		"frame_time_ms_p95": roundi(int(p95_s * 1000000.0)) / 1000.0,
		"frame_time_ms_max": roundi(int(max_s * 1000000.0)) / 1000.0,
		"frame_time_samples": sample_count,
		"fps_from_mean_delta": roundi(int((1.0 / mean_s if mean_s > 0.0 else 0.0) * 1000.0)) / 1000.0,
		"captures": _capture_count,
		"sfx_plays": _sfx_plays,
		"audio_cue_events": _audio_cue_events,
		"audio_sync_groups": sync_total,
		"audio_sync_resolved": sync_resolved,
		"audio_sync_max_frame_skew": _audio_sync_skew_max,
		"audio_music_played": music_player != null and music_player.playing,
		"music_play_events": _music_play_events,
		"animation_plays": _animation_plays,
		"enemy_attack_animations": _enemy_attack_animations,
		"enemy_death_animations": _enemy_death_animations,
		"input_latency_samples": lat_count,
		"input_latency_ms_mean": roundi(int(lat_mean * 1000.0)) / 1000.0,
		"input_latency_ms_p95": roundi(int(lat_p95 * 1000.0)) / 1000.0,
		"input_latency_ms_max": roundi(int(lat_max * 1000.0)) / 1000.0,
		"audio_driver": AudioServer.get_driver_name(),
		"phase": state.phase_name(),
		"claim_scope": "TEST_ENV_ONLY_LOCAL_RENDER",
	}


func _resource_line() -> String:
	return "SCRAP %d • AETHER %d • GEAR %d • REPAIR L%d/3" % [
		int(state.resources.get("scrap", 0)),
		int(state.resources.get("aether", 0)),
		int(state.resources.get("gear", 0)),
		state.repair_level,
	]


func _update_ui() -> void:
	var boss_hp := ""
	for enemy in state.enemies:
		var e: Dictionary = enemy
		if bool(e["boss"]):
			boss_hp = " • BOSS %d/%d" % [int(e["hp"]), int(e["max_hp"])]
	var audio_status := "AUDIO MUTED" if _muted else "VOL %d0%%" % _volume_step
	hud_label.text = "WINDFORGE EXPEDITION — %s\nHP %d/%d • ZONE %d/3 • %s • KILLS %d%s\n%s • %s\n%s" % [
		ArtDirection.profile_info(art_profile)["display_name"],
		int(state.player_hp), int(state.player_max_hp), state.stage + 1,
		_resource_line(), state.kills, boss_hp, state.message, audio_status, "PAUSED" if _paused else "",
	]
	match state.phase:
		state.Phase.TITLE:
			banner_label.text = "WINDFORGE EXPEDITION\n[ENTER] Begin • [F2] Art Profile: %s\n[Q] Quit" % ArtDirection.profile_info(art_profile)["display_name"]
			helper_label.text = "Original action-workshop demo • WASD scout • E interact • SPACE strike • F5/F9 save/load"
		state.Phase.TUTORIAL:
			banner_label.text = "TUTORIAL — FIND THE FORGE WORKSHOP\nWASD to move • E to collect • SPACE to strike"
			helper_label.text = "Collect scrap/aether, repair the workshop, then step into the gate"
		state.Phase.EXPLORE:
			banner_label.text = "ZONE %d — GATHER & REPAIR\n[E] near node = collect • [E] at workshop = repair • [E] at gate = fight" % (state.stage + 1)
			helper_label.text = "Resources pay for repair levels; the gate unlocks at repair level %d" % (state.stage + 1)
		state.Phase.COMBAT:
			banner_label.text = "COMBAT — %s\nMove with WASD • Strike with SPACE" % ("BOSS: MIRE COLOSSUS" if state.stage == 2 else "CLEAR THE PATROL")
			helper_label.text = "Death: [R] retry current encounter • F5 save • F9 load"
		state.Phase.UPGRADE:
			banner_label.text = "FORGE BOON\n[1] Storm Edge   [2] Ember Heart   [3] Gale Step"
			helper_label.text = "Choose one permanent upgrade; route continues to the next exploration zone"
		state.Phase.EXTRACT:
			banner_label.text = "BOSS DEFEATED — RETURN TO EXTRACTION\nWalk to the lit lift near arena center and press [E]"
			helper_label.text = "F2 Art Profile: %s • F5 save • F9 load" % ArtDirection.profile_info(art_profile)["display_name"]
		state.Phase.DEAD:
			banner_label.text = "FALLEN IN THE FORGE\nPress [R] to retry the current encounter"
			helper_label.text = "Repair progress, collected resources and boons are preserved"
		state.Phase.END:
			banner_label.text = "EXPEDITION COMPLETE\nForge wind freed • Kills %d • Boons %d • [ENTER] New Expedition • [Q] Quit" % [state.kills, state.upgrades.size()]
			helper_label.text = "[ENTER] New Expedition • [F2] Switch Art • Next destination: The Glass Foundry • %s" % ArtDirection.profile_info(art_profile)["display_name"]
		_:
			banner_label.text = ""
			helper_label.text = ""
	if _paused:
		banner_label.text = "PAUSED\n[P/ESC] Resume • [M] Mute • [+/-] Volume • [F11] Fullscreen • [Q] Quit"
		helper_label.text = "Art profile: %s • Audio: %s • Volume: %d%%" % [
			art_profile, "muted" if _muted else "on", 0 if _muted else _volume_step * 10
		]
	hp_bar.value = state.player_hp
	hp_bar.max_value = state.player_max_hp
	hp_bar.modulate = ArtDirection.profile_info(art_profile)["accent"]
	var boss_visible := false
	for enemy in state.enemies:
		var e: Dictionary = enemy
		if bool(e.get("boss", false)):
			boss_bar.max_value = float(e.get("max_hp", 1.0))
			boss_bar.value = float(e.get("hp", 0.0))
			boss_bar.visible = true
			boss_visible = true
	if not boss_visible:
		boss_bar.visible = false
	overlay_panel.visible = _paused or state.phase == state.Phase.TITLE or state.phase == state.Phase.DEAD or state.phase == state.Phase.UPGRADE
	for i in range(zone_pips.size()):
		zone_pips[i].color = ArtDirection.profile_info(art_profile)["accent"] if i <= state.stage else Color(0.14, 0.18, 0.21, 0.85)
