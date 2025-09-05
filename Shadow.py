import moderngl as mgl
import glm
import numpy as np
from Render.Shader import Program


class ShadowMapping:
    def __init__(self, ctx, shadow_map_size=2048):
        self.ctx = ctx
        self.shadow_map_size = shadow_map_size
        
        # Create depth texture for shadow mapping
        self.depth_texture = ctx.depth_texture((shadow_map_size, shadow_map_size))
        self.depth_texture.filter = (mgl.NEAREST, mgl.NEAREST)
        self.depth_texture.repeat_x = False
        self.depth_texture.repeat_y = False
        
        # Create framebuffer for depth rendering
        self.depth_fbo = ctx.framebuffer(depth_attachment=self.depth_texture)
        
        # Load shadow depth shaders
        self.shadow_shader = Program(ctx, shader_folder='shaders', shader_name='shadow_depth')
        self.shadow_program = self.shadow_shader.get_program()
        
        # Shadow mapping parameters
        self.light_near_plane = 1.0
        self.light_far_plane = 100.0
        self.shadow_bias = 0.005
        
    def get_light_space_matrix(self, light_position, light_target=glm.vec3(0.0, 0.0, 0.0)):
        """Calculate light space transformation matrix for shadow mapping"""
        # Create orthographic projection for directional light
        ortho_size = 50.0
        light_projection = glm.ortho(-ortho_size, ortho_size, -ortho_size, ortho_size,
                                   self.light_near_plane, self.light_far_plane)
        
        # Create view matrix from light's perspective
        light_view = glm.lookAt(light_position, light_target, glm.vec3(0.0, 1.0, 0.0))
        
        # Combine projection and view matrices
        light_space_matrix = light_projection * light_view
        return light_space_matrix
    
    def begin_depth_pass(self, light_position):
        """Begin shadow map depth pass rendering"""
        # Switch to shadow map framebuffer
        self.depth_fbo.use()
        self.ctx.viewport = (0, 0, self.shadow_map_size, self.shadow_map_size)
        self.ctx.clear()
        
        # Calculate light space matrix
        self.light_space_matrix = self.get_light_space_matrix(light_position)
        
        # Set up depth shader
        self.shadow_program.use()
        self.shadow_program['m_light_space'].write(self.light_space_matrix.to_bytes())
        
        return self.shadow_program
    
    def end_depth_pass(self, original_viewport):
        """End shadow map depth pass and restore original framebuffer"""
        # Restore original framebuffer and viewport
        self.ctx.screen.use()
        self.ctx.viewport = original_viewport
    
    def bind_shadow_map(self, texture_unit=1):
        """Bind shadow map texture for sampling in main rendering pass"""
        self.depth_texture.use(texture_unit)
        return texture_unit
    
    def get_light_space_matrix_bytes(self):
        """Get light space matrix as bytes for shader uniform"""
        return self.light_space_matrix.to_bytes()
    
    def set_shadow_uniforms(self, program):
        """Set shadow-related uniforms for main rendering shader"""
        try:
            program['shadow_map'] = self.bind_shadow_map(1)
            program['m_light_space'] = self.get_light_space_matrix_bytes()
            program['shadow_bias'] = self.shadow_bias
        except KeyError as e:
            # Handle case where shader doesn't have shadow uniforms
            pass


def create_depth_buffer(ctx, shadow_map_size: float):
    """Legacy function - kept for backwards compatibility"""
    depth_texture = ctx.depth_texture((shadow_map_size, shadow_map_size))
    depth_texture.filter = (mgl.NEAREST, mgl.NEAREST)
    depth_texture.repeat_x = False
    depth_texture.repeat_y = False

    depth_fbo = ctx.framebuffer(depth_attachment=depth_texture)
    return depth_fbo