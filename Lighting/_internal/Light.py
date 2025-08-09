from dataclasses import dataclass
import glm

@dataclass
class Light:
    name: str
    position: glm.vec3 = glm.vec3(30, 30, 30)
    color: glm.vec3 = glm.vec3(1.0, 1.0, 1.0)
    name: str = ''
    type: str = ''
    ambient: float = 0.45
    shininess: float = 32.0
    gamma: float = 1.1
