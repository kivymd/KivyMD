"""
Test that the time pickers show and return the time they are set to, also if
the locale has no names for AM/PM (`time.strftime("%p")` is empty).
"""

import datetime
from unittest import mock

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.pickers import (
    MDTimePickerDialHorizontal,
    MDTimePickerDialVertical,
    MDTimePickerInput,
)
from kivymd.uix.screen import MDScreen

TIMES = {
    datetime.time(0, 7): ["12", "07", "am"],
    datetime.time(9, 45): ["09", "45", "am"],
    datetime.time(12, 5): ["12", "05", "pm"],
    datetime.time(15, 30): ["03", "30", "pm"],
}


class TestTimePickerSetTime(MDApp):
    def build(self):
        self.pickers = [
            MDTimePickerInput(),
            MDTimePickerDialVertical(),
            MDTimePickerDialHorizontal(),
        ]
        return MDScreen()

    def on_start(self):
        Clock.schedule_once(self.check_pickers, 0.5)

    def check_pickers(self, *args):
        for name in ("PM", ""):
            with mock.patch("time.strftime", return_value=name):
                for picker in self.pickers:
                    for time, shown in TIMES.items():
                        picker.set_time(time)
                        fields = picker._time_input.get_time()
                        assert [*fields, picker.am_pm] == shown
                        assert picker.time == time

        self.stop()


if __name__ == "__main__":
    TestTimePickerSetTime().run()
