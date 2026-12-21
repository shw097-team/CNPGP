shader_type spatial;
render_mode specular_disabled;

uniform vec4 primary_color : source_color = vec4(0.10, 0.12, 0.17, 1.0);
uniform vec4 secondary_color : source_color = vec4(0.78, 0.19, 0.24, 1.0);
uniform float ink_strength = 1.0;
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap, repeat_enable;

varying vec3 world_pos;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	float cut = step(0.52, fract(world_pos.y * 1.35 + world_pos.x * 0.35));
	float pulse = 0.88 + 0.12 * sin(world_pos.y * 7.0);
	vec3 ink = vec3(0.075, 0.085, 0.13);
	vec3 body = mix(primary_color.rgb, secondary_color.rgb, cut);
	vec3 grain = texture(albedo_tex, UV * 2.4).rgb;
	ALBEDO = mix(ink, body, 0.94) * pulse * (0.68 + 0.55 * grain);
	EMISSION = mix(vec3(0.04, 0.055, 0.10), secondary_color.rgb, 0.20 * ink_strength);
	ROUGHNESS = 0.78;
}
