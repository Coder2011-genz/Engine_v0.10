import numpy as np


def calculate_normal(p1, p2, p3, normalize=True):
    p1, p2, p3 = np.array(p1), np.array(p2), np.array(p3)

    u = p2 - p1
    v = p3 - p1

    normal = np.cross(u, v)

    if normalize:
        norm = np.linalg.norm(normal)
        if norm != 0:
            normal = normal / norm

    return normal


p1 = [3, 0, -1]
p2 = [1, 2, 0]
p3 = [0, 1, 1]

normal = calculate_normal(p1, p2, p3, True)
print("Normal vector:", normal)
