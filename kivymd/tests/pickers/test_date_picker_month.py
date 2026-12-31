"""
Test that the date pickers show the name of the month that is on display, and
that they keep this month when another year is selected.
"""

from datetime import date

from kivy.clock import Clock
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp
from kivymd.uix.pickers import MDDockedDatePicker, MDModalDatePicker
from kivymd.uix.screen import MDScreen


class TestDatePickerMonth(MDApp):
    def build(self):
        return MDScreen()

    def on_start(self):
        self.docked = MDDockedDatePicker(year=2026, month=12, day=31)
        self.docked_range = MDDockedDatePicker(
            mode="range",
            year=2026,
            month=12,
            min_date=date(2026, 12, 7),
            max_date=date(2026, 12, 9),
        )
        self.modal = MDModalDatePicker(year=2026, month=12, day=31)
        self.check(self.docked, "Dec", 2026, days=31)
        self.check(self.docked_range, "Dec", 2026, days=31)

        self.steps = [
            self.show_next_month,
            self.check_next_month,
            self.show_previous_month,
            self.show_previous_month,
            self.check_previous_month,
            self.select_month,
            self.open_modal,
            self.open_years,
            self.select_year,
            self.check_year,
            self.stop,
        ]
        self.ticks = 0
        Clock.schedule_interval(self.next_tick, 0.06)

    def next_tick(self, *args):
        self.ticks += 1

        # Give the animations between two steps enough frames.
        if self.ticks % 10 == 0:
            self.steps.pop(0)()

        return bool(self.steps)

    def check(self, picker, month_name, year, days):
        assert picker.ids.month_selection_items.text == month_name
        assert picker.ids.year_selection_items.text == str(year)
        shown_days = [day.text for day in picker._calendar_list if day.text]
        assert shown_days == [str(day) for day in range(1, days + 1)]

    def tap_chevron(self, name):
        for picker in (self.docked, self.docked_range):
            picker.ids.month_selection_items.ids[name].dispatch("on_release")

        self.modal.ids.year_selection_items.ids[name].dispatch("on_release")

    def show_next_month(self):
        self.tap_chevron("chevron_right")

    def check_next_month(self):
        self.check(self.docked, "Jan", 2027, days=31)
        self.check(self.docked_range, "Jan", 2027, days=31)
        assert self.modal._current_full_month_name == "January 2027"
        # The selected date is still the same.
        assert self.docked.get_date() == [date(2026, 12, 31)]
        assert self.modal._current_month_name == "Thu, Dec 31"

    def show_previous_month(self):
        self.tap_chevron("chevron_left")

    def check_previous_month(self):
        self.check(self.docked, "Nov", 2026, days=30)
        self.check(self.docked_range, "Nov", 2026, days=30)
        assert self.modal._current_full_month_name == "November 2026"

    def select_month(self):
        self.docked.update_calendar(2028, 2)
        self.check(self.docked, "Feb", 2028, days=29)

        # Selecting a day on display doesn't change the month.
        self.docked.set_selected_widget(self.docked._calendar_list[1])
        self.check(self.docked, "Feb", 2028, days=29)
        assert self.docked.get_date() == [date(2028, 2, 1)]

    def open_modal(self):
        self.modal.min_year = 2020
        self.modal.open()

    def open_years(self):
        self.modal.ids.year_selection_items.dispatch("on_open_menu")

    def select_year(self):
        years = self.modal.ids.year_selection_layout.children[0]
        item = next(item for item in years.children if item.text == "2027")
        touch = UnitTestTouch(*item.to_window(*item.center))
        touch.touch_down()
        touch.touch_up()

    def check_year(self):
        assert self.modal._current_full_month_name == "November 2027"
        assert self.modal.get_date() == [date(2026, 12, 31)]
        self.modal.dismiss()


if __name__ == "__main__":
    TestDatePickerMonth().run()
