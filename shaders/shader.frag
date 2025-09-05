#version 330 core

out vec4 fragColor;

in vec2 uv;
in vec3 v_normal;
in vec3 v_fragPos;
in vec3 frag_color;
in vec4 shadowCoord;

uniform sampler2D u_texture;
uniform vec3 light_position;
uniform vec3 light_color;
uniform vec3 camera_position;
uniform float ambient;
uniform float shininess;
uniform float gamma;
uniform sampler2DShadow shadowMap;
uniform vec2 shadow_resolution;

float shadow_lookup(float ox, float oy) {
    vec2 pixelOffset = 1.0 / shadow_resolution;
    return textureProj(shadowMap, shadowCoord + vec4(ox * pixelOffset.x * shadowCoord.w,
                                                    oy * pixelOffset.y * shadowCoord.w,
                                                    0.0, 0.0));
}

float getSoftShadowX16() {
    float shadow = 0.0;
    float swidth = 1.0;
    float endp = swidth * 1.5;
    for (float y = -endp; y <= endp; y += swidth) {
        for (float x = -endp; x <= endp; x += swidth) {
            shadow += shadow_lookup(x, y);
        }
    }
    return shadow / 16.0;
}

void main() {
    vec3 norm = normalize(v_normal);
    vec3 lightDir = normalize(light_position - v_fragPos);
    vec3 viewDir = normalize(camera_position - v_fragPos);
    float diff = max(dot(norm, lightDir), 0.0);
    vec3 ambient = ambient * light_color;
    vec3 diffuse = diff * light_color;
    vec3 reflectDir = reflect(-lightDir, norm);
    float spec = pow(max(dot(viewDir, reflectDir), 0.0), shininess);
    vec3 specular = spec * light_color;
    float shadow_factor = getSoftShadowX16();
    vec3 lighting = (ambient + (diffuse + specular) * shadow_factor) * frag_color;
    vec4 tex_color = texture(u_texture, uv);
    vec3 finalColor = pow(tex_color.rgb * lighting, vec3(1 / gamma));
    fragColor = vec4(finalColor, 1.0) * vec4(frag_color, 1.0);
}
