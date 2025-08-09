import imgui
import os
from Editor._internal.setup import setup_imgui_style
from Editor._internal.quality import graphics_quality
from Editor._internal.action_button import action_button
from Editor._internal.hierarchy import hierarchy
from Editor._internal.menu_bar import menu_bar
from Editor._internal.inspector import inspector_window
from Editor._internal.resource import resource_window
from imgui.integrations.glfw import GlfwRenderer
from PIL import Image


class Editor:
    def __init__(self, app):
        self.app = app
        self.ctx = app.ctx
        self.window = app.window
        imgui.create_context()
        setup_imgui_style()
        self.impl = GlfwRenderer(self.window)

        self.components = [
            'Rigidbody',
            'Script',
            'Material'
        ]

        self.scene = app.scene
        self.objects = self.scene.objects
        self.default_objects = self.scene.default_objects
        self.all_objects = self.objects + self.default_objects
        self.selected_object = None
        self.selected_resource = None
        self.max_fps = 0
        self.about_popup_open = False
        self.texture_map = {}
        self.texture_names = []
        self.mesh_names = []
        self.texture_folder = "assets/Textures"
        self.model_search = ""
        self.texture_search = ""
        self.resource_tab = 0
        self.model_path_input = ""
        self.texture_path_input = ""
        self.load_textures()
        self.assets = {
            "models": ['car.obj'],
            "textures": self.texture_names
        }

    def get_file_names(self, folder_path):
        file_names = os.listdir(folder_path)
        return [f for f in file_names if os.path.isfile(os.path.join(folder_path, f))]

    def load_texture(self, path):
        img = Image.open(path).transpose(Image.FLIP_TOP_BOTTOM).convert("RGBA")
        texture = self.ctx.texture(img.size, 4, img.tobytes())
        texture.build_mipmaps()
        return texture

    def load_textures(self):
        texture_files = self.get_file_names(self.texture_folder)
        for file in texture_files:
            if file:
                name_without_extension = file.split('.')[0]
                self.texture_names.append(name_without_extension)
                texture_path = os.path.join(self.texture_folder, file)
                self.texture_map[name_without_extension] = self.load_texture(
                    texture_path)

    def _end(self):
        imgui.spacing()
        imgui.separator()
        imgui.dummy(0, 15)

    def manage_components(self, obj):
        imgui.spacing()
        if imgui.button("Add Component", width=imgui.get_content_region_available()[0]):
            imgui.open_popup("add_component_popup")
        if imgui.begin_popup("add_component_popup"):
            imgui.begin_child("component_list_child",
                              width=300, height=200, border=True)
            for name in self.components:
                clicked, _ = imgui.menu_item(name)
                if clicked:
                    print(f"Added component: {name}")
            imgui.end_child()
            imgui.end_popup()
        imgui.spacing()
        if imgui.button("Delete", width=imgui.get_content_region_available()[0]):
            self.objects.remove(obj)
            self.selected_object = None
            self.all_objects = self.objects + self.default_objects

    def matrix_to_string(self, matrix):
        return "\n".join([
            "\t".join([f"{matrix[i][j]:.3f}" for j in range(4)])
            for i in range(4)
        ])

    def render(self):
        self.impl.process_inputs()
        imgui.new_frame()

        menu_bar(self)
        graphics_quality(self)
        action_button(self)
        hierarchy(self)
        resource_window(self)
        inspector_window(self)

        imgui.render()
        self.impl.render(imgui.get_draw_data())
