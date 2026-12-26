"""
Test that the mouse is over the handle of a slider only where the handle is
drawn, and that the size of a handle can be set with units.
"""

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.metrics import dp

from kivymd.app import MDApp

KV = """
MDBoxLayout:
    orientation: "vertical"

    MDSlider:

        MDSliderHandle:
            id: handle

    MDSlider:

        MDSliderHandle:
            id: high_handle
            size: "8dp", "44dp"
"""


class TestHandle(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.check_handles, 1)

    def check_handles(self, *args):
        assert self.root.ids.high_handle.size == [dp(8), dp(44)]

        handle = self.root.ids.handle
        width, height = handle.size
        x = handle.x + width / 2
        y = handle.y + height / 2

        # The mouse moves over the handle to the right, left, top and bottom.
        for direction_x, direction_y in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for distance in range(-61, 62, 4):
                Window.mouse_pos = (
                    x + direction_x * dp(distance),
                    y + direction_y * dp(distance),
                )
                assert handle._active == (dp(abs(distance)) < width / 2), (
                    direction_x,
                    direction_y,
                    distance,
                )

        self.stop()


if __name__ == "__main__":
    TestHandle().run()
