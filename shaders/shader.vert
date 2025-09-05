#version 330 core

layout(location = 0) in vec3 in_vert;
layout(location = 1) in vec2 in_uv;
layout(location = 2) in vec3 in_normal;
layout(location = 3) in vec3 in_color;


out vec3 frag_color;
out vec3 v_normal;
out vec3 v_fragPos;
out vec2 uv;
out vec4 shadowCoord;

uniform mat4 m_model;
uniform mat4 m_view;
uniform mat4 m_proj;
uniform mat4 m_light_view;
uniform mat4 m_light_proj;

void main() {
    frag_color = in_color;
    uv = in_uv;
    gl_Position = m_proj * m_view * m_model * vec4(in_vert, 1.0);
    v_fragPos = vec3(m_model * vec4(in_vert, 1.0));
    v_normal = mat3(transpose(inverse(m_model))) * in_normal;

    // shadow coordinates (light space -> biased to [0,1])
    mat4 bias = mat4(
        0.5, 0.0, 0.0, 0.0,
        0.0, 0.5, 0.0, 0.0,
        0.0, 0.0, 0.5, 0.0,
        0.5, 0.5, 0.5, 1.0
    );
    vec4 light_clip = m_light_proj * m_light_view * m_model * vec4(in_vert, 1.0);
    shadowCoord = bias * light_clip;
    shadowCoord.z -= 0.0005; // depth bias to reduce acne
}