import glfw
import sys
import os
sys.path.append(os.path.dirname(__file__))
from Lighting.Directional import DirectionalLight
from Render.Camera.FreeCamera import FreeCamera
from IO.Delete_cache import *
from Render.SplashScreen import *
from Scenes.Scene import Scene
from Render.Shader import Program
from Shadow import create_depth_buffer, compute_directional_light_matrices
from Core.Input.Mouse import Mouse
from Core.Input.Keyboard import Keyboard
import moderngl as mgl
from Editor.Editor import *
from Core.Config.Setting import *
from IO.Log import *
from Render.RenderState.Enable import *
import glm


class Engine:
    def __init__(self):
        # SplashScreen().render()
        if not glfw.init():
            write_log("GLFW initialization failed!")
            raise Exception("GLFW can't be initialized!")

        write_log("GLFW initialized successfully")

        set_opengl_version(GL_MAJOR, GL_MINOR)
        anti_alaiasing(False)

        self.window = glfw.create_window(
            WIDTH, HEIGHT, 
            f"{ENGINE_NAME} {ENGINE_VER} - {PLATFORM} | OpenGL {GL_MAJOR}.{GL_MINOR}", 
            None, None)

        write_log("GLFW window created successfully")

        if not self.window:
            glfw.terminate()
            write_log("GLFW window creation failed!")
            raise Exception("GLFW window can't be created!") 

        glfw.set_window_pos(self.window, 15, 35)
        glfw.make_context_current(self.window)

        self.ctx = mgl.create_context(screenshots=True, samples=4)
        self.ctx.viewport = (300, HEIGHT - DISPLAY_HEIGHT,
                             DISPLAY_WIDTH, DISPLAY_HEIGHT)

        self.ctx.multisample = True
        self.ctx.enable(mgl.DEPTH_TEST)
        self.ctx.enable(mgl.BLEND)
        self.ctx.blend_func = mgl.SRC_ALPHA, mgl.ONE_MINUS_SRC_ALPHA
        # self.ctx.enable(mgl.CULL_FACE)
        self.ctx.gc_mode = 'auto'

        self.time = 0
        self.delta_time = 0
        self.last_time = glfw.get_time()
        self.fps = 0
        self.update_rate = 0.09
        self.accumulator = 0.0
        self.frame_count = 0
        self.fps = 0
        self.is_mouse_disabled = True

        self.gl_init()

    def gl_init(self):
        self.camera = FreeCamera()
        write_log("Camera initialized successfully")
        self.shader = Program(self.ctx)
        write_log("Shader program created successfully")
        self.prog = self.shader.get_program()
        # Shadow depth shader
        self.shadow_shader = Program(self.ctx, shader_name='shadow_depth')
        self.shadow_prog = self.shadow_shader.get_program()
        self.light = DirectionalLight()
        write_log("Directional light initialized successfully")
        # Shadow resources
        self.shadow_map_size = 2048
        self.depth_fbo, self.shadow_map = create_depth_buffer(self.ctx, self.shadow_map_size)
        self.light_view, self.light_proj, self.light_view_proj = compute_directional_light_matrices(self.light.position, glm.vec3(0.0, 0.0, 0.0))
        self.scene = Scene(self)
        write_log("Scene initialized successfully")
        self.keyboard = Keyboard(self)
        write_log("Keyboard input initialized successfully")
        self.mouse = Mouse(self)
        write_log("Handle input initialized successfully")
        self.editor = Editor(self)
        write_log("Editor initialized successfully")
        self.mouse.set_cursor_mode(glfw.CURSOR_DISABLED)

    def render(self):
        # Shadow pass
        self.depth_fbo.clear()
        self.depth_fbo.use()
        # Use viewport matching shadow map size
        self.ctx.viewport = (0, 0, self.shadow_map_size, self.shadow_map_size)
        # Render depth from light
        for obj in self.scene.objects:
            if obj.set_active:
                obj.render_depth()
        # Restore default framebuffer
        self.ctx.screen.use()
        self.ctx.viewport = (300, HEIGHT - DISPLAY_HEIGHT, DISPLAY_WIDTH, DISPLAY_HEIGHT)

        # Main pass
        self.ctx.clear(color=BG_COLOR)
        self.scene.render()
        self.editor.render()

    def update(self):
        self.camera.update()
        current_time = glfw.get_time()
        self.delta_time = current_time - self.last_time
        self.time += self.delta_time
        self.accumulator += self.delta_time
        self.frame_count += 1

        if self.accumulator >= self.update_rate:
            self.fps = self.frame_count / self.accumulator
            self.frame_count = 0
            self.accumulator = 0.0

        self.last_time = current_time
        self.scene.update()
        self.mouse.update()

    def destroy(self):
        self.ctx.release()
        self.prog.release()
        self.scene.save()
        delete_cache()

    def handle_events(self):
        if self.keyboard.is_pressed(glfw.KEY_F1):
            self.mouse.set_cursor_mode(glfw.CURSOR_DISABLED)
            self.is_mouse_disabled = True
        if self.keyboard.is_pressed(glfw.KEY_F2):
            self.mouse.set_cursor_mode(glfw.CURSOR_NORMAL)
            self.is_mouse_disabled = False

        glfw.poll_events()

        if glfw.window_should_close(self.window) or self.keyboard.is_pressed(glfw.KEY_ESCAPE):
            self.destroy()
            self.scene.save()
            write_log("GLFW terminated successfully")
            end_log()
            sys.exit()

        if self.is_mouse_disabled:
            self.camera.mouse_movement(self.mouse.xoffset, self.mouse.yoffset)
            self.camera.movement(self.keyboard, self.delta_time)

    def run(self):
        while not glfw.window_should_close(self.window):
            self.handle_events()
            self.update()
            self.render()
            glfw.swap_buffers(self.window)

        glfw.terminate()


if __name__ == '__main__':
    engine = Engine()
    engine.run()
