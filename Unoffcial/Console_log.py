import imgui
from imgui.integrations.glfw import GlfwRenderer
import glfw
import moderngl as mgl


class ConsoleLog:
    def __init__(self, width=1280, height=720, title="ImGui Console Log"):
        self.width = width
        self.height = height
        self.title = title
        self.messages = []
        self.window = None
        self.impl = None
        self._setup()

    def _setup(self):
        if not glfw.init():
            raise RuntimeError("Could not initialize GLFW")

        self.window = glfw.create_window(self.width, self.height, self.title, None, None)
        if not self.window:
            glfw.terminate()
            raise RuntimeError("Could not create GLFW window")

        glfw.make_context_current(self.window)

        imgui.create_context()
        self.ctx = mgl.create_context()
        self.impl = GlfwRenderer(self.window)

    def render(self):
        while not glfw.window_should_close(self.window):
            glfw.poll_events()
            self.ctx.clear()
            self.impl.process_inputs()

            imgui.new_frame()

            self.render_console()

            imgui.render()
            self.impl.render(imgui.get_draw_data())
            glfw.swap_buffers(self.window)

        self.shutdown()

    def render_console(self):
        imgui.begin("Console Log")

        if imgui.button("Clear"):
            self.messages.clear()

        imgui.separator()

        for msg in self.messages:
            imgui.text(msg)

        imgui.end()

    def add_log(self, message):
        self.messages.append(message)

    def shutdown(self):
        self.impl.shutdown()
        glfw.terminate()


if __name__ == "__main__":
    app = ConsoleLog()
    app.run()
