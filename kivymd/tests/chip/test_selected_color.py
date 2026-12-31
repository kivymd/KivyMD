"""
Test that a chip gets its own background color back when it is not marked any
more.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.chip import MDChip, MDChipText

NORMAL_COLOR = [0, 1, 0, 1]
SELECTED_COLOR = [1, 0, 0, 1]


class TestSelectedColor(MDApp):
    def build(self):
        self.chips = [
            MDChip(
                MDChipText(text="Chip"),
                type="filter",
                active=active,
                theme_bg_color="Custom",
                md_bg_color=NORMAL_COLOR,
                selected_color=SELECTED_COLOR,
            )
            for active in (True, False)
        ]
        self.steps = iter(self.get_steps())
        return MDBoxLayout(*self.chips)

    def on_start(self):
        # The color changes 0.7 seconds after the state.
        Clock.schedule_interval(lambda dt: next(self.steps, None), 1.5)

    def get_steps(self):
        yield
        self.check_colors(SELECTED_COLOR, NORMAL_COLOR)

        self.change_state()
        yield
        self.check_colors(NORMAL_COLOR, SELECTED_COLOR)

        self.change_state()
        yield
        self.check_colors(SELECTED_COLOR, NORMAL_COLOR)

        # Two changes, the second one before the color has changed.
        self.change_state()
        self.change_state()
        yield
        self.check_colors(SELECTED_COLOR, NORMAL_COLOR)

        self.change_state()
        yield
        self.check_colors(NORMAL_COLOR, SELECTED_COLOR)
        self.stop()

    def change_state(self):
        for chip in self.chips:
            chip.active = not chip.active

    def check_colors(self, *colors):
        for chip, color in zip(self.chips, colors):
            assert [round(value, 2) for value in chip.md_bg_color] == color


if __name__ == "__main__":
    TestSelectedColor().run()
