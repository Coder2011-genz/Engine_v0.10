import moderngl as mgl


def create_depth_buffer(ctx, shadow_map_size: int):
    depth_texture = ctx.depth_texture((shadow_map_size, shadow_map_size))
    depth_texture.filter = (mgl.NEAREST, mgl.NEAREST)
    depth_texture.repeat_x = False
    depth_texture.repeat_y = False

    depth_fbo = ctx.framebuffer(depth_attachment=depth_texture)
    return depth_fbo, depth_texture