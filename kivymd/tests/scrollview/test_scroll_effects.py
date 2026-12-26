"""
Test that a scroll view with another scroll effect can be scrolled, and that
the refresh layout, which has its own effect, can be pulled down.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp

KV = """
MDFloatLayout:

    MDScrollView:
        id: scroll_view
        size_hint_x: 0.5
        effect_cls: "ScrollEffect"

        Widget:
            size_hint_y: None
            height: root.height * 2

    MDScrollViewRefreshLayout:
        id: refresh_layout
        size_hint_x: 0.5
        pos_hint: {"right": 1}
        root_layout: root
        refresh_callback: app.refresh

        Widget:
            size_hint_y: None
            height: root.height * 2
"""


class TestScrollEffects(MDApp):
    refreshes = 0

    def build(self):
        return Builder.load_string(KV)

    def refresh(self):
        self.refreshes += 1

    def on_start(self):
        Clock.schedule_once(self.check_effects, 1)

    def check_effects(self, *args):
        scroll_view = self.root.ids.scroll_view
        self.drag(scroll_view, scroll_view.y + 1, scroll_view.center_y)
        assert 0 < scroll_view.scroll_y < 1

        refresh_layout = self.root.ids.refresh_layout
        self.drag(refresh_layout, refresh_layout.top - 1, refresh_layout.y + 1)
        assert self.refreshes == 1

        self.stop()

    def drag(self, widget, start, end):
        touch = UnitTestTouch(widget.center_x, start)
        touch.touch_down()
        touch.touch_move(widget.center_x, end)
        touch.touch_up()


if __name__ == "__main__":
    TestScrollEffects().run()
