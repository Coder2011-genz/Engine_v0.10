import numpy as np
from Core.Config.Setting import *


class BaseMesh:
    def __init__(self, object):
        self.object = object
        self.app = object.app
        self.light = self.app.light
        self.ctx = self.app.ctx
        self.prog = self.app.prog
        self.shadow_prog = getattr(self.app, 'shadow_prog', None)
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

        if self.shadow_prog is not None:
            self.shadow_vao = self.ctx.vertex_array(
                self.shadow_prog,
                [
                    (self.vbo, self.format, *self.attribs),
                ],
                index_buffer=self.ibo
            )

    def render(self):
        self.object.get_model_matrix()
        # self.rigidbody.update(self.app.delta_time) # fix
        self.prog['m_model'].write(self.m_model)
        self.prog['m_view'].write(self.camera.m_view)
        self.prog['m_proj'].write(self.camera.m_proj)
        self.prog['light_position'].write(self.light.position)
        self.prog['light_color'].write(self.light.color)
        self.prog['camera_position'].write(self.camera.position)
        self.prog['ambient'] = self.light.ambient
        self.prog['shininess'] = self.light.shininess
        self.prog['gamma'] = self.light.gamma
        # Shadow uniforms
        if hasattr(self.app, 'light_view_proj'):
            self.prog['u_light_view_proj'].write(self.app.light_view_proj)
        if hasattr(self.app, 'shadow_map'):
            self.prog['u_shadow_map'] = 1
            self.app.shadow_map.use(location=1)
        self.prog['u_texture'] = 0
        self.texture.use(location=0)
        self.vao.render(self.render_type)
        self.update()

    def render_depth(self):
        if self.shadow_prog is None:
            return
        self.object.get_model_matrix()
        self.shadow_prog['m_model'].write(self.m_model)
        self.shadow_prog['u_light_view_proj'].write(self.app.light_view_proj)
        self.shadow_vao.render(self.render_type)
