class_name WindforgeArtDirection
extends RefCounted
## Two switchable original art-direction profiles sharing the same meshes,
## rigs, animation clips and gameplay. Style lives in material/environment only.

const PAINTED_SHADER := preload("res://shaders/painted_frontier.gdshader")
const INKED_SHADER := preload("res://shaders/inked_myth.gdshader")
const PAINTED_TEX := preload("res://assets/textures/painted_brush.png")
const INK_TEX := preload("res://assets/textures/ink_grain.png")

const PROFILES := {
	"painted-frontier": {
		"display_name": "Painted Frontier",
		"blurb": "Warm gouache plate shapes, ochre rim light, layered brush bands",
		"primary": Color(0.16, 0.42, 0.50, 1.0),
		"secondary": Color(0.82, 0.56, 0.25, 1.0),
		"accent": Color(0.94, 0.76, 0.40, 1.0),
		"sky": Color(0.05, 0.13, 0.22, 1.0),
		"horizon": Color(0.62, 0.38, 0.20, 1.0),
		"ground": Color(0.17, 0.14, 0.11, 1.0),
		"fog": Color(0.46, 0.30, 0.18, 1.0),
		"fog_density": 0.010,
		"light": Color(1.0, 0.82, 0.60, 1.0),
		"light_energy": 1.55,
		"ambient": 0.62,
		"shader": "res://shaders/painted_frontier.gdshader",
		"ui_panel": Color(0.025, 0.04, 0.055, 0.80),
		"ui_text": Color(0.97, 0.90, 0.76, 1.0),
	},
	"inked-myth": {
		"display_name": "Inked Myth",
		"blurb": "High-contrast ink blocks, crimson aura, obsidian rim light",
		"primary": Color(0.17, 0.21, 0.31, 1.0),
		"secondary": Color(0.90, 0.24, 0.28, 1.0),
		"accent": Color(0.92, 0.88, 0.72, 1.0),
		"sky": Color(0.045, 0.05, 0.085, 1.0),
		"horizon": Color(0.46, 0.10, 0.15, 1.0),
		"ground": Color(0.10, 0.10, 0.135, 1.0),
		"fog": Color(0.24, 0.065, 0.095, 1.0),
		"fog_density": 0.012,
		"light": Color(1.0, 0.70, 0.76, 1.0),
		"light_energy": 1.7,
		"ambient": 0.72,
		"shader": "res://shaders/inked_myth.gdshader",
		"ui_panel": Color(0.035, 0.02, 0.04, 0.90),
		"ui_text": Color(0.98, 0.86, 0.83, 1.0),
	},
}


static func normalize(profile: String) -> String:
	var key := profile.strip_edges().to_lower().replace("_", "-")
	if key == "":
		return "painted-frontier"
	if key == "painted" or key == "paintedfrontier" or key == "painted-frontier-original":
		return "painted-frontier"
	if key == "inked" or key == "inkedmyth" or key == "inked-myth":
		return "inked-myth"
	if PROFILES.has(key):
		return key
	return "painted-frontier"


static func profile_info(profile: String) -> Dictionary:
	return PROFILES.get(normalize(profile), PROFILES["painted-frontier"])


static func next_profile(profile: String) -> String:
	return "inked-myth" if normalize(profile) == "painted-frontier" else "painted-frontier"


static func make_material(profile: String, tint_shift: float = 0.0) -> ShaderMaterial:
	var info := profile_info(profile)
	var mat := ShaderMaterial.new()
	mat.shader = PAINTED_SHADER if normalize(profile) == "painted-frontier" else INKED_SHADER
	var primary: Color = info["primary"]
	var secondary: Color = info["secondary"]
	if tint_shift != 0.0:
		primary = primary.lightened(clampf(tint_shift, 0.0, 0.35))
		secondary = secondary.darkened(clampf(-tint_shift, 0.0, 0.35))
	mat.set_shader_parameter("primary_color", primary)
	mat.set_shader_parameter("secondary_color", secondary)
	mat.set_shader_parameter("albedo_tex", PAINTED_TEX if normalize(profile) == "painted-frontier" else INK_TEX)
	if normalize(profile) == "painted-frontier":
		mat.set_shader_parameter("brush_scale", 1.0 + absf(tint_shift) * 2.0)
	else:
		mat.set_shader_parameter("ink_strength", 1.0 + absf(tint_shift) * 2.0)
	return mat


