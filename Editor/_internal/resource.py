import imgui
import os


def resource_window(self):
    imgui.set_next_window_position(0, 630)
    imgui.set_next_window_size(1350, 270)
    imgui.push_style_var(imgui.STYLE_WINDOW_ROUNDING, 8)
    imgui.push_style_color(imgui.COLOR_WINDOW_BACKGROUND,
                           0.13, 0.15, 0.18, 1.0)
    imgui.begin("Resources", flags=imgui.WINDOW_NO_RESIZE |
                imgui.WINDOW_NO_COLLAPSE | imgui.WINDOW_NO_MOVE)
    imgui.pop_style_var()
    imgui.pop_style_color()

    imgui.text_colored("Assets", 0.7, 0.9, 1.0, 1.0)
    imgui.separator()
    imgui.spacing()

    if imgui.begin_tab_bar("assets_tabs"):
        if imgui.begin_tab_item("Models")[0]:
            imgui.spacing()
            imgui.text_colored("Search Models:", 0.6, 0.9, 1.0, 1.0)
            imgui.same_line()
            _, self.model_search = imgui.input_text(
                "##model_search", self.model_search, 128)
            imgui.spacing()
            imgui.push_style_color(
                imgui.COLOR_CHILD_BACKGROUND, 0.18, 0.20, 0.23, 0.9)
            imgui.begin_child("models_grid", 0, 120, border=True)
            imgui.pop_style_color()
            columns = 14
            imgui.columns(columns, "models_columns", border=False)
            filtered_models = [m for m in self.assets["models"]
                               if self.model_search.lower() in m.lower()]
            for item in filtered_models:
                is_selected = self.selected_resource == ("models", item)
                if is_selected:
                    imgui.push_style_color(
                        imgui.COLOR_TEXT, 1.0, 0.8, 0.3, 1.0)
                    imgui.push_style_color(
                        imgui.COLOR_FRAME_BACKGROUND, 0.3, 0.3, 0.1, 0.2)
                if imgui.selectable(item, is_selected, imgui.SELECTABLE_SPAN_ALL_COLUMNS):
                    self.selected_resource = ("models", item)
                if is_selected:
                    imgui.pop_style_color(2)
                imgui.next_column()
            imgui.columns(1)
            imgui.end_child()
            imgui.spacing()
            imgui.separator()
            imgui.text_colored("Add New Model", 0.6, 1.0, 0.8, 1.0)
            imgui.same_line()
            imgui.push_style_var(imgui.STYLE_FRAME_ROUNDING, 6)
            if imgui.button("Add"):
                imgui.open_popup("add_model_popup")
            imgui.pop_style_var()
            if imgui.is_item_hovered():
                imgui.set_tooltip("Import a new model (.obj)")
            if imgui.begin_popup("add_model_popup"):
                imgui.text("Import Model")
                imgui.spacing()
                _, self.model_path_input = imgui.input_text(
                    "Model Path (.obj)", self.model_path_input, 512)
                imgui.spacing()
                imgui.push_style_color(imgui.COLOR_BUTTON, 0.2, 0.7, 0.4, 1.0)
                if imgui.button("Import Model", width=imgui.get_content_region_available()[0]):
                    file_path = self.model_path_input.strip()
                    if file_path and file_path.lower().endswith(".obj"):
                        filename = os.path.basename(file_path)
                        if filename not in self.assets["models"]:
                            self.assets["models"].append(filename)
                    self.model_path_input = ""
                    imgui.close_current_popup()
                imgui.pop_style_color()
                imgui.end_popup()
            imgui.end_tab_item()
        if imgui.begin_tab_item("Textures")[0]:
            imgui.spacing()
            imgui.text_colored("Search Textures:", 1.0, 0.9, 0.7, 1.0)
            imgui.same_line()
            _, self.texture_search = imgui.input_text(
                "##texture_search", self.texture_search, 128)
            imgui.spacing()
            imgui.push_style_color(
                imgui.COLOR_CHILD_BACKGROUND, 0.18, 0.20, 0.23, 0.9)
            imgui.begin_child("textures_grid", 0, 120, border=True)
            imgui.pop_style_color()
            columns = 14
            imgui.columns(columns, "textures_columns", border=False)
            filtered_textures = [t for t in self.assets["textures"]
                                 if self.texture_search.lower() in t.lower()]
            for item in filtered_textures:
                is_selected = self.selected_resource == ("textures", item)
                if item in self.texture_map:
                    texture = self.texture_map[item]
                    imgui.image(texture.glo if hasattr(
                        texture, 'glo') else texture.texture_id, 50, 50, uv0=(0, 1), uv1=(1, 0))
                if is_selected:
                    imgui.push_style_color(
                        imgui.COLOR_TEXT, 1.0, 0.8, 0.3, 1.0)
                imgui.text(item)
                if is_selected:
                    imgui.pop_style_color()
                if imgui.is_item_clicked():
                    self.selected_resource = ("textures", item)
                imgui.next_column()
            imgui.columns(1)
            imgui.end_child()
            imgui.spacing()
            imgui.separator()
            imgui.text_colored("Add New Texture", 1.0, 0.9, 0.7, 1.0)
            imgui.same_line()
            imgui.push_style_var(imgui.STYLE_FRAME_ROUNDING, 6)
            if imgui.button("Add"):
                imgui.open_popup("add_texture_popup")
            imgui.pop_style_var()
            if imgui.is_item_hovered():
                imgui.set_tooltip("Import a new texture (.png)")
            if imgui.begin_popup("add_texture_popup"):
                imgui.text("Import Texture")
                imgui.spacing()
                _, self.texture_path_input = imgui.input_text(
                    "Texture Path (.png)", self.texture_path_input, 512)
                imgui.spacing()
                imgui.push_style_color(imgui.COLOR_BUTTON, 0.2, 0.7, 0.4, 1.0)
                if imgui.button("Import Texture", width=imgui.get_content_region_available()[0]):
                    file_path = self.texture_path_input.strip()
                    if file_path and file_path.lower().endswith(".png"):
                        filename = os.path.splitext(
                            os.path.basename(file_path))[0]
                        if filename not in self.assets["textures"]:
                            self.assets["textures"].append(filename)
                            self.texture_map[filename] = self.load_texture(
                                file_path)
                    self.texture_path_input = ""
                    imgui.close_current_popup()
                imgui.pop_style_color()
                imgui.end_popup()
            imgui.end_tab_item()
        imgui.end_tab_bar()
    imgui.spacing()
    imgui.separator()
    if self.selected_resource:
        category, resource = self.selected_resource
        imgui.push_style_color(
            imgui.COLOR_CHILD_BACKGROUND, 0.16, 0.18, 0.22, 0.95)
        imgui.begin_child("asset_info", 0, 100, border=True)
        imgui.pop_style_color()
        imgui.text_colored("Asset Info", 0.9, 0.8, 0.5, 1.0)
        imgui.spacing()
        imgui.text(f"Type: {category.capitalize()}")
        imgui.text(f"Name: {resource}")
        if category == "textures" and resource in self.texture_map:
            texture = self.texture_map[resource]
            imgui.image(texture.glo if hasattr(texture, 'glo')
                        else texture.texture_id, 96, 96, uv0=(0, 1), uv1=(1, 0))
            img = texture
            imgui.text(f"Size: {img.size[0]} x {img.size[1]}")
        elif category == "models":
            imgui.text("Model preview not available.")
        imgui.spacing()
        imgui.push_style_color(imgui.COLOR_BUTTON, 1.0, 0.3, 0.3, 1.0)
        imgui.push_style_var(imgui.STYLE_FRAME_ROUNDING, 6)
        if imgui.button("Delete Asset", width=imgui.get_content_region_available()[0]):
            if resource in self.assets[category]:
                self.assets[category].remove(resource)
                if category == "textures" and resource in self.texture_map:
                    del self.texture_map[resource]
                self.selected_resource = None
        imgui.pop_style_var()
        imgui.pop_style_color()
        imgui.end_child()
    imgui.end()
