import imgui

def graphics_quality(self):
    imgui.set_next_window_position(0, 19)
    imgui.set_next_window_size(300, 135)
    imgui.begin(" ", flags=imgui.WINDOW_NO_RESIZE | imgui.WINDOW_NO_BACKGROUND |
                imgui.WINDOW_NO_COLLAPSE | imgui.WINDOW_NO_TITLE_BAR | imgui.WINDOW_NO_MOVE)
    fps = self.app.fps
    if fps < 30:
        color = (1.0, 0.0, 0.0, 1.0)
    elif 30 <= fps <= 120:
        color = (1.0, 0.87, 0.35, 1.0)
    else:
        color = (0.0, 1.0, 0.0, 1.0)
    imgui.text_colored(f'FPS: {fps:.3f}', *color)
    imgui.same_line()
    imgui.text("|")
    imgui.same_line()
    imgui.text(f"Max FPS: {self.max_fps :.3f}")
    imgui.separator()
    imgui.text(f'Delta Time : {1000 / fps :.3f} ms')
    imgui.text(f'Time : {self.app.time :.3f} s')
    imgui.text(f"Objects: {len(self.objects)}")
    self.max_fps = max(fps, self.max_fps)
    imgui.end()
