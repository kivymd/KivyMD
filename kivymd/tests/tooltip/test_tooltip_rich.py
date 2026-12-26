"""
Test that a rich tooltip opens and closes once, and that a plain tooltip
without a text doesn't open.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.button import MDIconButton
from kivymd.uix.tooltip import MDTooltip

KV = """
MDFloatLayout:

    TooltipTestButton:
        id: rich_button
        icon: "information"
        pos: 100, 300

        MDTooltipRich:
            id: rich

            MDTooltipRichSubhead:
                text: "Subhead"

            MDTooltipRichSupportingText:
                text: "Supporting text"

    TooltipTestButton:
        id: empty_button
        icon: "information"
        pos: 600, 300

        MDTooltipPlain:
            id: empty
"""


class TooltipTestButton(MDTooltip, MDIconButton):
    pass


class TestTooltipRich(MDApp):
    times_closed = 0

    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        button = self.root.ids.rich_button
        button.bind(on_open=self.close_rich, on_dismiss=self.open_empty)
        button.dispatch("on_enter")

    def close_rich(self, button):
        rich = self.root.ids.rich
        assert rich.parent is Window

        # The mouse is on the tooltip, like after a click on its button.
        Window.mouse_pos = rich.center
        rich.dismiss()

    def open_empty(self, button):
        self.times_closed += 1
        self.root.ids.empty_button.dispatch("on_enter")
        Clock.schedule_once(self.move_mouse)
        Clock.schedule_once(self.check_closed, 1)

    def move_mouse(self, dt):
        Window.mouse_pos = (1, 1)

    def check_closed(self, dt):
        assert self.times_closed == 1
        assert self.root.ids.rich.parent is None
        assert self.root.ids.empty.parent is None

        self.stop()


TestTooltipRich().run()
