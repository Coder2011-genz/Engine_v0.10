import moderngl as mgl
import glm


def compute_directional_light_matrices(light_pos: glm.vec3, center: glm.vec3, ortho_size: float = 30.0, near_plane: float = 0.1, far_plane: float = 150.0):
    light_dir = glm.normalize(light_pos - center)
    up = glm.vec3(0.0, 1.0, 0.0)
    view = glm.lookAt(light_pos, center, up)
    proj = glm.ortho(-ortho_size, ortho_size, -ortho_size, ortho_size, near_plane, far_plane)
    return view, proj, proj * view


def create_depth_buffer(ctx, shadow_map_size: int):
    depth_texture = ctx.depth_texture((shadow_map_size, shadow_map_size))
    depth_texture.filter = (mgl.NEAREST, mgl.NEAREST)
    depth_texture.repeat_x = False
    depth_texture.repeat_y = False
    depth_texture.compare_func = '<='

    depth_fbo = ctx.framebuffer(depth_attachment=depth_texture)
    return depth_fbo, depth_texture