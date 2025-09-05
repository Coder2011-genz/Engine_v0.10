#version 330 core

layout(location = 0) in vec3 in_vert;
layout(location = 1) in vec2 in_uv;
layout(location = 2) in vec3 in_normal;

uniform mat4 m_model;
uniform mat4 u_light_view_proj;

void main() {
    gl_Position = u_light_view_proj * m_model * vec4(in_vert, 1.0);
}

