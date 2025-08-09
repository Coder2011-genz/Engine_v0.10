import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame as pg
import moderngl as mgl

class Texture:
    def __init__(self, app, path: str):
        self.app = app
        self.ctx = app.ctx
        self.texture = self.load(path)

    def use(self, location: int = 0):
        self.texture.use(location)

    def load(self, path, flip_x=False, flip_y=True, anisotropy=32.0):
        abs_path = os.path.join(os.path.dirname(__file__), '..', path)

        abs_path = os.path.abspath(abs_path)

        if not os.path.exists(abs_path):
            raise FileNotFoundError(
                f"Error: Texture file not found at {abs_path}")

        texture = pg.image.load(abs_path)
        texture = pg.transform.flip(texture, flip_x, flip_y)
        texture = self.ctx.texture(
            size=texture.get_size(),
            components=4,
            data=pg.image.tobytes(texture, 'RGBA', False)
        )
        texture.anisotropy = anisotropy
        texture.build_mipmaps()
        texture.filter = (mgl.LINEAR_MIPMAP_LINEAR, mgl.LINEAR)
        return texture

class Texture_Array:
    def __init__(self, path : str):
        self.path = path
        self.texture = self.load(path)

    def use(self):
        self.texture.use()