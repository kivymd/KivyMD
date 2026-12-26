"""
Test that MDExtendedFabButton looks like the state that was set last, also if
the state changes while the button is still moving.

The test first expands and collapses the button slowly to find out how it has
to look. After that, it changes the state several times in quick succession.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp

KV = """
MDScreen:

    MDExtendedFabButton:
        id: button
        pos_hint: {"center_x": .5, "center_y": .5}

        MDExtendedFabButtonIcon:
            icon: "pencil-outline"

        MDExtendedFabButtonText:
            id: text
            text: "Compose"
"""


class TestExtendedFabQuickTaps(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def get_look(self):
        return round(self.root.ids.button.width), self.root.ids.text.opacity

    def change_states(self, *states, pause=0.05):
        for state in states:
            self.root.ids.button.fab_state = state
            yield pause

        # At least 0.6 seconds and 10 frames, also on a slow computer.
        for _ in range(10):
            yield 0.06

    def play(self):
        button = self.root.ids.button
        look = {}

        for state in ("expand", "collapse"):
            yield from self.change_states(state)
            look[state] = self.get_look()

        assert look["expand"][0] > look["collapse"][0]
        assert look["expand"][1] == 1
        assert look["collapse"][1] == 0

        for show_duration, hide_duration, pause, states in (
            (0.3, 0.2, 0.05, ("expand", "collapse")),
            (0.3, 0.2, 0.05, ("expand", "collapse", "expand")),
            # The earlier movement would take longer than the last one.
            (0.1, 0.4, 0.05, ("collapse", "expand")),
            (0.9, 0.02, 0.3, ("collapse", "expand", "collapse")),
        ):
            button.show_duration = show_duration
            button.hide_duration = hide_duration
            yield from self.change_states(*states, pause=pause)
            assert self.get_look() == look[states[-1]], states

    def next_step(self, *args):
        delay = next(self.steps, None)

        if delay is None:
            self.stop()
        else:
            Clock.schedule_once(self.next_step, delay)

    def on_start(self):
        self.steps = self.play()
        # Wait for the first frame.
        Clock.schedule_once(lambda x: Clock.schedule_once(self.next_step, 0.2))


if __name__ == "__main__":
    TestExtendedFabQuickTaps().run()
