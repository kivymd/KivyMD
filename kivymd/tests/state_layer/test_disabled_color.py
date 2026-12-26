"""
Test that the state layer of a disabled widget has the same color if the
options of the widget and the theme are set before or after `disabled`.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.floatlayout import MDFloatLayout

WIDGETS = (
    ("MDButton", 'style: "filled"'),
    ("MDButton", 'style: "text"'),
    ("MDCard", 'style: "elevated"'),
    ("MDCard", 'style: "filled"'),
    ("MDCard", 'style: "outlined"'),
    ("MDExtendedFabButton", 'md_bg_color_disabled: "red"'),
    ("MDFabButton", 'style: "small"'),
    ("MDIconButton", 'style: "tonal"'),
    ("MDListItem", "divider: True"),
    ("MDSwitch", "active: False"),
    ("MDSwitch", "active: True"),
    ("MDTextField", 'mode: "filled"'),
)


class TestDisabledColor(MDApp):
    def build(self):
        return MDFloatLayout()

    def on_start(self):
        Clock.schedule_once(self.check_widgets)

    def create_widget(self, *lines):
        return Builder.load_string("\n    ".join(lines))

    def check_widgets(self, *args):
        for name, option in WIDGETS:
            widget = self.create_widget(f"{name}:", option, "disabled: True")
            other = self.create_widget(f"{name}:", "disabled: True", option)
            assert widget.state_layer_color == other.state_layer_color, (
                name,
                option,
            )

            # The theme changes while the widget is disabled.
            self.theme_cls.theme_style = "Dark"
            color = widget.state_layer_color[:]

            # The theme changes while the widget is enabled.
            widget.disabled = False
            self.theme_cls.theme_style = "Light"
            assert widget.state_layer_color == self.theme_cls.transparentColor

            self.theme_cls.theme_style = "Dark"
            widget.disabled = True
            assert widget.state_layer_color == color, (name, option)
            self.theme_cls.theme_style = "Light"

        self.stop()


if __name__ == "__main__":
    TestDisabledColor().run()
