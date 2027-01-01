"""
Test that a dropdown menu opens inside the window, and that a menu that is
opened again from another place gets the same position as a new menu.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.core.window import Window

from kivymd.app import MDApp
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.menu import MDDropdownMenu

SETTINGS = (
    {"position": "auto"},
    {"position": "bottom"},
    {"position": "top"},
    {"position": "center"},
    {"position": "bottom", "hor_growth": "right", "ver_growth": "down"},
)
# From one corner to the middle, then to the opposite corner and back.
PLACES = ((0.95, 0.05), (0.5, 0.5), (0.05, 0.95), (0.5, 0.5))
# From the left edge to the right edge.
ROW = [(x / 20, 0.5) for x in range(1, 20)]


class TestMenuPosition(MDApp):
    def build(self):
        self.buttons = [
            MDButton(
                MDButtonText(text="Menu"),
                pos_hint={"center_x": x, "center_y": y},
            )
            for x, y in (*PLACES, *ROW)
        ]
        return MDFloatLayout(*self.buttons)

    def on_start(self):
        Clock.schedule_once(self.check_menus, 1)

    def get_menu(self, settings):
        return MDDropdownMenu(
            items=[{"text": f"Item {i}"} for i in range(4)], **settings
        )

    def get_position(self, menu, button):
        menu.caller = button
        menu.open()
        position = (*menu.pos, *menu.size)
        Window.remove_widget(menu)
        Window.remove_widget(menu._scrim)
        return position

    def check_menus(self, *args):
        for settings in SETTINGS:
            menu = self.get_menu(settings)

            for place, button in zip(PLACES, self.buttons):
                position = self.get_position(menu, button)
                expected = self.get_position(self.get_menu(settings), button)
                assert position == expected, (settings, place)

            for name, value in settings.items():
                assert getattr(menu, name) == value, (settings, name)

        for place, button in zip(ROW, self.buttons[len(PLACES) :]):
            menu = self.get_menu({"position": "auto"})
            x, y, width, height = self.get_position(menu, button)
            assert x >= 0 and x + width <= Window.width, place

        self.stop()


if __name__ == "__main__":
    TestMenuPosition().run()
