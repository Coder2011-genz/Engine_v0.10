import imgui


def action_button(self):
    imgui.set_next_window_position(500, -10)
    imgui.begin("Meshcraft Button",
                flags=imgui.WINDOW_NO_TITLE_BAR |
                imgui.WINDOW_NO_BACKGROUND |
                imgui.WINDOW_NO_RESIZE |
                imgui.WINDOW_NO_SCROLLBAR)
    if imgui.button("Run"):
        print("Button clicked!")
    imgui.end()
