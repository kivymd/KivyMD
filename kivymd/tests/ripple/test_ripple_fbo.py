"""
Test that a widget gets the FBO of its ripple when the ripple starts.

Creating the FBO together with the widget is slow, because each FBO has its own
shader program. Only the first widget with a ripple does it, to compile the
shader.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp

KV = """
MDScreen:

    MDIconButton:
        icon: "plus"

    MDIconButton:
        id: button
        icon: "minus"
        pos_hint: {"center_x": .5, "center_y": .5}
"""


class TestRippleFbo(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def check_ripple(self, *args):
        button = self.root.ids.button
        assert button.fbo.size == tuple(button.size)
        assert button.fbo in button.active_canvas.children
        self.stop()

    def touch_button(self, *args):
        button = self.root.ids.button
        assert button.fbo is None

        touch = UnitTestTouch(*button.center)
        touch.touch_down()
        touch.touch_up()
        Clock.schedule_once(self.check_ripple, 0.2)

    def on_start(self):
        Clock.schedule_once(self.touch_button, 1.2)


if __name__ == "__main__":
    TestRippleFbo().run()
