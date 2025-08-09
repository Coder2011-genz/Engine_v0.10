
import glm
import pygame as pg


FOV = 85
NEAR = 0.1
FAR = 10000
SPEED = 0.01
SENSITIVITY = 0.1


class Camera:

    """
    responsible for handling camera movement, rotation, and generating 
    view and projection matrices. Here's a summary of its key components 
    and functionality:

        * Initialization: The constructor initializes the camera with a reference 
          to the application (app), an initial position, yaw, and pitch. It also 
          sets up initial vectors representing camera orientation.

        * View and Projection Matrices: The class maintains view and projection 
          matrices, which are calculated during initialization and updated based 
          on camera movement and rotation.P


        * Mouse Input Handling: The rotate method handles the camera's rotation 
          based on mouse movement. It adjusts yaw and pitch angles and ensures 
          that the pitch stays within reasonable bounds.

        * Camera Vectors Update: The update_camera_vectors method updates the 
          camera's orientation vectors (forward, right, up) based on the current 
          yaw and pitch angles.

        * Update Method: The update method is intended to be called in the game 
          loop. It updates the camera's position, handles user input for movement 
          and rotation, and recalculates the view matrix to reflect the updated 
          camera orientation.

        * Camera Movement: The move method processes key inputs for camera movement, 
          adjusting the camera's position based on the pressed keys.

        * View and Projection Matrix Generation: The get_view_matrix and 
          get_projection_matrix methods compute the view and projection 
          matrices, respectively, using the camera's position, orientation, 
          and specified parameters (e.g., field of view, near, and far planes).

        * Camera Movement Speed and Sensitivity: The camera movement speed (SPEED) 
          and mouse sensitivity (SENSITIVITY) are constants defined outside the class.
    """

    def __init__(self, app, position=(59, 8, -15), yaw=-180, pitch=0):

        self.app = app

        self.aspect_ratio = app.WIN_SIZE[0] / app.WIN_SIZE[1]

        self.position = glm.vec3(position)
        self.up = glm.vec3(0, 1, 0)
        self.right = glm.vec3(1, 0, 0)
        self.forward = glm.vec3(0, 0, -1)

        self.yaw = yaw
        self.pitch = pitch

        self.m_view = self.get_view_matrix()

        self.m_proj = self.get_projection_matrix()

    def rotate(self):

        rel_x, rel_y = pg.mouse.get_rel()
        self.yaw += rel_x * SENSITIVITY
        self.pitch -= rel_y * SENSITIVITY

        self.pitch = max(-89, min(89, self.pitch))

    def update_camera_vectors(self):

        yaw, pitch = glm.radians(self.yaw), glm.radians(self.pitch)

        self.forward.x = glm.cos(yaw) * glm.cos(pitch)
        self.forward.y = glm.sin(pitch)
        self.forward.z = glm.sin(yaw) * glm.cos(pitch)

        self.forward = glm.normalize(self.forward)
        self.right = glm.normalize(glm.cross(self.forward, glm.vec3(0, 1, 0)))
        self.up = glm.normalize(glm.cross(self.right, self.forward))

    def update(self):

        self.move()

        self.rotate()

        self.update_camera_vectors()

        self.m_view = self.get_view_matrix()

    def move(self):

        velocity = SPEED * self.app.delta_time

        keys = pg.key.get_pressed()

        if keys[pg.K_w]:
            self.position += self.forward * velocity

        if keys[pg.K_s]:
            self.position -= self.forward * velocity

        if keys[pg.K_a]:
            self.position -= self.right * velocity

        if keys[pg.K_d]:
            self.position += self.right * velocity

        if keys[pg.K_q]:
            self.position += self.up * velocity

        if keys[pg.K_e]:
            self.position -= self.up * velocity

    def get_view_matrix(self):
        return glm.lookAt(self.position, self.position + self.forward, self.up)

    def get_projection_matrix(self):
        return glm.perspective(glm.radians(FOV), self.aspect_ratio, NEAR, FAR)
