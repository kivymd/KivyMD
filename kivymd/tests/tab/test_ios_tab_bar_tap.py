"""
Test that a tap on a tab of the iOS tab bars selects this tab and fires
`on_tab_switch` once.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp

KV = """
MDFloatLayout:

    IOSTabBarHorizontal:
        pos: 200, 100
        on_tab_switch: app.switches.append(args)

        IOSTabBarItem:

            IOSTabBarItemIcon:
                icon: "home"

        IOSTabBarItem:

            IOSTabBarItemIcon:
                icon: "magnify"

    IOSTabBarVertical:
        pos: 500, 100
        on_tab_switch: app.switches.append(args)

        IOSTabBarItem:

            IOSTabBarItemIcon:
                icon: "home"

        IOSTabBarItem:

            IOSTabBarItemIcon:
                icon: "magnify"
"""


class TestIOSTabBarTap(MDApp):
    switches = []

    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.tap_tabs, 1)

    def tap_tabs(self, *args):
        for tab_bar in self.root.children:
            tab = tab_bar.get_tab_items()[1]
            assert tab_bar.current_item is not tab
            self.switches.clear()

            touch = UnitTestTouch(*tab.center)
            touch.touch_down()
            touch.touch_up()
            assert tab_bar.current_item is tab
            assert self.switches == [(tab_bar, tab, 1)]

        self.stop()


if __name__ == "__main__":
    TestIOSTabBarTap().run()