static func style_subtree(node: Node, profile: String, role: String = "actor") -> void:
	var key := normalize(profile)
	for mesh in node.find_children("*", "MeshInstance3D", true, false):
		if not (mesh is MeshInstance3D):
			continue
		var mesh_node := mesh as MeshInstance3D
		if mesh_node.name == "AttackVFX":
			continue
		var shift := 0.08 if role == "player" else (-0.06 if role == "enemy" else (0.16 if role == "decor" else 0.0))
		if mesh_node.name.findn("crystal") >= 0 or mesh_node.name.findn("node") >= 0:
			shift = 0.20
		elif mesh_node.name.findn("Ember") >= 0 or mesh_node.name.findn("Brazier") >= 0:
			shift = 0.30
		elif mesh_node.name == "ForgeGate" or mesh_node.name == "Workshop":
			shift = 0.12
		mesh_node.material_override = make_material(key, shift)
		if key == "inked-myth" and mesh_node.name.findn("outline") >= 0:
			mesh_node.visible = true


static func apply_scene(root: Node3D, profile: String) -> Dictionary:
	var key := normalize(profile)
	var info: Dictionary = PROFILES[key]
	var sky_col: Color = info["sky"]
	var horizon_col: Color = info["horizon"]
	var ground_col: Color = info["ground"]
	var world_env := root.find_child("WorldEnv", true, false) as WorldEnvironment
	if world_env != null and world_env.environment != null:
		var env := world_env.environment
		env.fog_enabled = true
		env.fog_light_color = info["fog"]
		env.fog_density = float(info["fog_density"])
		env.ambient_light_energy = float(info["ambient"])
		env.ambient_light_color = sky_col.lerp(horizon_col, 0.35)
		if env.sky != null and env.sky.sky_material != null:
			var sky_mat := env.sky.sky_material
			if sky_mat is ProceduralSkyMaterial:
				sky_mat.sky_top_color = sky_col
				sky_mat.sky_horizon_color = horizon_col
				sky_mat.ground_bottom_color = ground_col
				sky_mat.ground_horizon_color = horizon_col.darkened(0.35)
	var light := root.find_child("SunLight", true, false) as DirectionalLight3D
	if light != null:
		light.light_color = info["light"]
		light.light_energy = float(info["light_energy"])
		light.rotation_degrees = Vector3(-52.0, -34.0, 0.0) if key == "painted-frontier" else Vector3(-38.0, 24.0, -12.0)
	var ground := root.find_child("Ground", true, false) as MeshInstance3D
	if ground != null:
		var mat := StandardMaterial3D.new()
		mat.albedo_color = ground_col
		mat.roughness = 0.95
		ground.material_override = mat
	var rim_root := root.find_child("RimRocks", true, false)
	if rim_root != null:
		style_subtree(rim_root, key, "prop")
	var actors_root := root.find_child("Actors", true, false)
	if actors_root != null:
		style_subtree(actors_root, key, "actor")
	var decor_root := root.find_child("Decor", true, false)
	if decor_root != null:
		style_subtree(decor_root, key, "decor")
	var lift := root.find_child("ExtractionLift", true, false) as MeshInstance3D
	if lift != null:
		var lift_mat := StandardMaterial3D.new()
		lift_mat.albedo_color = info["accent"]
		lift_mat.emission_enabled = true
		lift_mat.emission = info["accent"]
		lift_mat.emission_energy_multiplier = 0.35 if key == "painted-frontier" else 1.1
		lift.material_override = lift_mat
	var ui_layer := root.find_child("UILayer", true, false) as CanvasLayer
	if ui_layer != null:
		var panel := ui_layer.find_child("HudPanel", true, false) as ColorRect
		if panel != null:
			panel.color = info["ui_panel"]
		var menu_panel := ui_layer.find_child("MenuOverlayPanel", true, false) as ColorRect
		if menu_panel != null:
			menu_panel.color = info["ui_panel"]
		var top_accent := ui_layer.find_child("TopAccent", true, false) as ColorRect
		if top_accent != null:
			top_accent.color = info["accent"]
		var bottom_accent := ui_layer.find_child("BottomAccent", true, false) as ColorRect
		if bottom_accent != null:
			bottom_accent.color = info["primary"].lightened(0.15)
		for label_name in ["HudLabel", "BannerLabel", "HelperLabel"]:
			var label := ui_layer.find_child(label_name, true, false) as Label
			if label != null:
				label.modulate = info["ui_text"]
	return {
		"profile": key,
		"display_name": info["display_name"],
		"shader": info["shader"],
		"blurb": info["blurb"],
		"switched_in_same_build": true,
	}


