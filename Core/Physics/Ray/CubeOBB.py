import glm


class CubeOBB:
    def __init__(self, position, scale, rotation):
        self.position = glm.vec3(position)
        self.scale = glm.vec3(scale)
        self.rotation = glm.vec3(rotation)

    def get_model_matrix(self):
        rotation_rad = glm.radians(self.rotation)
        model_matrix = glm.mat4(1.0)
        model_matrix = glm.translate(model_matrix, self.position)
        model_matrix = glm.rotate(
            model_matrix, rotation_rad.x, glm.vec3(1, 0, 0))
        model_matrix = glm.rotate(
            model_matrix, rotation_rad.y, glm.vec3(0, 1, 0))
        model_matrix = glm.rotate(
            model_matrix, rotation_rad.z, glm.vec3(0, 0, 1))
        model_matrix = glm.scale(model_matrix, self.scale)
        return model_matrix

    def ray_intersects(self, ray_origin, ray_direction, length=float('inf')):
        model_matrix = self.get_model_matrix()
        inverse_model = glm.inverse(model_matrix)

        local_ray_origin4 = inverse_model * glm.vec4(ray_origin, 1.0)
        local_ray_origin = glm.vec3(local_ray_origin4)

        local_ray_direction4 = inverse_model * glm.vec4(ray_direction, 0.0)
        local_ray_direction = glm.normalize(glm.vec3(local_ray_direction4))

        box_min = glm.vec3(-0.5)
        box_max = glm.vec3(0.5)

        tmin = -float('inf')
        tmax = float('inf')

        for i in range(3):
            if abs(local_ray_direction[i]) < 1e-6:
                if local_ray_origin[i] < box_min[i] or local_ray_origin[i] > box_max[i]:
                    return False, None
            else:
                t1 = (box_min[i] - local_ray_origin[i]) / local_ray_direction[i]
                t2 = (box_max[i] - local_ray_origin[i]) / local_ray_direction[i]
                tmin = max(tmin, min(t1, t2))
                tmax = min(tmax, max(t1, t2))

        if tmax >= max(tmin, 0.0) and tmin <= length:

            hit_world = ray_origin + ray_direction * tmin
            return True, hit_world

        return False, None
