from Lighting._internal.Light import *


class DirectionalLight(Light):
    def __init__(self, position=(40, 40, 40), color=(1.0, 1.0, 1.0)):
        super().__init__(name='Directional Light', type='Light',
                         position=glm.vec3(position), color=glm.vec3(color))
