import math
import numpy as np
from Render.VBO.BaseVBO import BaseVBO
from Render.VBO.Combine import combine
from Mesh import mesh_loader


class VBO:
    def __init__(self, app):
        self.app = app
        self.ctx = app.ctx
        self.vbos = {}
        self.vbos['cube'] = CubeVBO(self.ctx)
        self.vbos['quad'] = QuadVBO(self.ctx)
        self.vbos['sphere'] = SphereVBO(self.ctx)
        self.vbos['cylinder'] = CylinderVBO(self.ctx)
        self.vbos['ray'] = RayVBO(self.ctx)
        self.vbos['grid'] = GridVBO(self.ctx)
        # self.vbos['obj'] = ObjVBO(self.ctx)


class CubeVBO(BaseVBO):
    def __init__(self, ctx):
        super().__init__(ctx)
        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    @staticmethod
    def get_data(vertices, indices):
        data = [vertices[ind] for triangle in indices for ind in triangle]
        return np.array(data, dtype='f4')

    def get_vertex_data(self):
        vertices = np.array([
            # x     y     z     u   v      nx    ny   nz
            -0.5, -0.5, -0.5,  0.0, 0.0,  0.0,  0.0, -1.0,
            0.5, -0.5, -0.5,  1.0, 0.0,  0.0,  0.0, -1.0,
            0.5,  0.5, -0.5,  1.0, 1.0,  0.0,  0.0, -1.0,
            -0.5,  0.5, -0.5,  0.0, 1.0,  0.0,  0.0, -1.0,
            -0.5, -0.5,  0.5,  0.0, 0.0,  0.0,  0.0,  1.0,
            0.5, -0.5,  0.5,  1.0, 0.0,  0.0,  0.0,  1.0,
            0.5,  0.5,  0.5,  1.0, 1.0,  0.0,  0.0,  1.0,
            -0.5,  0.5,  0.5,  0.0, 1.0,  0.0,  0.0,  1.0,
            -0.5, -0.5, -0.5,  0.0, 0.0,  0.0, -1.0,  0.0,
            0.5, -0.5, -0.5,  1.0, 0.0,  0.0, -1.0,  0.0,
            0.5, -0.5,  0.5,  1.0, 1.0,  0.0, -1.0,  0.0,
            -0.5, -0.5,  0.5,  0.0, 1.0,  0.0, -1.0,  0.0,
            -0.5,  0.5, -0.5,  0.0, 0.0,  0.0,  1.0,  0.0,
            0.5,  0.5, -0.5,  1.0, 0.0,  0.0,  1.0,  0.0,
            0.5,  0.5,  0.5,  1.0, 1.0,  0.0,  1.0,  0.0,
            -0.5,  0.5,  0.5,  0.0, 1.0,  0.0,  1.0,  0.0,
            -0.5, -0.5, -0.5,  0.0, 0.0, -1.0,  0.0,  0.0,
            -0.5,  0.5, -0.5,  1.0, 0.0, -1.0,  0.0,  0.0,
            -0.5,  0.5,  0.5,  1.0, 1.0, -1.0,  0.0,  0.0,
            -0.5, -0.5,  0.5,  0.0, 1.0, -1.0,  0.0,  0.0,
            0.5, -0.5, -0.5,  0.0, 0.0,  1.0,  0.0,  0.0,
            0.5,  0.5, -0.5,  1.0, 0.0,  1.0,  0.0,  0.0,
            0.5,  0.5,  0.5,  1.0, 1.0,  1.0,  0.0,  0.0,
            0.5, -0.5,  0.5,  0.0, 1.0,  1.0,  0.0,  0.0,
        ], dtype='f4')

        return vertices

    def get_indices_data(self):
        indices = np.array([
            0, 2, 1,  0, 3, 2,
            4, 5, 6,  4, 6, 7,
            8, 9, 10,  8, 10, 11,
            12, 14, 13, 12, 15, 14,
            16, 18, 17, 16, 19, 18,
            20, 21, 22, 20, 22, 23,
        ], dtype='u4')
        return indices


class QuadVBO(BaseVBO):
    def __init__(self, ctx):
        super().__init__(ctx)
        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    @staticmethod
    def get_data(vertices, indices):
        data = [vertices[ind] for triangle in indices for ind in triangle]
        return np.array(data, dtype='f4')

    def get_vertex_data(self):
        vertices = np.array([
            -0.5, 0.0,  0.5, 0.0, 0.0, 0.0, 1.0, 0.0,
            0.5, 0.0,  0.5, 1.0, 0.0, 0.0, 1.0, 0.0,
            0.5, 0.0, -0.5, 1.0, 1.0, 0.0, 1.0, 0.0,
            - 0.5, 0.0, -0.5, 0.0, 1.0, 0.0, 1.0, 0.0
        ], dtype='f4')

        return vertices

    def get_indices_data(self):
        indices = np.array([
            0, 1, 2, 2, 3, 0
        ], dtype='u4')

        return indices


