
class BaseVBO:
    def __init__(self, ctx):
        self.ctx = ctx
        self.vbo = self.get_vbo()
        self.ibo = self.get_ibo()
        self.format: str = None
        self.attribs: list = None

    def get_vertex_data(self): ...
    def get_indices_data(self): ...

    def get_vbo(self):
        vertex_data = self.get_vertex_data()
        vbo = self.ctx.buffer(vertex_data)
        return vbo

    def get_ibo(self):
        indices_data = self.get_indices_data()
        ibo = self.ctx.buffer(indices_data)
        return ibo

    def destroy(self):
        self.vbo.release()
        self.ibo.release()
