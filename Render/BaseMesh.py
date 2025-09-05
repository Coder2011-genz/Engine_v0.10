import numpy as np
from Core.Config.Setting import *


class BaseMesh:
    def __init__(self, object):
        self.object = object
        self.app = object.app
        self.light = self.app.light
        self.ctx = self.app.ctx
        self.prog = self.app.prog
        self.depth_prog = getattr(self.app, 'depth_prog', None)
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

        # Depth-only VAO (position only)
        if self.depth_prog is not None:
            self.depth_vao = self.ctx.vertex_array(
                self.depth_prog,
                [
                    (self.vbo, '3f 2x4 3x4', 'in_vert'),
                ],
                index_buffer=self.ibo
            )
        else:
            self.depth_vao = None

    def render(self):
        self.object.get_model_matrix()
        # self.rigidbody.update(self.app.delta_time) # fix
        self.prog['m_model'].write(self.m_model)
        self.prog['m_view'].write(self.camera.m_view)
        self.prog['m_proj'].write(self.camera.m_proj)
        # pass light space matrix for shadowing
        if hasattr(self.app.scene, 'light_space_matrix'):
            self.prog['light_space_matrix'].write(self.app.scene.light_space_matrix)
        self.prog['light_position'].write(self.light.position)
        self.prog['light_color'].write(self.light.color)
        self.prog['camera_position'].write(self.camera.position)
        self.prog['ambient'] = self.light.ambient
        self.prog['shininess'] = self.light.shininess
        self.prog['gamma'] = self.light.gamma
        self.prog['u_texture'] = 0
        # bind shadow map
        if hasattr(self.app, 'shadow_depth_tex'):
            self.prog['shadow_map'] = 1
            self.app.shadow_depth_tex.use(location=1)
        self.texture.use(location=0)
        self.vao.render(self.render_type)
        self.update()
