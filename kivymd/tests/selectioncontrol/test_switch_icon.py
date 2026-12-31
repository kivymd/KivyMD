"""
Test that a switch shows the icon of its state after its icons were changed.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.selectioncontrol import MDSwitch


class TestSwitchIcon(MDApp):
    def build(self):
        self.switches = [
            MDSwitch(active=active, icon_active="check", icon_inactive="close")
            for active in (True, False)
        ]
        self.steps = iter(self.get_steps())
        return MDBoxLayout(*self.switches)

    def on_start(self):
        Clock.schedule_interval(lambda dt: next(self.steps, None), 0.5)

    def get_steps(self):
        self.change_icons()
        yield
        self.check_icons("check", "close")

        self.change_icons(icon_active="plus")
        yield
        self.check_icons("plus", "close")

        self.change_icons(icon_inactive="minus")
        yield
        self.check_icons("plus", "minus")

        # The icon changes shortly before the switch.
        for switch in self.switches:
            switch.icon_active = "heart"
            switch.active = not switch.active
        yield
        self.check_icons("minus", "heart")

        self.change_icons(icon_active="", icon_inactive="")
        yield
        self.check_icons("blank", "blank")
        self.stop()

    def change_icons(self, **icons):
        for switch in self.switches:
            for name, icon in icons.items():
                setattr(switch, name, icon)

    def check_icons(self, *icons):
        for switch, icon in zip(self.switches, icons):
            assert switch.ids.thumb.ids.icon.icon == icon


if __name__ == "__main__":
    TestSwitchIcon().run()
