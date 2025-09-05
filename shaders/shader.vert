#version 330 core

layout(location = 0) in vec3 in_vert;
layout(location = 1) in vec2 in_uv;
layout(location = 2) in vec3 in_normal;
layout(location = 3) in vec3 in_color;

out vec3 frag_color;
out vec3 v_normal;
out vec3 v_fragPos;
out vec2 uv;
out vec4 frag_pos_light_space;

uniform mat4 m_model;
uniform mat4 m_view;
uniform mat4 m_proj;
uniform mat4 m_light_space;

void main() {
    frag_color = in_color;
    uv = in_uv;
    
    vec4 world_pos = m_model * vec4(in_vert, 1.0);
    gl_Position = m_proj * m_view * world_pos;
    
    v_fragPos = world_pos.xyz;
    v_normal = mat3(transpose(inverse(m_model))) * in_normal;
    
    // Calculate fragment position in light space for shadow mapping
    frag_pos_light_space = m_light_space * world_pos;
}