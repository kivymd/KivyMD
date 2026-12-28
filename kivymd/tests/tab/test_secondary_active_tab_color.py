"""
Test that the text and the icon of the active tab have their own color in
`MDTabsSecondary`, also after a change of the theme.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp

KV = """
MDBoxLayout:

    MDTabsSecondary:

        MDTabsItemSecondary:
            id: first_tab

            MDTabsItemIcon:
                icon: "airplane"

            MDTabsItemText:
                text: "Flights"

        MDTabsItemSecondary:
            id: second_tab

            MDTabsItemIcon:
                icon: "compass-outline"

            MDTabsItemText:
                text: "Explore"
"""


class TestSecondaryActiveTabColor(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.tap_first_tab, 1)

    def tap_first_tab(self, *args):
        self.root.ids.first_tab.dispatch("on_release")
        self.after_animation(self.tap_second_tab)

    def tap_second_tab(self):
        self.check_colors(self.root.ids.first_tab, self.root.ids.second_tab)
        self.root.ids.second_tab.dispatch("on_release")
        self.after_animation(self.change_theme)

    def change_theme(self):
        self.check_colors(self.root.ids.second_tab, self.root.ids.first_tab)
        self.theme_cls.theme_style = "Dark"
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
            (active_tab, self.theme_cls.onSurfaceColor),
            (inactive_tab, self.theme_cls.onSurfaceVariantColor),
        ):
            text, icon = tab.ids.box_container.children
            assert text.text_color == color
            assert icon.icon_color == color


if __name__ == "__main__":
    TestSecondaryActiveTabColor().run()
