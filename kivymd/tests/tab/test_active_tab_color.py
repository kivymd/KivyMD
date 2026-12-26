"""
Test that the text and the icon of the active tab keep their color when the
theme changes.

The theme changes after the first tap and in the same moment as the second one,
while the colors are still animated.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp

KV = """
MDBoxLayout:

    MDTabsPrimary:

        MDTabsItem:
            id: first_tab

            MDTabsItemIcon:
                icon: "airplane"

            MDTabsItemText:
                text: "Flights"

        MDTabsItem:
            id: second_tab

            MDTabsItemIcon:
                icon: "compass-outline"

            MDTabsItemText:
                text: "Explore"
"""


class TestActiveTabColor(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.tap_first_tab, 1)

    def tap_first_tab(self, *args):
        self.root.ids.first_tab.dispatch("on_release")
        self.after_animation(self.change_theme)

    def change_theme(self):
        self.check_colors(self.root.ids.first_tab, self.root.ids.second_tab)
        self.theme_cls.theme_style = "Dark"
        self.check_colors(self.root.ids.first_tab, self.root.ids.second_tab)

        self.root.ids.second_tab.dispatch("on_release")
        self.theme_cls.theme_style = "Light"
        self.after_animation(self.check_second_tab)

    def check_second_tab(self):
        self.check_colors(self.root.ids.second_tab, self.root.ids.first_tab)
        self.stop()

    def after_animation(self, callback, steps=10):
        """Waits for some frames, also on a slow computer."""

        if steps:
            Clock.schedule_once(
                lambda dt: self.after_animation(callback, steps - 1), 0.06
            )
        else:
            callback()

    def check_colors(self, active_tab, inactive_tab):
        for tab, color in (
            (active_tab, self.theme_cls.primaryColor),
            (inactive_tab, self.theme_cls.onSurfaceVariantColor),
        ):
            text, icon = tab.children
            assert text.text_color == color
            assert icon.icon_color == color


if __name__ == "__main__":
    TestActiveTabColor().run()
