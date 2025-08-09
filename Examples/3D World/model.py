import moderngl as mgl
import numpy as np
import glm

"""
PARENT OBJECTS
"""


class BaseModel:

    """
    serves as a foundation for representing 
    3D objects in the graphics application. 
    Below is a summary of its key functionalities:

        * Constructor: The constructor initializes an 
        object in the 3D scene. It takes parameters 
        such as the application (app), Vertex Array 
        Object (VAO) name (vao_name), texture ID (tex_id), 
        initial position (pos), rotation angles (rot), 
        and scale (scale). It stores references to the 
        application, initializes the object's transformation 
        properties, calculates the initial model matrix, 
        and sets up texture and VAO information.

        * Update Method: The update method is a placeholder 
        that should be implemented in derived classes. It 
        is intended to update the object's state, and it 
        is called within the game loop.

        * Get Model Matrix Method: The get_model_matrix 
        method calculates and returns the model matrix 
        for the object based on its position, rotation, 
        and scale. It uses the glm library for matrix 
        transformations.

        * Render Method: The render method updates the object's 
        state by calling the update method and then renders the 
        object using its associated VAO.
    """

    def __init__(self, app, vao_name, tex_id, pos=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
        self.app = app

        self.pos = pos
        self.rot = glm.vec3([glm.radians(a) for a in rot])
        self.scale = scale

        self.m_model = self.get_model_matrix()

        self.tex_id = tex_id
        self.vao_name = vao_name
        self.vao = app.mesh.vao.vaos[vao_name]

        self.program = self.vao.program

        self.camera = self.app.camera

    def update(self): ...

    def get_model_matrix(self):

        m_model = glm.mat4()

        m_model = glm.translate(m_model, self.pos)

        m_model = glm.rotate(m_model, self.rot.z, glm.vec3(0, 0, 1))
        m_model = glm.rotate(m_model, self.rot.y, glm.vec3(0, 1, 0))
        m_model = glm.rotate(m_model, self.rot.x, glm.vec3(1, 0, 0))

        m_model = glm.scale(m_model, self.scale)

        return m_model

    def render(self):

        self.update()

        self.vao.render()


class ExtendedBaseModel(BaseModel):

    def __init__(self, app, vao_name, tex_id, pos, rot, scale):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)

        self.on_init()

    def update(self):

        self.texture.use(location=0)
        self.program['camPos'].write(self.camera.position)
        self.program['m_view'].write(self.camera.m_view)
        self.program['m_model'].write(self.m_model)

    def update_shadow(self):
        self.shadow_program['m_model'].write(self.m_model)

    def render_shadow(self):

        self.update_shadow()
        self.shadow_vao.render()

    def on_init(self):

        self.program['m_view_light'].write(self.app.light.m_view_light)

        self.program['u_resolution'].write(glm.vec2(self.app.WIN_SIZE))
        self.depth_texture = self.app.mesh.texture.textures['depth_texture']
        self.program['shadowMap'] = 1
        self.depth_texture.use(location=1)

        self.shadow_vao = self.app.mesh.vao.vaos['shadow_' + self.vao_name]
        self.shadow_program = self.shadow_vao.program
        self.shadow_program['m_proj'].write(self.camera.m_proj)
        self.shadow_program['m_view_light'].write(self.app.light.m_view_light)
        self.shadow_program['m_model'].write(self.m_model)

        self.texture = self.app.mesh.texture.textures[self.tex_id]
        self.program['u_texture_0'] = 0
        self.texture.use(location=0)
        self.program['m_proj'].write(self.camera.m_proj)
        self.program['m_view'].write(self.camera.m_view)
        self.program['m_model'].write(self.m_model)

        self.program['light.position'].write(self.app.light.position)
        self.program['light.Ia'].write(self.app.light.Ia)
        self.program['light.Id'].write(self.app.light.Id)
        self.program['light.Is'].write(self.app.light.Is)


"""
OBJECTS THAT CAN BE SPAWNED
"""


