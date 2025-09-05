import numpy as np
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

        # depth pass VAO will be created lazily
        self._depth_vao = None

    def render(self):
        self.object.get_model_matrix()
        # self.rigidbody.update(self.app.delta_time) # fix
        self.prog['m_model'].write(self.m_model)
        self.prog['m_view'].write(self.camera.m_view)
        self.prog['m_proj'].write(self.camera.m_proj)
        # Pass light space matrix for shadow mapping
        if 'm_light_space' in self.prog:
            self.prog['m_light_space'].write(self.app.light_space)
        self.prog['light_position'].write(self.light.position)
        self.prog['light_color'].write(self.light.color)
        self.prog['camera_position'].write(self.camera.position)
        self.prog['ambient'] = self.light.ambient
        self.prog['shininess'] = self.light.shininess
        self.prog['gamma'] = self.light.gamma
        self.prog['u_texture'] = 0
        # bind primary texture and shadow map
        self.texture.use(location=0)
        if 'u_shadow_map' in self.prog:
            self.prog['u_shadow_map'] = 1
            self.app.depth_texture.use(location=1)
        self.vao.render(self.render_type)
        self.update()

    # ------- Shadow Depth Pass Rendering -------
    def render_shadow(self, depth_prog):
        """Render only depth information for shadow mapping."""
        self.object.get_model_matrix()
        depth_prog['m_model'].write(self.m_model)
        # create depth VAO once (can reuse buffers with new program)
        if self._depth_vao is None or self._depth_vao.program != depth_prog:
            self._depth_vao = self.ctx.vertex_array(
                depth_prog,
                [
                    (self.vbo, self.format, *self.attribs),
                ],
                index_buffer=self.ibo
            )
        self._depth_vao.render(self.render_type)
