from Models.Model import *
from Core.Config.Setting import *
from IO import File
from physic import *
import glm
import moderngl as mgl



class Scene:
    def __init__(self, app):
        self.app = app

        self.light_obj = Sphere(self.app, position=(0.0, 1.0, 0.0), scale = (3.0, 3.0, 3.0), script=Script(
            path='Action/Light.py'), material=Material(color=(1.0, 1.0, 0.5)))
        self.light_obj.name = 'Light Object'
        self.light_obj.type = 'Light Object'

        self.cube1 = Cube(self.app, position = (0.5, 5, 0), material=Material(
            texture_path='assets/Textures/test.png'))
        self.cube2 = Cube(self.app, material=Material(
            texture_path='assets/Textures/grass_side.png'), script=Script(path='Action/Cube.py'))

        self.obj_model = MeshModel(self.app, path='assets/Models/tank.obj', material=Material(
            texture_path='C:/Users/Admin/Downloads/t-64b/textures/t64b_baseColor.png'))
        self.grid_model = Grid(self.app, material=Material(color=(0.0, 0.0, 0.0, 1.0)))
        self.sim = CubeSimulation((self.cube1.position, self.cube1.rotation), (self.cube2.position, self.cube2.rotation))
        
        self.objects = [self.cube1, self.cube2]
        self.default_objects = [self.app.light,
                                self.app.camera]
        # self.add_models(File.Load(self.app, save_path).load()) fix
        self.num_obj = len(self.objects)

        # Shadow mapping matrices
        self.light_space_matrix = glm.mat4()

    def render_depth(self):
        light_pos = self.app.light.position
        target = glm.vec3(0.0, 0.0, 0.0)
        up = glm.vec3(0.0, 1.0, 0.0)
        light_view = glm.lookAt(light_pos, target, up)
        # Orthographic projection for directional light
        ortho_size = 50.0
        near_plane = 0.1
        far_plane = 200.0
        light_proj = glm.ortho(-ortho_size, ortho_size, -ortho_size, ortho_size, near_plane, far_plane)
        self.light_space_matrix = light_proj * light_view

        fbo = self.app.shadow_fbo
        fbo.use()
        fbo.clear(depth=1.0)
        ctx = self.app.ctx
        ctx.enable(mgl.DEPTH_TEST)

        depth_prog = self.app.depth_prog
        depth_prog['light_space_matrix'].write(self.light_space_matrix)
        for obj in self.objects:
            if obj.set_active:
                obj.get_model_matrix()
                depth_prog['m_model'].write(obj.m_model)
                obj.depth_vao.render(obj.render_type)
        # Restore default framebuffer is done by engine before main pass

    def clear(self):
        self.objects.clear()

    def add(self, model):
        self.objects.append(model)

    def add_models(self, models: list):
        self.objects.extend(models)

    def remove(self, model):
        self.objects.remove(model)

    def remove(self, models: list):
        self.objects = [obj for obj in self.objects if obj not in models]

    def render(self):
        # 1) Depth pass
        self.render_depth()

        # 2) Main pass
        self.app.ctx.screen.use()
        for obj in self.objects:
            self.light_obj.render()
            if obj.set_active:
                obj.render()

    def save(self): ...
    # File.Save(self.objects, save_path).save()

    def update(self):
        data = self.sim.update()
        pos1, rot1, pos2, rot2 = data
        self.cube1.position = pos1
        self.cube1.rotation = rot1
        self.cube2.position = pos2
        self.cube2.rotation = rot2