class Plane(ExtendedBaseModel):

    def __init__(self, app, vao_name='plane', tex_id='plane',
                 pos=(0, 0, 0), rot=(-90, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Plane_Grass(ExtendedBaseModel):

    def __init__(self, app, vao_name='plane_grass', tex_id='plane_grass',
                 pos=(0, 0, 0), rot=(-90, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Plane_Dirt(ExtendedBaseModel):

    def __init__(self, app, vao_name='plane_dirt', tex_id='plane_dirt',
                 pos=(0, 0, 0), rot=(-90, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Plane_Sand(ExtendedBaseModel):

    def __init__(self, app, vao_name='plane_sand', tex_id='plane_sand',
                 pos=(0, 0, 0), rot=(-90, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Grass(ExtendedBaseModel):

    def __init__(self, app, vao_name='grass', tex_id='grass',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class GrassPatch(ExtendedBaseModel):

    def __init__(self, app, vao_name='grasspatch', tex_id='grasspatch',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(0.1, 0.1, 0.1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Tent(ExtendedBaseModel):

    def __init__(self, app, vao_name='tent', tex_id='tent',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class TreeTrunk(ExtendedBaseModel):

    def __init__(self, app, vao_name='treetrunk', tex_id='treetrunk',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(0.1, 0.1, 0.1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class TreeBottom(ExtendedBaseModel):

    def __init__(self, app, vao_name='tree', tex_id='tree',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class TreeTop(ExtendedBaseModel):

    def __init__(self, app, vao_name='treetop', tex_id='treetop',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class SmallRock(ExtendedBaseModel):

    def __init__(self, app, vao_name='smallrock', tex_id='smallrock',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Stone_A(ExtendedBaseModel):

    def __init__(self, app, vao_name='stone_a', tex_id='stone_a',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Stone_B(ExtendedBaseModel):

    def __init__(self, app, vao_name='stone_b', tex_id='stone_b',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(25, 25, 25)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Stone_C(ExtendedBaseModel):

    def __init__(self, app, vao_name='stone_c', tex_id='stone_c',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class MilitaryVehicle(ExtendedBaseModel):

    def __init__(self, app, vao_name='militaryvehicle', tex_id='militaryvehicle',
                 pos=(0, -0.75, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Cactus(ExtendedBaseModel):

    def __init__(self, app, vao_name='cactus', tex_id='cactus',
                 pos=(0, -0.9, 0), rot=(0, 0, 0), scale=(0.0075, 0.0075, 0.0075)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Pyramid(ExtendedBaseModel):

    def __init__(self, app, vao_name='pyramid', tex_id='pyramid',
                 pos=(0, -1, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Camel(ExtendedBaseModel):

    def __init__(self, app, vao_name='camel', tex_id='camel',
                 pos=(0, -1, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class Cube(ExtendedBaseModel):

    def __init__(self, app, vao_name='cube', tex_id=0, pos=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)


class MovingCube(Cube):

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

    def update(self):

        self.m_model = self.get_model_matrix()

        super().update()


"""
SKYBOXES
"""


class SkyBox(BaseModel):

    def __init__(self, app, vao_name='skybox', tex_id='skybox',
                 pos=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)

        self.on_init()

    def update(self):

        self.program['m_view'].write(glm.mat4(glm.mat3(self.camera.m_view)))

    def on_init(self):

        self.texture = self.app.mesh.texture.textures[self.tex_id]
        self.program['u_texture_skybox'] = 0
        self.texture.use(location=0)

        self.program['m_proj'].write(self.camera.m_proj)
        self.program['m_view'].write(glm.mat4(glm.mat3(self.camera.m_view)))


class AdvancedSkyBox(BaseModel):

    def __init__(self, app, vao_name='advanced_skybox', tex_id='skybox',
                 pos=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):

        super().__init__(app, vao_name, tex_id, pos, rot, scale)

        self.on_init()

    def update(self):

        m_view = glm.mat4(glm.mat3(self.camera.m_view))
        self.program['m_invProjView'].write(
            glm.inverse(self.camera.m_proj * m_view))

    def on_init(self):

        self.texture = self.app.mesh.texture.textures[self.tex_id]
        self.program['u_texture_skybox'] = 0
        self.texture.use(location=0)
