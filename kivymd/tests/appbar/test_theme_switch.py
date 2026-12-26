"""
Test that the background of the top app bar changes smoothly when the theme
style is switched, and that a custom background color is kept.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.appbar import MDTopAppBar
from kivymd.uix.boxlayout import MDBoxLayout


class TestThemeSwitch(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.theme_style_switch_animation_duration = 1
        self.appbar = MDTopAppBar()
        self.custom_appbar = MDTopAppBar(
            theme_bg_color="Custom", md_bg_color="red"
        )
        return MDBoxLayout(
            self.appbar, self.custom_appbar, orientation="vertical"
        )

    def on_start(self):
        # Start to count the two seconds at the first frame.
        Clock.schedule_once(
            lambda dt: Clock.schedule_once(self.switch_theme, 2)
        )

    def get_color(self, appbar):
        # Don't read the pixels: the mock backend (used in CI on macOS) does
        # not draw anything.
        return appbar.canvas.get_group("md-top-app-bar-color")[0].rgba

    def switch_theme(self, *args):
        self.dark = self.theme_cls.surfaceColor
        assert self.get_color(self.appbar) == self.dark
        self.theme_cls.switch_theme()
        self.light = self.theme_cls.surfaceColor
        Clock.schedule_once(self.check_transition, 0.5)
        Clock.schedule_once(self.check_result, 2)

    def check_transition(self, *args):
        assert self.dark[0] < self.get_color(self.appbar)[0] < self.light[0]

    def check_result(self, *args):
        assert self.get_color(self.appbar) == self.light
        assert self.get_color(self.custom_appbar) == [1, 0, 0, 1]
        self.stop()


if __name__ == "__main__":
    TestThemeSwitch().run()
