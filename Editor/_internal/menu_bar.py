import imgui
import threading
from IO.Exporters import EngineBuilder


def menu_bar(self):
    if imgui.begin_main_menu_bar():
        if imgui.begin_menu("File", True):
            if imgui.menu_item("Save")[0]:
                self.scene.save()
            if imgui.menu_item("Save As")[0]:
                '''self.scene.save_as() Add path to save'''
                pass
            if imgui.menu_item("Build and Run")[0]:
                engine_builder = EngineBuilder()
                thread = threading.Thread(target=engine_builder.build)
                thread.start()

            imgui.end_menu()

        if imgui.begin_menu("Setting", True):
            if imgui.menu_item("Config Engine")[0]:
                pass
            imgui.end_menu()

        if imgui.begin_menu("Tool", True):
            if imgui.menu_item("Code Editor")[0]:
                pass
            imgui.end_menu()

        if imgui.begin_menu("Help", True):
            clicked, _ = imgui.menu_item("About")
            if clicked:
                self.about_popup_open = True
            imgui.end_menu()
        imgui.end_main_menu_bar()

    if self.about_popup_open:
        imgui.open_popup("AboutPopup")
        self.about_popup_open = False

    if imgui.begin_popup("AboutPopup"):
        imgui.text("Game Engine v1.0")
        imgui.text("Powered by Python, C++ and ImGui")
        imgui.separator()
        imgui.text("Developed by Meshcraft Team")
        imgui.text("GitHub: https://github.com/meshcraft/engine")
        imgui.text("License: MIT")
        imgui.separator()
        imgui.text("Special thanks to:")
        imgui.bullet_text("ImGui by Omar Cornut")
        imgui.bullet_text("PyImgui contributors")
        imgui.bullet_text("Open-source community")
        imgui.separator()
        if imgui.button("Close"):
            imgui.close_current_popup()
        imgui.end_popup()
