"""
Test that the time pickers show and return the time passed to the constructor.
"""

import datetime

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.pickers import (
    MDTimePickerDialHorizontal,
    MDTimePickerDialVertical,
    MDTimePickerInput,
)
from kivymd.uix.screen import MDScreen

TIMES = [
    ({}, datetime.time(0, 0), ["12", "00", "am"]),
    ({"hour": "0", "minute": "30"}, datetime.time(0, 30), ["12", "30", "am"]),
    ({"hour": "9", "minute": "45"}, datetime.time(9, 45), ["09", "45", "am"]),
    ({"hour": "12", "minute": "30"}, datetime.time(12, 30), ["12", "30", "pm"]),
    ({"hour": "13", "minute": "30"}, datetime.time(13, 30), ["01", "30", "pm"]),
    ({"hour": "12", "am_pm": "am"}, datetime.time(0, 0), ["12", "00", "am"]),
    ({"hour": "12", "am_pm": "pm"}, datetime.time(12, 0), ["12", "00", "pm"]),
]


class TestTimePickerInit(MDApp):
    def build(self):
        return MDScreen()

    def on_start(self):
        self.pickers = []

        for picker_class in (
            MDTimePickerInput,
            MDTimePickerDialVertical,
            MDTimePickerDialHorizontal,
        ):
            for kwargs, time, shown in TIMES:
                picker = picker_class(**kwargs)
                picker.open()
                self.pickers.append((picker, time, shown))

        Clock.schedule_once(self.check_pickers, 1)

    def check_pickers(self, *args):
        for picker, time, shown in self.pickers:
            assert picker.time == time
            assert [*picker._time_input.get_time(), picker.am_pm] == shown
            assert picker._am_pm_selector.selected == picker.am_pm
            picker.dismiss()

        self.stop()


if __name__ == "__main__":
    TestTimePickerInit().run()
