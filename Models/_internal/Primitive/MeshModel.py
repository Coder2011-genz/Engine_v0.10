import numpy as np
from Render.Material import *
from Core.Physics.Component.Rigidbody.RigidBody import Rigidbody
from Core.Scripts.Script import Script, BlankScript
from Models.BaseModel import BaseModel
from Render.Texture import Texture
from Render.VBO.AdvancedVBO import MeshVBO


default_material = Material()
default_script = BlankScript()


class MeshModel(BaseModel):
    def __init__(self, app, position=(0, 0, 0), rotation=(0, 0, 0), scale=(1, 1, 1),
                 path: str = 'assets\Models\dummy.obj', material: Material = default_material, script: Script = default_script):
        self.app = app
        self.position = glm.vec3(position)
        self.rotation = glm.vec3(rotation)
        self.scale = glm.vec3(scale)
        self.path = path
        self.material = material
        self.texture_path = material.texture_path
        self.texture = Texture(app, self.texture_path)
        self.set_active = True
        self.tag = ''
        self.name = f'MeshModel {self.position.to_tuple()}'
        self.type = 'MeshModel'
        self.id = ''
        self.vbo = MeshVBO(self.app.ctx, self.path)
        self.ibo = self.vbo
        self.vertices = self.vbo.get_vertex_data()
        self.indices = self.vbo.get_indices_data()
        self.color = material.color
        self.alpha = material.alpha
        self.colors = np.tile(self.color, len(self.vertices) * 3)
        self.rigidbody = Rigidbody(self)
        self.script = script
        self.script.obj = self
        self.script.app = self.app
        self.script.start()
        self.update = self.script.update
        super().__init__(self)

    def get_model_matrix(self):
        self.m_model = glm.translate(glm.mat4(), self.position)
        self.m_model = glm.rotate(self.m_model, glm.radians(
            self.rotation.x), glm.vec3(1, 0, 0))
        self.m_model = glm.rotate(self.m_model, glm.radians(
            self.rotation.y), glm.vec3(0, 1, 0))
        self.m_model = glm.rotate(self.m_model, glm.radians(
            self.rotation.z), glm.vec3(0, 0, 1))
        self.m_model = glm.scale(self.m_model, self.scale)
