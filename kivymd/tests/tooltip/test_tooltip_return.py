"""
Test that a tooltip stays on the screen when the mouse returns while it's
closing, and that it doesn't open when the mouse only passes the widget.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.button import MDIconButton
from kivymd.uix.tooltip import MDTooltip, tooltip

KV = """
MDFloatLayout:

    TooltipReturnButton:
        id: returned
        icon: "information"
        pos: 100, 300

        MDTooltipPlain:
            text: "The mouse returns"

    TooltipReturnButton:
        id: passed
        icon: "information"
        pos: 300, 300

        MDTooltipPlain:
            text: "The mouse passes"

    TooltipReturnButton:
        id: delayed
        icon: "information"
        pos: 500, 300
        tooltip_display_delay: 0.5

        MDTooltipPlain:
            text: "The mouse leaves before the delay is over"
"""


class TooltipReturnButton(MDTooltip, MDIconButton):
    def on_open(self):
        MDApp.get_running_app().events.append((self, "open"))

    def on_dismiss(self):
        MDApp.get_running_app().events.append((self, "dismiss"))


class TestTooltipReturn(MDApp):
    def build(self):
        self.events = []
        self.device_type = tooltip.DEVICE_TYPE
        tooltip.DEVICE_TYPE = "desktop"
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.enter, 1)

    def on_stop(self):
        tooltip.DEVICE_TYPE = self.device_type

    def enter(self, *args):
        self.delayed, self.passed, self.returned = self.root.children

        for widget in self.root.children:
            widget.dispatch("on_enter")

        self.passed.dispatch("on_leave")
        # The delay ends 0.7 seconds after the mouse has entered.
        Clock.schedule_once(lambda dt: self.delayed.dispatch("on_leave"), 0.4)
        self.returned.bind(on_open=self.leave)

    def leave(self, *args):
        self.returned.unbind(on_open=self.leave)
        # The first one after a click, the second one from the mouse.
        self.returned.dispatch("on_leave")
        self.returned.dispatch("on_leave")
        Clock.schedule_once(lambda dt: self.returned.dispatch("on_enter"), 0.1)
        Clock.schedule_once(self.check_tooltips, 1.5)

    def check_tooltips(self, *args):
        assert self.events == [
            (self.returned, "open"),
            (self.returned, "dismiss"),
            (self.returned, "open"),
        ]
        assert self.returned._tooltip.parent
        assert self.returned._tooltip.scale_value_x == 1

        self.returned.remove_tooltip()
        self.stop()


if __name__ == "__main__":
    TestTooltipReturn().run()
