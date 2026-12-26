"""
Test that MDExtendedFabButton can have its own background color.

The first button gets its color by name in the KV language, the second one in
Python. After that, both colors are changed.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.graphics import Color
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.button import (
    MDExtendedFabButton,
    MDExtendedFabButtonIcon,
    MDExtendedFabButtonText,
)

KV = """
MDScreen:

    MDExtendedFabButton:
        id: button
        pos_hint: {"center_x": .5, "center_y": .6}
        theme_bg_color: "Custom"
        md_bg_color: "red"

        MDExtendedFabButtonIcon:
            icon: "pencil-outline"

        MDExtendedFabButtonText:
            text: "Compose"
"""


class TestExtendedFabColor(MDApp):
    def build(self):
        root = Builder.load_string(KV)
        self.buttons = [
            root.ids.button.__self__,
            MDExtendedFabButton(
                MDExtendedFabButtonIcon(icon="pencil-outline"),
                MDExtendedFabButtonText(text="Compose"),
                pos_hint={"center_x": 0.5, "center_y": 0.4},
                theme_bg_color="Custom",
                md_bg_color="red",
            ),
        ]
        root.add_widget(self.buttons[1])

        return root

    def check_colors(self, color):
        for button in self.buttons:
            assert color in [
                instruction.rgba
                for instruction in button.canvas.before.children
                if isinstance(instruction, Color)
            ]

    def check_new_color(self, *args):
        self.check_colors([0, 0, 1, 1])
        self.stop()

    def change_color(self, *args):
        self.check_colors([1, 0, 0, 1])

        for button in self.buttons:
            button.md_bg_color = "blue"

        Clock.schedule_once(self.check_new_color, 0.2)

    def on_start(self):
        # The colors are set right before the first frame is drawn.
        Clock.schedule_once(
            lambda x: Clock.schedule_once(self.change_color, 0.2)
        )


if __name__ == "__main__":
    TestExtendedFabColor().run()
