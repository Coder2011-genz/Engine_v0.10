import pybullet as p
import pybullet_data
import time
import glm


def glm_to_pybullet_pos(pos_glm):
    return [pos_glm.x, pos_glm.z, -pos_glm.y]


def glm_to_pybullet_euler(euler_glm):
    return [glm.radians(euler_glm.x), glm.radians(euler_glm.z), glm.radians(-euler_glm.y)]


def pybullet_to_glm_pos(pos_pb):
    return glm.vec3(pos_pb[0], pos_pb[2], -pos_pb[1])


def pybullet_to_glm_euler(euler_pb):
    return glm.vec3(glm.degrees(euler_pb[0]), glm.degrees(-euler_pb[2]), glm.degrees(euler_pb[1]))


def normalize_euler_angles(euler):
    """Chuẩn hóa góc Euler về phạm vi [-180, 180] để tránh giật giật."""
    euler.x = (euler.x + 180) % 360 - 180
    euler.y = (euler.y + 180) % 360 - 180
    euler.z = (euler.z + 180) % 360 - 180
    return euler


class CubeSimulation:
    def __init__(self, cube1_init, cube2_init):
        self.physicsClient = p.connect(p.DIRECT)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setGravity(0, 0, -9.81)
        p.loadURDF("plane.urdf")

        self.cube_size = 1
        self.mass = 1
        self.half_extents = [self.cube_size / 2] * 3

        self.cube_ids = []
        self.create_cubes(cube1_init, cube2_init)

    def create_cubes(self, cube1_init, cube2_init):
        collision_shape = p.createCollisionShape(
            p.GEOM_BOX, halfExtents=self.half_extents)

        pos1_glm, rot_euler1 = cube1_init
        pos1 = glm_to_pybullet_pos(pos1_glm)
        orn1 = p.getQuaternionFromEuler(glm_to_pybullet_euler(rot_euler1))

        pos2_glm, rot_euler2 = cube2_init
        pos2 = glm_to_pybullet_pos(pos2_glm)
        orn2 = p.getQuaternionFromEuler(glm_to_pybullet_euler(rot_euler2))

        cube1_id = p.createMultiBody(
            baseMass=self.mass,
            baseCollisionShapeIndex=collision_shape,
            baseVisualShapeIndex=-1,
            basePosition=pos1,
            baseOrientation=orn1
        )

        cube2_id = p.createMultiBody(
            baseMass=self.mass,
            baseCollisionShapeIndex=collision_shape,
            baseVisualShapeIndex=-1,
            basePosition=pos2,
            baseOrientation=orn2
        )

        p.changeDynamics(cube1_id, -1, restitution=0.3)
        p.changeDynamics(cube2_id, -1, restitution=0.3)

        self.cube_ids = [cube1_id, cube2_id]

    def step(self):
        p.stepSimulation()
        cube1_id, cube2_id = self.cube_ids

        pos1, orn1 = p.getBasePositionAndOrientation(cube1_id)
        euler1 = p.getEulerFromQuaternion(orn1)

        pos2, orn2 = p.getBasePositionAndOrientation(cube2_id)
        euler2 = p.getEulerFromQuaternion(orn2)

        pos1_glm = pybullet_to_glm_pos(pos1)
        rot1_glm = pybullet_to_glm_euler(euler1)

        pos2_glm = pybullet_to_glm_pos(pos2)
        rot2_glm = pybullet_to_glm_euler(euler2)

        # Chuẩn hóa góc quay để tránh giật giật
        rot1_glm = normalize_euler_angles(rot1_glm)
        rot2_glm = normalize_euler_angles(rot2_glm)

        return pos1_glm, rot1_glm, pos2_glm, rot2_glm

    def update(self):
        pos1, rot1, pos2, rot2 = self.step()
        return pos1, rot1, pos2, rot2