static func apply_zone_theme(root: Node3D, profile: String, stage: int) -> Dictionary:
	var key := normalize(profile)
	var info: Dictionary = PROFILES[key]
	var zone := clampi(stage, 0, 2)
	var sky: Color = info["sky"]
	var horizon: Color = info["horizon"]
	var ground: Color = info["ground"]
	var fog_col: Color = info["fog"]
	var fog_density := float(info["fog_density"])
	var light_col: Color = info["light"]
	var light_energy := float(info["light_energy"])
	var zone_name := "Forge Approach"
	if zone == 1:
		zone_name = "Aether Caverns"
		if key == "painted-frontier":
			sky = Color(0.03, 0.13, 0.17)
			horizon = Color(0.24, 0.46, 0.50)
			fog_col = Color(0.16, 0.40, 0.44)
			light_col = Color(0.68, 0.92, 1.0)
		else:
			sky = Color(0.03, 0.05, 0.13)
			horizon = Color(0.22, 0.26, 0.56)
			fog_col = Color(0.12, 0.16, 0.42)
			light_col = Color(0.68, 0.78, 1.0)
		fog_density = 0.011
	elif zone == 2:
		zone_name = "Mire Eclipse Citadel"
		if key == "painted-frontier":
			sky = Color(0.07, 0.04, 0.05)
			horizon = Color(0.56, 0.20, 0.12)
			fog_col = Color(0.42, 0.14, 0.10)
			light_col = Color(1.0, 0.62, 0.46)
		else:
			sky = Color(0.10, 0.02, 0.035)
			horizon = Color(0.64, 0.10, 0.16)
			fog_col = Color(0.38, 0.05, 0.10)
			light_col = Color(1.0, 0.56, 0.58)
		fog_density = 0.014
		light_energy += 0.2
	var world_env := root.find_child("WorldEnv", true, false) as WorldEnvironment
	if world_env != null and world_env.environment != null:
		var env := world_env.environment
		env.fog_light_color = fog_col
		env.fog_density = fog_density
		if env.sky != null and env.sky.sky_material is ProceduralSkyMaterial:
			var sky_mat := env.sky.sky_material as ProceduralSkyMaterial
			sky_mat.sky_top_color = sky
			sky_mat.sky_horizon_color = horizon
			sky_mat.ground_bottom_color = ground
			sky_mat.ground_horizon_color = horizon.darkened(0.35)
	var light := root.find_child("SunLight", true, false) as DirectionalLight3D
	if light != null:
		light.light_color = light_col
		light.light_energy = light_energy
	var ground_node := root.find_child("Ground", true, false) as MeshInstance3D
	if ground_node != null and ground_node.material_override is StandardMaterial3D:
		(ground_node.material_override as StandardMaterial3D).albedo_color = ground
	var decor_root := root.find_child("Decor", true, false)
	if decor_root != null:
		for z in range(3):
			var zone_group := decor_root.find_child("ZoneDecor%d" % z, true, false) as Node3D
			if zone_group != null:
				zone_group.visible = z == zone
	return {"zone": zone, "zone_name": zone_name, "profile": key}
