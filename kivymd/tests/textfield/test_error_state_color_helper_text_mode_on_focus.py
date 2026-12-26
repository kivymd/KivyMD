"""
Test that MDTextField helper text visibility and color are updated
correctly when using the "on_focus" helper text mode.

The test verifies that the helper text is hidden when the text field
does not have focus, becomes visible with the error color when the
field receives focus, and is hidden again after the focus is removed.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp

KV = """
MDScreen:
    md_bg_color: self.theme_cls.backgroundColor

    MDTextField:
        id: field
        pos_hint: {"center_x": .5, "center_y": .5}
        text: "Text"
        size_hint_x: .6

        MDTextFieldLeadingIcon:
            icon: "account"

        MDTextFieldHintText:
            text: "Hint text"

        MDTextFieldHelperText:
            text: "Helper text"
            mode: "on_focus"

        MDTextFieldTrailingIcon:
            icon: "information"

        MDTextFieldMaxLengthText:
            max_text_length: 3
"""


class TestErrorStateColorHelperTextModeOnFocus(MDApp):
    state = "unchecked"

    def build(self):
        return Builder.load_string(KV)

    def check_helper_text_focus(self, *args):
        field = self.root.ids.field
        focus = field.focus

        instruction = self.root.ids.field.canvas.before.get_group(
            "helper-text-color"
        )[0]
        assert instruction.rgba == (
            [0.0, 0.0, 0.0, 0.0] if not focus else self.theme_cls.errorColor
        )

        if self.state == "checked":
            self.stop()
            return

        if field.focus:
            field.focus = False
            self.state = "checked"
            Clock.schedule_once(self.check_helper_text_focus, 2)
            return

        field.focus = True
        Clock.schedule_once(self.check_helper_text_focus, 2)

    def on_start(self):
        # Start to count the two seconds at the first frame.
        Clock.schedule_once(
            lambda dt: Clock.schedule_once(self.check_helper_text_focus, 2)
        )


if __name__ == "__main__":
    TestErrorStateColorHelperTextModeOnFocus().run()
