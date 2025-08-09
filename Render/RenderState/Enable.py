import glfw


def anti_alaiasing(is_enable: bool = False):
    """
    Enable anti-aliasing in the context.
    """
    if is_enable:
        glfw.window_hint(glfw.SAMPLES, 4)
    
def set_opengl_version(major: int, minor: int):
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, major)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, minor)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    glfw.window_hint(glfw.DEPTH_BITS, 24)
    glfw.window_hint(glfw.RESIZABLE, glfw.FALSE)

        