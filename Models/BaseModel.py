from Render.BaseMesh import *


class BaseModel(BaseMesh):
    def __init__(self, o):
        self.app = getattr(o, 'app', None)
        self.position = getattr(o, 'position', None)
        self.rotation = getattr(o, 'rotation', None)
        self.scale = getattr(o, 'scale', None)
        self.color = getattr(o, 'color', None)
        self.name = getattr(o, 'name', None)
        self.id = getattr(o, 'id', None)
        self.tag = getattr(o, 'tag', None)
        self.type = getattr(o, 'type', None)
        self.vertices = getattr(o, 'vertices', None)
        self.set_active = getattr(o, 'set_active', None)
        self.texture_path = getattr(o, 'texture_path', None)
        self.model_path = getattr(o, 'model_path', None)
        self.rigidbody = getattr(o, 'rigidbody', None)
        self.render_type = getattr(o, 'render_type', mgl.TRIANGLES)
        self.update = getattr(o, 'update', None)
        super().__init__(self)

    def to_dict(self):
        return {
            "name": self.name,
            "position": self.position.to_tuple(),
            "rotation": self.rotation.to_tuple(),
            "scale": self.scale.to_tuple(),
            "color": self.color.to_tuple(),
            "texture_path": self.texture_path,
            "model_path": self.model_path,
            "type": self.type,
            "tag": self.tag,
            "id": self.id,
            "set_active": self.set_active
        }
