"""
Test that the background of an MDLabel follows the `radius` value.

An MDBadge computes its radius from the height of its text. The test sets the
text after the background has been created and verifies that the background
gets the new radius.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp

KV = """
MDScreen:

    MDIcon:
        icon: "mail"
        pos_hint: {"center_x": .5, "center_y": .5}

        MDBadge:
            id: badge
"""


class TestRadius(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        # The time counts from the first frame.
        Clock.schedule_once(lambda dt: Clock.schedule_once(self.set_text, 0.5))

    def set_text(self, *args):
        self.root.ids.badge.text = "12"
        Clock.schedule_once(self.check_radius, 0.5)

    def check_radius(self, *args):
        badge = self.root.ids.badge

        assert badge.radius[0] > 0
        assert badge._canvas_bg.radius == [(r, r) for r in badge.radius]

        self.stop()


if __name__ == "__main__":
    TestRadius().run()
