"""
Test that the input date picker shows and returns the date passed to the
constructor.
"""

from datetime import date

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.pickers import MDModalInputDatePicker
from kivymd.uix.screen import MDScreen

TODAY = date.today()

DATES = [
    ({}, TODAY),
    ({"year": 2020, "month": 2, "day": 29}, date(2020, 2, 29)),
    ({"year": 2026, "month": 12, "day": 31}, date(2026, 12, 31)),
    # The parts that are not passed come from today.
    ({"year": 2024}, TODAY.replace(year=2024)),
    ({"month": 1}, TODAY.replace(month=1)),
    ({"day": 15}, TODAY.replace(day=15)),
    # There is no February 30, so today is shown.
    ({"year": 2021, "month": 2, "day": 30}, TODAY),
]

DATE_FORMATS = {
    "dd/mm/yyyy": "%d/%m/%Y",
    "mm/dd/yyyy": "%m/%d/%Y",
    "yyyy/mm/dd": "%Y/%m/%d",
}


class TestDatePickerInputDate(MDApp):
    def build(self):
        return MDScreen()

    def on_start(self):
        self.pickers = []

        for date_format in DATE_FORMATS:
            for kwargs, selected_date in DATES:
                picker = MDModalInputDatePicker(
                    date_format=date_format, **kwargs
                )
                picker.open()
                self.pickers.append((picker, selected_date))

        self.range_picker = MDModalInputDatePicker(
            mode="range", year=2020, month=2, day=29
        )
        self.range_picker.open()

        Clock.schedule_once(self.check_pickers, 1)

    def check_pickers(self, *args):
        for picker, selected_date in self.pickers:
            field = picker.ids.input_date_field
            assert field.text == selected_date.strftime(
                DATE_FORMATS[picker.date_format]
            )
            assert not field.error
            assert picker.get_date() == [selected_date]
            assert picker._current_month_name == (
                f"{selected_date:%a, %b} {selected_date.day}"
            )
            picker.dismiss()

        # Both fields of a range stay empty.
        assert self.range_picker.get_date() == []
        self.range_picker.dismiss()

        self.stop()


if __name__ == "__main__":
    TestDatePickerInputDate().run()
