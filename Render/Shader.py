import os

class Program:
    def __init__(self, ctx, shader_folder='shaders', shader_name='shader'):
        self.ctx = ctx

        vertex_shader_path = f'{shader_folder}/{shader_name}.vert'
        fragment_shader_path = f'{shader_folder}/{shader_name}.frag'

        if not os.path.exists(vertex_shader_path):
            raise FileNotFoundError(
                f"Lỗi: Không tìm thấy shader file {vertex_shader_path}")
        if not os.path.exists(fragment_shader_path):
            raise FileNotFoundError(
                f"Lỗi: Không tìm thấy shader file {fragment_shader_path}")

        with open(vertex_shader_path, 'r', encoding='utf-8') as file:
            self.vertex_shader = file.read()

        with open(fragment_shader_path, 'r', encoding='utf-8') as file:
            self.fragment_shader = file.read()


    def get_program(self):
        program = self.ctx.program(
            vertex_shader=self.vertex_shader,
            fragment_shader=self.fragment_shader
        )
        return program

    def get_depth_program(self):
        vertex_shader_path = 'shaders/depth.vert'
        fragment_shader_path = 'shaders/depth.frag'

        if not os.path.exists(vertex_shader_path) or not os.path.exists(fragment_shader_path):
            raise FileNotFoundError('Depth shaders not found')

        with open(vertex_shader_path, 'r', encoding='utf-8') as file:
            depth_vs = file.read()
        with open(fragment_shader_path, 'r', encoding='utf-8') as file:
            depth_fs = file.read()

        depth_program = self.ctx.program(
            vertex_shader=depth_vs,
            fragment_shader=depth_fs
        )
        return depth_program
