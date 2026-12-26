"""
Test that the label of the active item of a navigation rail keeps its color
when the theme changes.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.navigationrail import (
    MDNavigationRail,
    MDNavigationRailItem,
    MDNavigationRailItemIcon,
    MDNavigationRailItemLabel,
)


class TestNavigationRailLabelColor(MDApp):
    def build(self):
        self.labels = [
            MDNavigationRailItemLabel(text="Files"),
            MDNavigationRailItemLabel(text="Library"),
        ]
        self.items = [
            MDNavigationRailItem(MDNavigationRailItemIcon(icon="folder"), label)
            for label in self.labels
        ]
        return MDNavigationRail(*self.items)

    def on_start(self):
        Clock.schedule_once(self.check_colors)

    def check_colors(self, *args):
        for theme_style in ("Dark", "Light"):
            for active in (0, 1):
                self.root.set_active_item(self.items[active])
                self.check_labels(active)
                self.theme_cls.theme_style = theme_style
                self.check_labels(active)

        self.stop()

    def check_labels(self, active):
        active_color = self.theme_cls.onSurfaceColor
        inactive_color = self.theme_cls.onSurfaceVariantColor

        assert active_color != inactive_color
        assert self.labels[active].color == active_color
        assert self.labels[1 - active].color == inactive_color


if __name__ == "__main__":
    TestNavigationRailLabelColor().run()
