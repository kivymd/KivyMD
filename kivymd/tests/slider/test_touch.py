"""
Test that a tap on a slider changes its value once while the handle slides to
the finger, and that a quick swipe ends where the finger is lifted.
"""

from kivy.clock import Clock
from kivy.lang import Builder
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp

KV = """
MDScreen:

    MDSlider:
        id: slider
        min: 1
        max: 10
        value: 5
        step: 1
        handle_anim_duration: 1
        on_value: app.values.append(self.value)

        MDSliderHandle:

        MDSliderValueLabel:
"""


class TestTouch(MDApp):
    values = []
    positions = []

    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.tap, 1)

    def tap(self, *args):
        self.slider = self.root.ids.slider
        self.handle = self.slider.ids.handle_container
        self.start = self.slider.x + self.slider.padding
        self.end = self.slider.right - self.slider.padding
        self.handle_start = self.handle.x
        self.values.clear()

        touch = UnitTestTouch(self.end, self.slider.center_y)
        touch.touch_down()
        touch.touch_up()
        assert self.values == [10]
        assert self.handle.x == self.handle_start

        self.watcher = Clock.schedule_interval(self.add_position, 0)
        Clock.schedule_once(self.check_tap, 2)

    def add_position(self, *args):
        self.positions.append(self.handle.x)

    def check_tap(self, *args):
        self.watcher.cancel()
        assert self.values == [10]
        assert self.positions == sorted(self.positions)
        assert self.handle.center_x == self.slider.value_pos[0]
        assert any(
            self.handle_start < x < self.handle.x for x in self.positions
        )

        touch = UnitTestTouch(self.end, self.slider.center_y)
        touch.touch_down()
        touch.touch_move(self.start, self.slider.center_y)
        touch.touch_up()
        Clock.schedule_once(self.check_swipe, 2)

    def check_swipe(self, *args):
        assert self.values == [10, 1]
        assert self.handle.center_x == self.slider.value_pos[0]
        self.stop()


if __name__ == "__main__":
    TestTouch().run()
