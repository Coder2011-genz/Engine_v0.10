import imgui
import glm


def inspector_window(self):
    imgui.set_next_window_position(1350, 0)
    imgui.set_next_window_size(300, 900)
    imgui.begin("Inspector", flags=imgui.WINDOW_NO_RESIZE |
                imgui.WINDOW_NO_COLLAPSE | imgui.WINDOW_NO_MOVE)

    if self.selected_object and self.selected_object in self.objects:
        obj = self.selected_object

        if obj.type == 'Ray':
            imgui.text_colored("General", 1.0, 1.0, 0.3, 1.0)
            imgui.separator()

            changed, new_name = imgui.input_text("Name", obj.name, 256)
            if changed:
                obj.name = new_name

            imgui.text(f"Type: {obj.type}")
            changed, set_active = imgui.checkbox("Set Active", obj.set_active)
            if changed:
                obj.set_active = set_active

            self._end()

            imgui.text_colored("Transform", 0.3, 1.0, 0.6, 1.0)
            imgui.separator()

            changed, origin = imgui.input_float3("Origin", *obj.origin)
            if changed:
                obj.origin = glm.vec3(*origin)

            changed, direction = imgui.input_float3(
                "Direction", *obj.direction)
            if changed:
                obj.direction = glm.vec3(*direction)

            self._end()

            imgui.text_colored("Metadata", 0.8, 0.8, 1.0, 1.0)
            imgui.separator()

            changed, new_tag = imgui.input_text("Tag", obj.tag, 256)
            if changed:
                obj.tag = new_tag

            changed, new_id = imgui.input_text("ID", obj.id, 256)
            if changed:
                obj.id = new_id

            self._end()

            self.manage_components(obj)

        else:
            imgui.text_colored("General", 1.0, 1.0, 0.3, 1.0)
            imgui.separator()

            changed, new_name = imgui.input_text("Name", obj.name, 256)
            if changed:
                obj.name = new_name

            imgui.text(f"Type: {obj.type}")
            changed, set_active = imgui.checkbox("Set Active", obj.set_active)
            if changed:
                obj.set_active = set_active

            self._end()

            imgui.text_colored("Transform", 0.3, 1.0, 0.6, 1.0)
            imgui.separator()

            changed, position = imgui.input_float3("Position", *obj.position)
            if changed:
                obj.position = glm.vec3(*position)

            changed, new_rot = imgui.input_float3("Rotation", *obj.rotation)
            if changed:
                obj.rotation = glm.vec3(*new_rot)

            changed, new_scale = imgui.input_float3("Scale", *obj.scale)
            if changed:
                obj.scale = glm.vec3(*new_scale)

            self._end()

            imgui.text_colored("Physics", 0.6, 0.8, 1.0, 1.0)
            imgui.separator()

            imgui.text(f"Velocity: {tuple(obj.rigidbody.velocity)}")

            self._end()

            imgui.text_colored("Metadata", 0.8, 0.8, 1.0, 1.0)
            imgui.separator()

            changed, new_tag = imgui.input_text("Tag", obj.tag, 256)
            if changed:
                obj.tag = new_tag

            changed, new_id = imgui.input_text("ID", obj.id, 256)
            if changed:
                obj.id = new_id

            self._end()

            imgui.text_colored("Model Matrix", 1.0, 0.6, 0.6, 1.0)
            imgui.separator()

            imgui.begin_child("Matrix", width=0, height=100, border=True)
            imgui.text(self.matrix_to_string(obj.m_model))
            imgui.end_child()

            self._end()

            self.manage_components(obj)

    if self.selected_object and self.selected_object in self.default_objects:
        obj = self.selected_object

        if obj.type == "Camera":
            imgui.text_colored("Camera", 1.0, 0.6, 0.6, 1.0)
            imgui.separator()

            changed, position = imgui.input_float3(
                "Position", *obj.position)
            if changed:
                obj.position = glm.vec3(*position)

            changed, rotation = imgui.input_float3(
                "Rotation", *obj.rotation)
            if changed:
                obj.rotation = glm.vec3(*rotation)

            changed, fov = imgui.slider_float("FOV", obj.fov, 30.0, 120.0)
            if changed:
                obj.fov = fov

            changed, near = imgui.slider_float("Near", obj.near, 0.01, 1.0)
            if changed:
                obj.near = near

            changed, far = imgui.slider_float("Far", obj.far, 10.0, 1000.0)
            if changed:
                obj.far = far

            self._end()

            imgui.text_colored("Projection Matrix", 1.0, 0.6, 0.6, 1.0)
            imgui.separator()

            imgui.begin_child("Projection Matrix",
                              width=0, height=100, border=True)
            imgui.text(self.matrix_to_string(obj.m_proj))
            imgui.end_child()

            self._end()

            imgui.text_colored("View Matrix", 1.0, 0.6, 0.6, 1.0)
            imgui.separator()
            imgui.begin_child("View Matrix", width=0,
                              height=100, border=True)
            imgui.text(self.matrix_to_string(obj.m_view))
            imgui.end_child()

        if obj.type == "Light":
            obj = self.app.light
            imgui.text_colored("Light", 1.0, 0.6, 0.6, 1.0)
            imgui.separator()

            changed, position = imgui.input_float3(
                "Position", *obj.position)
            if changed:
                obj.position = glm.vec3(*position)

            changed, color = imgui.color_edit3("Color", *obj.color)
            if changed:
                obj.color = glm.vec3(*color)

            changed, ambient = imgui.slider_float(
                "Ambient", obj.ambient, 0.0, 1.0)
            if changed:
                obj.ambient = ambient

            changed, shininess = imgui.slider_float(
                "Shininess", obj.shininess, 0.0, 64.0)
            if changed:
                obj.shininess = shininess

            changed, gamma = imgui.slider_float(
                "Gamma", obj.gamma, 0.0, 5.0)

            if changed:
                obj.gamma = gamma

            self._end()

    imgui.end()
