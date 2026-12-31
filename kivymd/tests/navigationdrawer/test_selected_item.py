"""
Test that the menu of a navigation drawer has one selected item, no matter how
the item was selected: with a tap, from the start or from the code.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.navigationdrawer import (
    MDNavigationDrawerItem,
    MDNavigationDrawerItemText,
    MDNavigationDrawerMenu,
)

KV = """
MDNavigationDrawerMenu:

    MDNavigationDrawerItem:

        MDNavigationDrawerItemText:
            text: "Inbox"

    MDNavigationDrawerItem:
        selected: True

        MDNavigationDrawerItemText:
            text: "Outbox"

    MDNavigationDrawerItem:

        MDNavigationDrawerItemText:
            text: "Trash"
"""


class TestSelectedItem(MDApp):
    def build(self):
        self.kv_menu = Builder.load_string(KV)
        self.python_menu = MDNavigationDrawerMenu(
            *[
                MDNavigationDrawerItem(
                    MDNavigationDrawerItemText(text=text),
                    selected=text == "Outbox",
                    active_indicator_color="red",
                    inactive_indicator_color="blue",
                )
                for text in ("Inbox", "Outbox", "Trash")
            ]
        )
        return MDBoxLayout(self.kv_menu, self.python_menu)

    def on_start(self):
        Clock.schedule_once(self.check_menus, 1)

    def check_menus(self, *args):
        for menu in (self.kv_menu, self.python_menu):
            first, second, third = reversed(menu.ids.menu.children)

            # Selected from the start.
            self.check_items(menu, second)

            first.dispatch("on_release")
            self.check_items(menu, first)

            # A second tap on the same item.
            first.dispatch("on_release")
            self.check_items(menu, first)

            third.selected = True
            self.check_items(menu, third)

            self.theme_cls.theme_style = "Dark"
            self.check_items(menu, third)
            self.theme_cls.theme_style = "Light"

            third.selected = False
            self.check_items(menu, None)

        self.stop()

    def check_items(self, menu, selected_item):
        for item in menu.ids.menu.children:
            selected = item is selected_item
            assert item.selected is selected

            if selected:
                color = item.active_indicator_color
                color = color or self.theme_cls.secondaryContainerColor
            else:
                color = item.inactive_indicator_color
                color = color or self.theme_cls.surfaceContainerLowColor

            assert item.md_bg_color == color


if __name__ == "__main__":
    TestSelectedItem().run()
