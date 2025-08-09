import glfw
import glm
from Core.Config.Setting import *

speed = SPEED
sensitivity = SENSITIVITY


class FollowCamera:
    def __init__(self, position=(0, 3, 5), up=(0, 1, 0), rotation=(0, -90, 0), target=(0, 0, 0)):
        self.position = glm.vec3(position)
        self.rotation = glm.vec3(rotation)
        self.target = glm.vec3(target)
        self.up = glm.vec3(up)
        self.name = "FollowCamera"
        self.type = "Camera"
        self.fov = H_FOV
        self.aspect_ratio = ASPECT_RATIO
        self.near = NEAR
        self.far = FAR

        self.update_projection_matrix()
        self.update_view_matrix()

    def update_view_matrix(self):
        self.update_front()
        self.m_view = glm.lookAt(
            self.position, self.target, self.up)

    def update_projection_matrix(self):
        self.m_proj = glm.perspective(glm.radians(
            self.fov), self.aspect_ratio, self.near, self.far)

    def update(self):
        self.update_view_matrix()
        self.update_projection_matrix()

    def process_keyboard(self, direction, delta_time):
        velocity = speed * delta_time

        self.update_front()
        right = glm.normalize(glm.cross(self.forward, self.up))

        if direction == "FORWARD":
            self.position += self.forward * velocity
        elif direction == "BACKWARD":
            self.position -= self.forward * velocity
        elif direction == "UP":
            self.position += self.up * velocity
        elif direction == "DOWN":
            self.position -= self.up * velocity
        elif direction == "LEFT":
            self.position -= right * velocity
        elif direction == "RIGHT":
            self.position += right * velocity

    def movement(self, keyboard, delta_time):
        if keyboard.is_pressed(glfw.KEY_W):
            self.process_keyboard('FORWARD', delta_time)
        if keyboard.is_pressed(glfw.KEY_S):
            self.process_keyboard('BACKWARD', delta_time)
        if keyboard.is_pressed(glfw.KEY_A):
            self.process_keyboard('LEFT', delta_time)
        if keyboard.is_pressed(glfw.KEY_D):
            self.process_keyboard('RIGHT', delta_time)
        if keyboard.is_pressed(glfw.KEY_E):
            self.process_keyboard('UP', delta_time)
        if keyboard.is_pressed(glfw.KEY_Q):
            self.process_keyboard('DOWN', delta_time)

    def mouse_movement(self, x_offset, y_offset):
        x_offset *= sensitivity
        y_offset *= sensitivity

        self.rotation.y += x_offset
        self.rotation.x += y_offset
        self.rotation.x = glm.clamp(self.rotation.x, -89.9, 89.9)
        self.update_front()

    def update_front(self):
        self.forward = glm.normalize(
            glm.vec3(
                glm.cos(glm.radians(self.rotation.y)) *
                glm.cos(glm.radians(self.rotation.x)),
                glm.sin(glm.radians(self.rotation.x)),
                glm.sin(glm.radians(self.rotation.y)) *
                glm.cos(glm.radians(self.rotation.x))
            )
        )
