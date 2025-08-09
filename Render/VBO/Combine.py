import numpy as np

def combine(vertex, uv, normals):
    vertices = np.array(vertex, dtype='f4').reshape(-1, 3)
    normals = np.array(normals, dtype='f4').reshape(-1, 3)
    uv = np.array(uv, dtype='f4').reshape(-1, 2)
    return np.hstack([vertices, uv, normals])