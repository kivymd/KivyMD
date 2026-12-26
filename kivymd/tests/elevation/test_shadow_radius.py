"""
Test that the corners of a shadow follow the corners of its widget.

The shadow is smaller than the widget by `shadow_softness` on each side. The
distance between both edges is only the same everywhere if the radius of each
corner is smaller by the same value.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.graphics import BoxShadow
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.card import MDCard
from kivymd.uix.menu import MDDropdownMenu

KV = """
MDFloatLayout:

    MDCard:
        style: "elevated"
        size_hint: None, None
        size: 200, 200
        radius: 0, 20, 40, 60

    MDFabButton:
        radius: self.height / 2

    MDExtendedFabButton:
        radius: self.height / 2
"""


class TestShadowRadius(MDApp):
    def build(self):
        root = Builder.load_string(KV)
        root.add_widget(MDDropdownMenu(radius=[24, 0, 24, 0]))
        self.card = MDCard(
            style="elevated",
            radius=40,
            shadow_radius=10,
            theme_shadow_softness="Custom",
        )
        return root

    def get_shadow_radius(self, widget):
        for instruction in widget.canvas.before.children:
            if isinstance(instruction, BoxShadow):
                return list(instruction.border_radius)

    def check_shadow_radius(self, *args):
        for widget in self.root.children:
            # Kivy uses at least 1 as the radius of a shadow.
            assert self.get_shadow_radius(widget) == [
                max(value - widget.shadow_softness, 1)
                for value in widget.radius
            ]

        # A radius from the application stays, even if the shadow changes.
        self.card.shadow_softness = 4
        Builder.sync()
        assert self.get_shadow_radius(self.card) == [10, 10, 10, 10]
        self.stop()

    def on_start(self):
        # The values are set right before the first frame is drawn.
        Clock.schedule_once(self.wait_for_frame)

    def wait_for_frame(self, *args):
        Clock.schedule_once(self.check_shadow_radius)


if __name__ == "__main__":
    TestShadowRadius().run()
