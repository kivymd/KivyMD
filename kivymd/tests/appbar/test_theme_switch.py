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

    def get_brightness(self):
        return self.appbar.export_as_image().texture.pixels[0]

    def switch_theme(self, *args):
        self.dark = self.get_brightness()
        assert self.dark == round(self.theme_cls.surfaceColor[0] * 255)
        self.theme_cls.switch_theme()
        self.light = round(self.theme_cls.surfaceColor[0] * 255)
        Clock.schedule_once(self.check_transition, 0.5)
        Clock.schedule_once(self.check_result, 2)

    def check_transition(self, *args):
        assert self.dark < self.get_brightness() < self.light

    def check_result(self, *args):
        assert self.get_brightness() == self.light
        pixels = self.custom_appbar.export_as_image().texture.pixels
        assert tuple(pixels[:4]) == (255, 0, 0, 255)
        self.stop()


if __name__ == "__main__":
    TestThemeSwitch().run()
