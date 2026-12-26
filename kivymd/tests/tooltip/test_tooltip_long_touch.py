"""
Test that a tooltip on a mobile device opens once with a long touch, and
closes once when the finger is lifted, also beside the widget.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp
from kivymd.uix.button import MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.tooltip import MDTooltip, tooltip

KV = """
MDFloatLayout:

    TooltipTouchButton:
        id: button
        icon: "information"
        pos: 100, 300

        MDTooltipPlain:
            text: "Tooltip of the button"

    TooltipTouchLabel:
        id: label
        text: "Label"
        adaptive_size: True
        pos: 500, 300

        MDTooltipPlain:
            text: "Tooltip of the label"
"""


class TooltipTouchButton(MDTooltip, MDIconButton):
    pass


class TooltipTouchLabel(MDTooltip, MDLabel):
    pass


class TestTooltipLongTouch(MDApp):
    def build(self):
        self.events = []
        self.touches = {}
        self.device_type = tooltip.DEVICE_TYPE
        tooltip.DEVICE_TYPE = "mobile"

        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.touch_widgets, 1)

    def on_stop(self):
        tooltip.DEVICE_TYPE = self.device_type

    def touch_widgets(self, *args):
        for widget in self.root.children:
            widget.bind(on_open=self.lift_finger, on_dismiss=self.wait)
            self.touches[widget] = UnitTestTouch(*widget.center)
            self.touches[widget].touch_down()

    def lift_finger(self, widget):
        self.events.append((widget, "open"))
        touch = self.touches[widget]

        if widget is self.root.ids.label:
            touch.touch_move(widget.center_x, widget.top + 100)

        touch.touch_up()

    def wait(self, widget):
        self.events.append((widget, "dismiss"))
        Clock.unschedule(self.check_closed)
        Clock.schedule_once(self.check_closed, 1)

    def check_closed(self, *args):
        for widget in self.root.children:
            assert self.events.count((widget, "open")) == 1
            assert self.events.count((widget, "dismiss")) == 1
            assert widget._tooltip.parent is None

        self.stop()


if __name__ == "__main__":
    TestTooltipLongTouch().run()
