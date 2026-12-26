"""
Test that a navigation rail shows its active item, no matter how the item was
activated: with a tap, from the start or from the code.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.lang import Builder
from kivy.metrics import dp

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.navigationrail import (
    MDNavigationRail,
    MDNavigationRailItem,
    MDNavigationRailItemIcon,
    MDNavigationRailItemLabel,
)

KV = """
MDNavigationRail:
    type: "{}"

    MDNavigationRailItem:
        active: {}

        MDNavigationRailItemIcon:
            icon: "folder-outline"

        MDNavigationRailItemLabel:
            text: "Files"

    MDNavigationRailItem:

        MDNavigationRailItemIcon:
            icon: "bookmark-outline"

        MDNavigationRailItemLabel:
            text: "Bookmark"
"""

INDICATOR_HEIGHT = {"selected": dp(32), "labeled": dp(32), "unselected": dp(56)}


class TestNavigationRailActiveItem(MDApp):
    def build(self):
        self.rails = {
            rail_type: {
                "tap": Builder.load_string(KV.format(rail_type, False)),
                "active in kv": Builder.load_string(KV.format(rail_type, True)),
                "tap (Python)": self.get_rail(rail_type),
                "second tap": self.get_rail(rail_type),
                "active in Python": self.get_rail(rail_type, active=True),
                "active later": self.get_rail(rail_type),
                "set_active_item": self.get_rail(rail_type),
                "other type first": self.get_rail(
                    "labeled" if rail_type == "selected" else "selected",
                    active=True,
                ),
                "filled later": MDNavigationRail(
                    MDNavigationRailItem(active=True),
                    MDNavigationRailItem(),
                    type=rail_type,
                ),
            }
            for rail_type in INDICATOR_HEIGHT
        }
        return MDBoxLayout(
            *[rail for rails in self.rails.values() for rail in rails.values()]
        )

    def get_rail(self, rail_type, **kwargs):
        return MDNavigationRail(
            MDNavigationRailItem(
                MDNavigationRailItemIcon(icon="folder-outline"),
                MDNavigationRailItemLabel(text="Files"),
                **kwargs,
            ),
            MDNavigationRailItem(
                MDNavigationRailItemIcon(icon="bookmark-outline"),
                MDNavigationRailItemLabel(text="Bookmark"),
            ),
            type=rail_type,
        )

    def on_start(self):
        self.events = []

        for rails in self.rails.values():
            rail = rails["set_active_item"]
            rail.set_active_item(rail.get_items()[1])
            rails["tap"].get_items()[0].dispatch("on_release")

            item = rails["second tap"].get_items()[1]
            item.bind(active=lambda _, value: self.events.append(value))
            item.dispatch("on_release")

        # The animations take 0.2 seconds.
        self.steps = 0
        Clock.schedule_interval(self.next_step, 0.06)

    def next_step(self, *args):
        self.steps += 1

        if self.steps == 10:
            self.activate_items()
        elif self.steps == 20:
            self.check_items()
            self.stop()
            return False

    def activate_items(self):
        for rail_type, rails in self.rails.items():
            for name in ("tap", "tap (Python)", "second tap"):
                rails[name].get_items()[1].dispatch("on_release")

            rails["active later"].get_items()[1].active = True
            rails["other type first"].type = rail_type

            for item in rails["filled later"].get_items():
                item.add_widget(MDNavigationRailItemIcon(icon="folder-outline"))
                item.add_widget(MDNavigationRailItemLabel(text="Files"))

    def check_items(self):
        # Both taps on the same item were reported.
        assert self.events == [True, True] * len(self.rails), self.events

        # Update the canvas rules.
        Builder.sync()

        for rail_type, rails in self.rails.items():
            for name, rail in rails.items():
                inactive_item, active_item = rail.get_items()
                self.check_item(active_item, True, rail_type, name)
                self.check_item(inactive_item, False, rail_type, name)

    def check_item(self, item, active, rail_type, name):
        label, icon = item.children
        color, indicator = [
            instruction
            for instruction in icon.canvas.before.children
            if isinstance(instruction, (Color, RoundedRectangle))
        ]
        label_visible = rail_type == "labeled" or (
            rail_type == "selected" and active
        )
        message = (rail_type, name, active)

        assert item.active is active, message
        assert item.spacing == dp(8 if rail_type == "selected" else 16), message
        assert label.scale_value_y == int(label_visible), message

        # Only this type moves the items to make room for the label.
        assert label.height == (
            label.texture_size[1] if rail_type == "selected" and active else 0
        ), message

        if active:
            width, height = indicator.size
            assert abs(width - dp(56)) <= dp(1), message
            assert height == INDICATOR_HEIGHT[rail_type], message
            assert color.rgba == self.theme_cls.secondaryContainerColor, message
            assert label.color == self.theme_cls.onSurfaceColor, message
        else:
            assert color.a == 0, message
            assert label.color == self.theme_cls.onSurfaceVariantColor, message


if __name__ == "__main__":
    TestNavigationRailActiveItem().run()
