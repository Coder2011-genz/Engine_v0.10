import numpy as np
from Mesh import mesh_loader
from Render.VBO.Combine import combine


class BaseVBO:
    def __init__(self, ctx):
        self.ctx = ctx
        self.vbo = None
        self.ibo = None
        self.format = None
        self.attribs = None
        self.initialize()

    def initialize(self):
        self.vbo = self.get_vbo()
        self.ibo = self.get_ibo()

    def get_vertex_data(self): ...
    def get_indices_data(self): ...

    def get_vbo(self):
        vertex_data = self.get_vertex_data()
        return self.ctx.buffer(vertex_data)

    def get_ibo(self):
        indices_data = self.get_indices_data()
        return self.ctx.buffer(indices_data)

    def destroy(self):
        self.vbo.release()
        self.ibo.release()


class MeshVBO(BaseVBO):
    def __init__(self, ctx, path: str):
        self.path = path
        self.vertices = None
        self.indices = None
        super().__init__(ctx)

        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    def initialize(self):
        self.vertices, self.indices = mesh_loader.load_obj(self.path)
        super().initialize()

    def get_vertex_data(self):
        vertex_coords = np.array(
            [coord for v in self.vertices for coord in (v.x, v.y, v.z)], dtype='f4')
        uv_coords = np.array(
            [coord for v in self.vertices for coord in (v.u, v.v)], dtype='f4')
        normals = np.array(
            [coord for v in self.vertices for coord in (v.nx, v.ny, v.nz)], dtype='f4')

        return combine(vertex_coords, uv_coords, normals)

    def get_indices_data(self):
        return np.array(self.indices, dtype='i4')

