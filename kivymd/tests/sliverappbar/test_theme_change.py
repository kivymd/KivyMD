"""
Test that the app bar of a sliver app bar keeps its color when the theme
changes.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.appbar import MDTopAppBar
from kivymd.uix.sliverappbar import (
    MDSliverAppbar,
    MDSliverAppbarContent,
    MDSliverAppbarHeader,
)


class TestSliverAppbarThemeChange(MDApp):
    def build(self):
        self.theme_cls.theme_style_switch_animation = False
        self.appbar = MDTopAppBar()
        return MDSliverAppbar(
            self.appbar,
            MDSliverAppbarHeader(),
            MDSliverAppbarContent(),
            hide_appbar=True,
        )

    def on_start(self):
        # The app bar becomes transparent half a second after the start.
        Clock.schedule_once(lambda dt: Clock.schedule_once(self.check_color, 1))

    def get_color(self):
        # Update the canvas instructions now instead of before the next frame.
        Builder.sync()
        return self.appbar.canvas.get_group("md-top-app-bar-color")[0].rgba

    def check_color(self, *args):
        assert self.get_color() == [0, 0, 0, 0]

        self.theme_cls.theme_style = "Dark"
        assert self.get_color() == [0, 0, 0, 0]

        # This happens when the content is scrolled.
        self.root.background_color = "red"
        assert self.get_color() == [1, 0, 0, 1]

        self.theme_cls.theme_style = "Light"
        assert self.get_color() == [1, 0, 0, 1]

        self.stop()


if __name__ == "__main__":
    TestSliverAppbarThemeChange().run()
