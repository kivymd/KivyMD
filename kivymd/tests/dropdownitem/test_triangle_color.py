"""
Test that the triangle of a drop-down item has the color of the text, also
after the theme changes.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.dropdownitem import MDDropDownItem, MDDropDownItemText


class TestDropDownItemTriangleColor(MDApp):
    def build(self):
        self.text = MDDropDownItemText(text="Item")
        return MDDropDownItem(self.text)

    def on_start(self):
        Clock.schedule_once(self.check_colors)

    def get_triangle_color(self, item):
        # Update the canvas instructions now instead of before the next frame.
        Builder.sync()
        return item.canvas.get_group("drop-down-item-triangle-color")[0].rgba

    def check_colors(self, *args):
        assert self.get_triangle_color(self.root) == self.text.color

        self.theme_cls.theme_style = "Dark"
        assert self.get_triangle_color(self.root) == self.text.color

        self.root.disabled = True
        assert self.text.disabled
        assert self.get_triangle_color(self.root) == self.text.disabled_color

        self.theme_cls.theme_style = "Light"
        assert self.get_triangle_color(self.root) == self.text.disabled_color

        # An item that is disabled from the beginning.
        text = MDDropDownItemText(text="Item")
        item = MDDropDownItem(text, disabled=True)
        assert text.disabled
        assert self.get_triangle_color(item) == text.disabled_color

        self.stop()


if __name__ == "__main__":
    TestDropDownItemTriangleColor().run()