class SphereVBO(BaseVBO):
    def __init__(self, ctx):
        super().__init__(ctx)
        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    def get_vertex_data(self, lat_count: int = 100, lon_count: int = 100, radius: int = 1.0):
        pi = math.pi
        vertex_list = []
        normals_list = []
        uv_list = []
        for i in range(lat_count + 1):
            phi = pi * i / lat_count
            for j in range(lon_count + 1):
                theta = 2.0 * pi * j / lon_count

                x = radius * math.sin(phi) * math.cos(theta)
                y = radius * math.sin(phi) * math.sin(theta)
                z = radius * math.cos(phi)
                length = math.sqrt(x ** 2 + y ** 2 + z ** 2)

                vertex_list.append((x, y, z))
                normals_list.append((x / length, y / length, z / length))

                u = j / lon_count
                v = i / lat_count
                uv_list.append((u, v))

        return combine(vertex_list, uv_list, normals_list)

    def get_indices_data(self, lat_count: int = 100, lon_count: int = 100):
        indices_list = []
        for i in range(lat_count):
            for j in range(lon_count):
                first = i * (lon_count + 1) + j
                second = first + lon_count + 1

                if i != 0:
                    indices_list.extend([first, second, first + 1])

                if i != lat_count - 1:
                    indices_list.extend([first + 1, second, second + 1])

        return np.array(indices_list, dtype='u4')


class CylinderVBO(BaseVBO):
    def __init__(self, ctx):
        super().__init__(ctx)
        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    @staticmethod
    def get_data(vertices, indices):
        data = [vertices[ind] for triangle in indices for ind in triangle]
        return np.array(data, dtype='f4')

    def get_vertex_data(self, segments: int = 64, height=2.0, radius=1.0):
        vertex_list = []
        normal_list = []
        uv_list = []

        half_height = height / 2.0
        angle_step = 2 * math.pi / segments

        for i in range(segments + 1):
            angle = i * angle_step
            x = radius * math.cos(angle)
            z = radius * math.sin(angle)

            vertex_list.append((x, -half_height, z))
            normal = (x, 0.0, z) if radius != 0 else (0.0, 0.0, 0.0)
            normal_list.append(normal)
            uv_list.append((i / segments, 0.0))

            vertex_list.append((x, half_height, z))
            normal_list.append(normal)
            uv_list.append((i / segments, 1.0))

        vertex_list.append((0.0, -half_height, 0.0))
        normal_list.append((0.0, -1.0, 0.0))
        uv_list.append((0.5, 0.5))

        vertex_list.append((0.0, half_height, 0.0))
        normal_list.append((0.0, 1.0, 0.0))
        uv_list.append((0.5, 0.5))

        normalized_normals = [tuple(np.array(n) / np.linalg.norm(n)) if np.linalg.norm(n) != 0 else (0.0, 0.0, 0.0)
                              for n in normal_list]

        vertices = np.array(vertex_list, dtype='f4').reshape(-1, 3)
        normals = np.array(normalized_normals, dtype='f4').reshape(-1, 3)
        uv = np.array(uv_list, dtype='f4').reshape(-1, 2)
        return np.hstack([vertices, uv, normals])

    def get_indices_data(self, segments: int = 64):
        index_list = []

        for i in range(segments):
            base = i * 2
            index_list.extend([base, base + 1, base + 2])
            index_list.extend([base + 1, base + 3, base + 2])

        bottom_center_index = (segments + 1) * 2
        top_center_index = bottom_center_index + 1

        for i in range(segments):
            v0 = i * 2
            v1 = ((i + 1) % segments) * 2
            index_list.extend([bottom_center_index, v0, v1])

        for i in range(segments):
            v0 = i * 2 + 1
            v1 = ((i + 1) % segments) * 2 + 1
            index_list.extend([top_center_index, v1, v0])

        return np.array(index_list, dtype='u4')


class RayVBO(BaseVBO):
    def __init__(self, ctx):
        super().__init__(ctx)
        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    @staticmethod
    def get_data(vertices, indices):
        data = [vertices[ind] for triangle in indices for ind in triangle]
        return np.array(data, dtype='f4')

    def get_vertex_data(self):
        vertices = np.array([
            # position       # uv     # normal (optional for lines)
            0.0, 0.0, 0.0,    0.0, 0.0,   0.0, 0.0, 1.0,   # start point
            0.0, 0.0, -1.0,   1.0, 1.0,   0.0, 0.0, 1.0    # end point
        ], dtype='f4')
        return vertices

    def get_indices_data(self):
        indices = np.array([
            0, 1
        ], dtype='u4')
        return indices


class GridVBO(BaseVBO):
    def __init__(self, ctx):
        self.grid_size = 20
        self.grid_spacing = 1.0
        super().__init__(ctx)
        self.format = '3f 2f 3f'
        self.attribs = ['in_vert', 'in_uv', 'in_normal']

    @staticmethod
    def get_data(vertices, indices):
        data = [vertices[ind] for triangle in indices for ind in triangle]
        return np.array(data, dtype='f4')

    def get_vertex_data(self):
        """
        Generates the grid lines, UVs, and normals.
        Returns combined vertex attribute data.
        """
        lines = []
        indices = []

        for i in range(-self.grid_size, self.grid_size + 1):
            offset = i * self.grid_spacing
            z_min = -self.grid_size * self.grid_spacing
            z_max = self.grid_size * self.grid_spacing

            # Vertical line along Z
            lines.append([offset, 0, z_min])
            lines.append([offset, 0, z_max])
            indices.extend([len(lines) - 2, len(lines) - 1])

            # Horizontal line along X
            lines.append([z_min, 0, offset])
            lines.append([z_max, 0, offset])
            indices.extend([len(lines) - 2, len(lines) - 1])

        vertices = np.array(lines, dtype='f4')
        num_vertices = len(vertices)

        # Constant UV and normals for all grid vertices
        uv = np.zeros((num_vertices, 2), dtype='f4')
        normals = np.tile([0.0, 1.0, 0.0], (num_vertices, 1)).astype('f4')

        self.vertices = vertices
        self.indices = np.array(indices, dtype='u4')

        return combine(vertices, uv, normals)

    def get_indices_data(self):
        return np.array(self.indices, dtype='i4')