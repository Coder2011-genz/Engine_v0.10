import glm


class OBB:
    def __init__(self, center, rotation=glm.vec3(0, 0, 0),
                 half_extents=glm.vec3(1, 1, 1), scale=glm.vec3(1, 1, 1)):
        self.center = center
        self.rotation = rotation
        self.half_extents = half_extents
        self.scale = scale

    @property
    def corners(self):

        scaled = self.half_extents * self.scale

        rot = glm.radians(self.rotation)
        rot_matrix = (
            glm.rotate(glm.mat4(1.0), rot.x, glm.vec3(1, 0, 0)) @
            glm.rotate(glm.mat4(1.0), rot.y, glm.vec3(0, 1, 0)) @
            glm.rotate(glm.mat4(1.0), rot.z, glm.vec3(0, 0, 1))
        )

        corners = []
        for x in [-1, 1]:
            for y in [-1, 1]:
                for z in [-1, 1]:
                    local = glm.vec3(x * scaled.x, y * scaled.y, z * scaled.z)
                    world = glm.vec3(rot_matrix * glm.vec4(local, 1.0))
                    corners.append(self.center + world)
        return corners

    def get_axes(self):
        rot = glm.radians(self.rotation)
        rot_matrix = (
            glm.rotate(glm.mat4(1.0), rot.x, glm.vec3(1, 0, 0)) @
            glm.rotate(glm.mat4(1.0), rot.y, glm.vec3(0, 1, 0)) @
            glm.rotate(glm.mat4(1.0), rot.z, glm.vec3(0, 0, 1))
        )

        x_axis = glm.vec3(rot_matrix * glm.vec4(1, 0, 0, 0)) * \
            self.half_extents.x * self.scale.x
        y_axis = glm.vec3(rot_matrix * glm.vec4(0, 1, 0, 0)) * \
            self.half_extents.y * self.scale.y
        z_axis = glm.vec3(rot_matrix * glm.vec4(0, 0, 1, 0)) * \
            self.half_extents.z * self.scale.z

        return [x_axis, y_axis, z_axis]

    @staticmethod
    def is_separating_axis(axis, corners1, corners2):
        if glm.length(axis) < 1e-6:
            return False

        axis = glm.normalize(axis)

        proj1 = [glm.dot(c, axis) for c in corners1]
        proj2 = [glm.dot(c, axis) for c in corners2]

        min1, max1 = min(proj1), max(proj1)
        min2, max2 = min(proj2), max(proj2)

        return max1 < min2 or max2 < min1

    @staticmethod
    def check_collision(obb1, obb2):
        axes1 = obb1.get_axes()
        axes2 = obb2.get_axes()

        corners1 = obb1.corners
        corners2 = obb2.corners

        axes = axes1 + axes2
        for a in axes1:
            for b in axes2:
                cross = glm.cross(a, b)
                if glm.length(cross) > 1e-6:
                    axes.append(glm.normalize(cross))

        for axis in axes:
            if OBB.is_separating_axis(axis, corners1, corners2):
                return False

        return True


'''
if __name__ == "__main__":
    obb1 = OBB(center=glm.vec3(0, 0, 0), rotation=glm.vec3(0, 0, 0))
    obb2 = OBB(center=glm.vec3(0.5, 0.5, 0.5), rotation=glm.vec3(45, 45, 45))

    collision = OBB.check_collision(obb1, obb2)
    print("Collision:", collision)
'''
