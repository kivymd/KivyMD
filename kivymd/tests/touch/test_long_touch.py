"""
Test that a long touch is only fired while the finger is on the widget, also
if the widget isn't told that the finger was lifted.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.tests.common import UnitTestTouch
from kivy.uix.widget import Widget

from kivymd.app import MDApp
from kivymd.uix.behaviors import TouchBehavior
from kivymd.uix.boxlayout import MDBoxLayout


class LongTouchWidget(TouchBehavior, Widget):
    long_touches = 0

    def on_long_touch(self, *args):
        self.long_touches += 1


class TestLongTouch(MDApp):
    def build(self):
        self.held = LongTouchWidget(size_hint_x=None)
        self.moved_away = LongTouchWidget(size_hint_x=None)
        self.lifted = LongTouchWidget(size_hint_x=None)
        self.removed = LongTouchWidget(size_hint_x=None)

        root = MDBoxLayout(
            self.held,
            self.moved_away,
            self.lifted,
            self.removed,
            size_hint_y=0.5,
        )
        # The widgets don't get this event. A screen manager does the same
        # while it changes the screen.
        root.bind(on_touch_up=lambda *args: True)
        return root

    def on_start(self):
        Clock.schedule_once(self.touch_widgets, 1)

    def touch_widgets(self, *args):
        self.touch_down(self.held)
        touch = self.touch_down(self.moved_away)
        touch.touch_move(self.moved_away.center_x, self.root.top + 50)
        self.touch_down(self.lifted).touch_up()
        self.touch_down(self.removed)
        self.root.remove_widget(self.removed)

        Clock.schedule_once(self.check_widgets, 1)

    def touch_down(self, widget):
        touch = UnitTestTouch(*widget.center)
        touch.touch_down()
        return touch

    def check_widgets(self, *args):
        assert self.held.long_touches == 1
        assert self.moved_away.long_touches == 0
        assert self.lifted.long_touches == 0
        assert self.removed.long_touches == 0

        self.stop()


if __name__ == "__main__":
    TestLongTouch().run()
