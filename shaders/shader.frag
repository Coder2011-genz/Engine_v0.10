#version 330 core

out vec4 fragColor;

in vec2 uv;
in vec3 v_normal;
in vec3 v_fragPos;
in vec3 frag_color;
in vec4 frag_pos_light_space;

uniform sampler2D u_texture;
uniform sampler2D shadow_map;
uniform vec3 light_position;
uniform vec3 light_color;
uniform vec3 camera_position;
uniform float ambient;
uniform float shininess;
uniform float gamma;
uniform float shadow_bias;

float calculateShadow(vec4 frag_pos_light_space, vec3 normal, vec3 light_dir) {
    // Perspective divide
    vec3 proj_coords = frag_pos_light_space.xyz / frag_pos_light_space.w;
    
    // Transform to [0,1] range
    proj_coords = proj_coords * 0.5 + 0.5;
    
    // Check if fragment is outside light's frustum
    if (proj_coords.z > 1.0)
        return 0.0;
    
    // Get closest depth value from shadow map
    float closest_depth = texture(shadow_map, proj_coords.xy).r;
    
    // Get current fragment depth
    float current_depth = proj_coords.z;
    
    // Calculate bias to prevent shadow acne
    float bias = max(shadow_bias * (1.0 - dot(normal, light_dir)), shadow_bias * 0.1);
    
    // PCF (Percentage Closer Filtering) for softer shadows
    float shadow = 0.0;
    vec2 texel_size = 1.0 / textureSize(shadow_map, 0);
    for(int x = -1; x <= 1; ++x) {
        for(int y = -1; y <= 1; ++y) {
            float pcf_depth = texture(shadow_map, proj_coords.xy + vec2(x, y) * texel_size).r;
            shadow += current_depth - bias > pcf_depth ? 1.0 : 0.0;
        }
    }
    shadow /= 9.0;
    
    return shadow;
}

void main() {
    vec3 norm = normalize(v_normal);
    vec3 lightDir = normalize(light_position - v_fragPos);
    vec3 viewDir = normalize(camera_position - v_fragPos);
    
    // Ambient lighting
    vec3 ambient_light = ambient * light_color;
    
    // Diffuse lighting
    float diff = max(dot(norm, lightDir), 0.0);
    vec3 diffuse = diff * light_color;
    
    // Specular lighting
    vec3 reflectDir = reflect(-lightDir, norm);
    float spec = pow(max(dot(viewDir, reflectDir), 0.0), shininess);
    vec3 specular = spec * light_color;
    
    // Calculate shadow
    float shadow = calculateShadow(frag_pos_light_space, norm, lightDir);
    
    // Apply shadow to diffuse and specular components
    vec3 lighting = ambient_light + (1.0 - shadow) * (diffuse + specular);
    lighting *= frag_color;
    
    // Apply texture
    vec4 tex_color = texture(u_texture, uv);
    
    // Gamma correction
    vec3 finalColor = pow(tex_color.rgb * lighting, vec3(1.0 / gamma));
    
    fragColor = vec4(finalColor, 1.0) * vec4(frag_color, 1.0);
}
