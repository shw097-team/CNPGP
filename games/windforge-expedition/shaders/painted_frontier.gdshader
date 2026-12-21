shader_type spatial;
render_mode specular_disabled;

uniform vec4 primary_color : source_color = vec4(0.24, 0.42, 0.46, 1.0);
uniform vec4 secondary_color : source_color = vec4(0.76, 0.58, 0.34, 1.0);
uniform float brush_scale = 1.0;
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap, repeat_enable;

varying vec3 world_pos;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	float wave = sin(world_pos.x * 2.7 * brush_scale + sin(world_pos.z * 1.9)) * 0.5 + 0.5;
	float layers = floor(wave * 3.0) / 2.0;
	float speck = sin((world_pos.x + world_pos.z + world_pos.y) * 11.0) * 0.05;
	float mix_value = clamp(0.16 + 0.68 * layers + speck, 0.0, 1.0);
	vec3 grain = texture(albedo_tex, UV * 2.0).rgb;
	ALBEDO = mix(primary_color.rgb, secondary_color.rgb, mix_value) * (0.62 + 0.62 * grain);
	ROUGHNESS = 0.92;
	METALLIC = 0.0;
}
