"""
Test that an application without a root widget starts and that it has a theme
manager.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.theming import ThemeManager


class TestApp(MDApp):
    def on_start(self):
        Clock.schedule_once(self.check_theme_manager)

    def check_theme_manager(self, *args):
        assert isinstance(self.theme_cls, ThemeManager)
        self.stop()


if __name__ == "__main__":
    TestApp().run()
