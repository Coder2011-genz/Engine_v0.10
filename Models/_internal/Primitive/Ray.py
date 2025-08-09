import numpy as np
import moderngl as mgl
from Render.Material import *
from Core.Scripts.Script import Script, BlankScript
from Models.BaseModel import BaseModel
from Render.Texture import Texture
from Render.VBO.VBO import VBO


default_material = Material()
default_script = BlankScript()


class Ray(BaseModel):
    def __init__(self, app, origin=(0, 0, 0), direction=(0, 0, 0), scale=(1, 1, 1),
                 material: Material = default_material, script: Script = default_script):
        self.app = app
        self.origin = glm.vec3(origin)
        self.direction = glm.vec3(direction)
        self.scale = glm.vec3(scale)
        self.material = material
        self.texture_path = material.texture_path
        self.texture = Texture(app, material.texture_path)
        self.set_active = True
        self.tag = ''
        self.name = f'Ray {self.origin.to_tuple()}'
        self.type = 'Ray'
        self.id = ''
        self.vbo = VBO(self.app).vbos['ray']
        self.ibo = self.vbo
        self.vertices = self.vbo.get_vertex_data()
        self.indices = self.vbo.get_indices_data()
        self.color = material.color
        self.alpha = material.alpha
        self.colors = np.tile(self.color, len(self.vertices) // 3)
        self.render_type = mgl.LINES
        self.script = script
        self.script.obj = self
        self.script.app = self.app
        self.script.start()
        self.update = self.script.update
        super().__init__(self)

    def get_model_matrix(self):
        forward = glm.normalize(self.direction)

        up = glm.vec3(0, 1, 0)
        if abs(glm.dot(forward, up)) > 0.999:
            up = glm.vec3(0, 0, 1)

        rotation = glm.quatLookAt(forward, up)
        rot_matrix = glm.mat4_cast(rotation)

        self.m_model = glm.translate(glm.mat4(), self.origin)
        self.m_model = self.m_model * rot_matrix
        self.m_model = glm.scale(self.m_model, self.scale)
        return self.m_model
