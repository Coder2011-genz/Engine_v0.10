import imgui


def hierarchy(self):
    imgui.set_next_window_position(0, 130)
    imgui.set_next_window_size(300, 500)
    imgui.begin("Hierarchy", flags=imgui.WINDOW_NO_RESIZE |
                imgui.WINDOW_NO_COLLAPSE | imgui.WINDOW_NO_MOVE)
    imgui.text_colored("Game Objects", 0.7, 0.9, 1.0, 1.0)
    imgui.separator()
    if imgui.button("Add Object", width=imgui.get_content_region_available()[0]):
        imgui.open_popup("add_object_popup")
    if imgui.begin_popup("add_object_popup"):
        imgui.text("Feature coming soon...")
        imgui.end_popup()
    imgui.begin_child("object_list", width=0, height=0, border=False)
    for obj in self.all_objects:
        is_selected = (self.selected_object == obj)
        clicked, _ = imgui.selectable(obj.name, is_selected)
        if clicked:
            self.selected_object = obj
    imgui.end_child()
    imgui.end()
