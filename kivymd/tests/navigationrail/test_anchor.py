"""
Test that the items of a navigation rail are where its `anchor` says: for every
type, with and without buttons, from the start and after changes.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.metrics import dp

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.navigationrail import (
    MDNavigationRail,
    MDNavigationRailFabButton,
    MDNavigationRailItem,
    MDNavigationRailItemIcon,
    MDNavigationRailItemLabel,
    MDNavigationRailMenuButton,
)

# The distance between the upper edge of the rail and its first item.
TOP = {
    "no button": {"selected": 12, "labeled": 12, "unselected": 24},
    "menu": {"selected": 134, "labeled": 134, "unselected": 134},
    "fab": {"selected": 160, "labeled": 160, "unselected": 160},
    "menu and fab": {"selected": 208, "labeled": 208, "unselected": 208},
}


class TestNavigationRailAnchor(MDApp):
    def build(self):
        self.cases = [
            (anchor, rail_type, buttons)
            for anchor in ("top", "center", "bottom")
            for rail_type in ("selected", "labeled", "unselected")
            for buttons in TOP
        ]
        self.rails = [
            MDNavigationRail(
                *self.get_buttons(buttons),
                *self.get_items(5),
                anchor=anchor,
                type=rail_type,
            )
            for anchor, rail_type, buttons in self.cases
        ]
        # These rails get everything else later.
        self.changed_rails = [
            MDNavigationRail(
                *self.get_items(2),
                anchor="center" if anchor == "top" else "top",
                type="labeled" if rail_type == "selected" else "selected",
            )
            for anchor, rail_type, buttons in self.cases
        ]
        return MDBoxLayout(*self.rails, *self.changed_rails)

    def get_items(self, count):
        return [
            MDNavigationRailItem(
                MDNavigationRailItemIcon(icon="folder-outline"),
                MDNavigationRailItemLabel(text="Files"),
            )
            for _ in range(count)
        ]

    def get_buttons(self, buttons):
        if "menu" in buttons:
            yield MDNavigationRailMenuButton(icon="menu")
        if "fab" in buttons:
            yield MDNavigationRailFabButton(icon="home")

    def on_start(self):
        self.steps = 0
        Clock.schedule_interval(self.next_step, 0.06)

    def next_step(self, *args):
        self.steps += 1

        if self.steps == 5:
            self.change_rails()
        elif self.steps == 10:
            self.check_rails(self.rails)
            self.check_rails(self.changed_rails)
            self.stop()
            return False

    def change_rails(self):
        for case, rail in zip(self.cases, self.changed_rails):
            anchor, rail_type, buttons = case
            rail.anchor = anchor
            rail.type = rail_type

            for widget in (*self.get_items(3), *self.get_buttons(buttons)):
                rail.add_widget(widget)

    def check_rails(self, rails):
        for case, rail in zip(self.cases, rails):
            anchor, rail_type, buttons = case
            box = rail.ids.box_items

            if anchor == "top":
                expected_y = (
                    rail.height - dp(TOP[buttons][rail_type]) - box.height
                )
            elif anchor == "center":
                expected_y = (rail.height - box.height) / 2
            else:
                expected_y = dp(56)

            assert len(rail.get_items()) == 5, case
            assert box.height > dp(120), case
            assert abs(box.y - expected_y) < 1, (case, box.y, expected_y)


if __name__ == "__main__":
    TestNavigationRailAnchor().run()
