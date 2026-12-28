"""
Test that `anim_duration` controls the color animation of the tabs.

One tab bar has a very long animation, so it can't be finished when the test
looks at it. The other one changes the colors without animation.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp

KV = """
MDBoxLayout:
    orientation: "vertical"

    MDTabsPrimary:
        anim_duration: 600

        MDTabsItem:
            id: slow_tab

            MDTabsItemIcon:
                icon: "airplane"

            MDTabsItemText:
                text: "Flights"

    MDTabsPrimary:
        anim_duration: 0

        MDTabsItem:
            id: instant_tab

            MDTabsItemIcon:
                icon: "airplane"

            MDTabsItemText:
                text: "Flights"
"""


class TestAnimDuration(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.tap_tabs, 1)

    def tap_tabs(self, *args):
        self.root.ids.slow_tab.dispatch("on_release")
        self.root.ids.instant_tab.dispatch("on_release")
        self.after_frames(self.check_tabs)

    def check_tabs(self):
        for widget in self.root.ids.slow_tab.children:
            assert 0 < widget._active < 1

        text, icon = self.root.ids.instant_tab.children
        assert text.text_color == self.theme_cls.primaryColor
        assert icon.icon_color == self.theme_cls.primaryColor
        self.stop()

    def after_frames(self, callback, steps=10):
        """Waits for some frames, also on a slow computer."""

        if steps:
            Clock.schedule_once(
                lambda dt: self.after_frames(callback, steps - 1), 0.06
            )
        else:
            callback()


if __name__ == "__main__":
    TestAnimDuration().run()
