import numpy as np
import glm
from Core.Config.Setting import *


class BaseMesh:
    def __init__(self, object):
        self.object = object
        self.app = object.app
        self.light = self.app.light
        self.ctx = self.app.ctx
        self.prog = self.app.prog
        self.camera = self.app.camera
        self.texture = object.texture
        # self.rigidbody = object.rigidbody
        self.update = object.update
        self.render_type = object.render_type

        self.format = object.vbo.format
        self.attribs = object.vbo.attribs
        self.vbo = object.vbo.get_vbo()
        self.ibo = object.ibo.get_ibo()
        self.color_buffer = self.ctx.buffer(
            np.array(object.colors, dtype='f4'))

        self.vao = self.ctx.vertex_array(
            self.prog,
            [
                (self.vbo, self.format, *self.attribs),
                (self.color_buffer, '3f', 'in_color'),
            ],
            index_buffer=self.ibo
        )
        # Shadow-only VAO (position only)
        self.shadow_vao = self.ctx.vertex_array(
            self.app.shadow_program,
            [
                (self.vbo, self.format, *self.attribs)
            ],
            index_buffer=self.ibo,
            skip_errors=True
        )

    def render(self):
        self.object.get_model_matrix()
        # self.rigidbody.update(self.app.delta_time) # fix
        self.prog['m_model'].write(self.m_model)
        self.prog['m_view'].write(self.camera.m_view)
        self.prog['m_proj'].write(self.camera.m_proj)
        # light matrices for shadowing
        light_view, light_proj = self.app.get_light_matrices()
        self.prog['m_light_view'].write(light_view)
        self.prog['m_light_proj'].write(light_proj)
        self.prog['light_position'].write(self.light.position)
        self.prog['light_color'].write(self.light.color)
        self.prog['camera_position'].write(self.camera.position)
        self.prog['ambient'] = self.light.ambient
        self.prog['shininess'] = self.light.shininess
        self.prog['gamma'] = self.light.gamma
        # textures
        self.prog['u_texture'] = 0
        # bind shadow map
        if 'shadowMap' in self.prog:
            self.prog['shadowMap'] = 1
            self.app.shadow_depth.use(location=1)
            if 'shadow_resolution' in self.prog:
                from Core.Config.Setting import SHADOW_MAP_SIZE
                self.prog['shadow_resolution'].write(glm.vec2(SHADOW_MAP_SIZE, SHADOW_MAP_SIZE))
        self.texture.use(location=0)
        self.vao.render(self.render_type)
        self.update()

    def render_shadow(self, shadow_program):
        self.object.get_model_matrix()
        shadow_program['m_model'].write(self.m_model)
        # matrices are set per-pass in engine
        self.shadow_vao.render(self.render_type)
