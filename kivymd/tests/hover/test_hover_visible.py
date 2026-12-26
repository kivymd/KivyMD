"""
Test that a widget reacts to the mouse where it's visible: up to the edge of a
`ScrollView`, after another widget on it is gone, and until the mouse leaves
the window or the widget is removed.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.uix.widget import Widget

from kivymd.app import MDApp
from kivymd.uix.behaviors import HoverBehavior

KV = """
MDFloatLayout:

    MDScrollView:
        size_hint: None, None
        size: 100, 100
        pos: 50, 50
        scroll_y: 0

        MDBoxLayout:
            orientation: "vertical"
            size_hint_y: None
            height: 200

            Widget:

            HoverBox:
                id: box
                size_hint_y: None
                height: 40

            Widget:
                size_hint_y: None
                height: 80

    MDFloatLayout:
        size_hint: None, None
        size: 100, 40
        pos: 300, 50

        HoverBox:
            id: high_box
            size_hint: None, None
            size: 40, 80
            pos: 330, 50
"""


class HoverBox(HoverBehavior, Widget):
    active = False

    def on_enter(self):
        self.active = True

    def on_leave(self):
        self.active = False


class TestHoverVisible(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def is_active(self, box, x, y):
        """Moves the mouse and returns whether the widget is active then."""

        Window.mouse_pos = (x, y)
        return box.active

    def check_scroll_view(self):
        """The lower half of the box, from 130 to 150, is visible."""

        box = self.root.ids.box
        places = list(range(101, 200, 2))

        for y in places + places[::-1]:
            assert self.is_active(box, 100, y) == (130 < y < 150), y

    def check_high_box(self):
        """The upper half is outside the parent, but it isn't cut off."""

        box = self.root.ids.high_box
        assert not self.is_active(box, 350, 110)
        assert self.is_active(box, 350, 70)
        assert self.is_active(box, 350, 110)
        assert not self.is_active(box, 350, 140)

    def check_cover(self):
        box = self.root.ids.box
        cover = Widget(size=(200, 200))
        Window.add_widget(cover)
        assert not self.is_active(box, 100, 140)

        Window.remove_widget(cover)
        assert self.is_active(box, 100, 141)

        # A tooltip can be on the widget it belongs to.
        Window.add_widget(cover)
        assert self.is_active(box, 100, 140)
        Window.remove_widget(cover)

    def check_window(self):
        box = self.root.ids.box
        assert self.is_active(box, 100, 140)

        Window.dispatch("on_cursor_leave")
        assert not box.active

    def check_removed_widget(self):
        box = self.root.ids.box
        assert self.is_active(box, 100, 141)

        self.root.clear_widgets()
        assert not self.is_active(box, 100, 140)

    def check(self, *args):
        self.check_scroll_view()
        self.check_high_box()
        self.check_cover()
        self.check_window()
        self.check_removed_widget()
        self.stop()

    def on_start(self):
        # Timers also count the time the application took to start, so this one
        # is created in the first frame.
        Clock.schedule_once(lambda dt: Clock.schedule_once(self.check, 1.2))


if __name__ == "__main__":
    TestHoverVisible().run()
