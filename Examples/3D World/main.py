import pygame as pg
import moderngl as mgl
import sys
from model import *
from camera import Camera
from light import Light
from mesh import Mesh
from scene import Scene
from scene_renderer import SceneRenderer


class GraphicsEngine:

    """
    Summary:
    designed to serve as the core component for setting up and managing a graphics engine 
    using the Pygame and ModernGL libraries. Its primary responsibilities include initializing 
    various modules, creating an OpenGL context, managing window settings, handling input events 
    (such as quitting the application), tracking time, and orchestrating the rendering pipeline. 
    The class encapsulates functionalities related to light, camera, mesh, scene, and renderer.

    Key functionalities of the GraphicsEngine class:

        * Initialization: Initializes Pygame modules, sets up window size and OpenGL attributes, 
          creates an OpenGL context, and configures mouse settings.

        * Tracking Time: Utilizes Pygame's clock to keep track of the current time and calculate 
          the time elapsed between frames.

        * Resource Management: Manages resources related to light, camera, mesh, scene, and renderer, 
          ensuring proper initialization and destruction.

        * Event Handling: Implements event handling to detect quit events, allowing for a clean shutdown 
          of the application.

        * Rendering: Clears the framebuffer, updates the camera, and renders the scene using the specified 
          renderer.

        * Main Loop: Runs the main loop of the graphics engine, continuously updating the time, checking 
          for events, updating the camera, rendering the scene, and maintaining a consistent frame rate.
    """

    def __init__(self, win_size=(1600, 900)):

        pg.init()

        self.WIN_SIZE = win_size

        pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION, 4)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION, 5)
        pg.display.gl_set_attribute(
            pg.GL_CONTEXT_PROFILE_MASK, pg.GL_CONTEXT_PROFILE_CORE)

        self.screen = pg.display.set_mode(
            self.WIN_SIZE, flags=pg.OPENGL | pg.DOUBLEBUF)

        pg.event.set_grab(True)
        pg.mouse.set_visible(False)

        self.ctx = mgl.create_context()

        self.ctx.enable(flags=mgl.DEPTH_TEST | mgl.CULL_FACE)

        self.clock = pg.time.Clock()
        self.time = 0
        self.delta_time = 0

        self.light = Light()

        self.camera = Camera(self)

        self.mesh = Mesh(self)

        self.scene = Scene(self)

        self.scene_renderer = SceneRenderer(self)

    def check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                self.mesh.destroy()
                self.scene_renderer.destroy()
                pg.quit()
                sys.exit()

    def render(self):

        self.ctx.clear(color=(0.08, 0.16, 0.18))

        self.scene_renderer.render()

        pg.display.flip()

    def get_time(self):
        self.time = pg.time.get_ticks() * 0.001

    def run(self):
        while True:
            self.get_time()
            self.check_events()
            self.camera.update()
            self.render()
            self.delta_time = self.clock.tick()


if __name__ == '__main__':

    app = GraphicsEngine((1600, 900))
    app.run()
