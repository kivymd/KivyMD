"""
Test that a slider with a step draws one point at each place where its handle
can stop, and that its label shows the decimals of the step.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.slider import MDSlider, MDSliderHandle, MDSliderValueLabel

CASES = (
    # min, max, step, value, label
    (0, 100, 10, 50, "50"),
    (50, 100, 10, 70, "70"),
    (-10, 10, 5, 0, "0"),
    (-20, 0, 5, -10, "-10"),
    (0, 1, 0.1, 0.5, "0.5"),
    (0, 5, 0.25, 2, "2.00"),
    (0, 95, 10, 50, "50"),  # the last stop is at 95
    (0, 93, 10, 50, "50"),  # the last stop is at 90
    (1, 10, 0, 5.5, "5"),  # without points
    (0, 10000, 1, 5000, "5000"),  # the points would touch each other
)


class TestStep(MDApp):
    def build(self):
        self.sliders = [
            MDSlider(
                MDSliderHandle(),
                MDSliderValueLabel(),
                min=min_value,
                max=max_value,
                step=step,
                value=value,
                orientation=orientation,
            )
            for orientation in ("horizontal", "vertical")
            for min_value, max_value, step, value, label in CASES
        ]
        middle = len(CASES)

        return MDBoxLayout(
            MDBoxLayout(*self.sliders[:middle], orientation="vertical"),
            MDBoxLayout(*self.sliders[middle:]),
        )

    def on_start(self):
        # Timers also count the time the application took to start, so this one
        # is created in the first frame.
        Clock.schedule_once(
            lambda dt: Clock.schedule_once(self.check_sliders, 1)
        )

    def check_sliders(self, *args):
        for slider, case in zip(self.sliders, CASES * 2):
            assert slider._value_label.text == case[-1], case
            self.check_points(slider)

        slider = self.sliders[0]
        slider.step = 25
        self.check_points(slider)
        slider.max = 200
        self.check_points(slider)
        self.stop()

    def check_points(self, slider):
        """Compares the points with all places where the handle stops."""

        axis = 0 if slider.orientation == "horizontal" else 1
        points = slider._inactive_points + slider._active_points
        points = sorted(round(point, 1) for point in points[axis::2])
        stops = set()

        if slider.step and slider.max < 1000:
            value = slider.value

            for i in range(501):
                slider.value_normalized = i / 500
                stops.add(round(slider.value_pos[axis], 1))

            slider.value = value

        assert points == sorted(stops), (points, sorted(stops))


if __name__ == "__main__":
    TestStep().run()
