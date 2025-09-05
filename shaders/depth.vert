#version 330 core

layout(location = 0) in vec3 in_vert;

uniform mat4 m_model;
uniform mat4 m_light_space;

void main() {
    gl_Position = m_light_space * m_model * vec4(in_vert, 1.0);
}