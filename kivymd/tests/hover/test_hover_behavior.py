"""
Test that the widgets under the mouse are found, although not every widget is
asked about each mouse movement.

The mouse moves to widgets in layouts that change the coordinates of their
children, to widgets with their own methods and to a widget that gets under the
mouse because of the `on_enter` event of another one. The test also verifies
that the window has one listener for all widgets and that removed widgets
aren't kept in memory.

The application is stopped automatically after successful verification.
"""

import gc
import weakref

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.uix.widget import Widget

from kivymd.app import MDApp
from kivymd.uix.behaviors import HoverBehavior

KV = """
<Box>:
    size_hint: None, None
    size: 40, 40


MDFloatLayout:

    MDRelativeLayout:
        size_hint: None, None
        size: 200, 100
        pos: 20, 20

        Box:
            id: relative_layout
            pos: 10, 10

        MDRelativeLayout:
            size_hint: None, None
            size: 100, 80
            pos: 90, 10

            Box:
                id: nested_layout
                pos: 30, 30

    MDScrollView:
        size_hint: None, None
        size: 100, 200
        pos: 250, 20
        scroll_y: .5

        MDBoxLayout:
            id: scroll_view
            orientation: "vertical"
            adaptive_height: True

    Scatter:
        size_hint: None, None
        size: 100, 100
        pos: 400, 20

        Box:
            id: scatter
            pos: 30, 30

    WideBox:
        id: wide
        pos: 100, 300

    CountingBox:
        id: counting
        pos: 200, 300

    MDRelativeLayout:
        id: moved_layout
        size_hint: None, None
        size: 100, 50
        pos: 500, 300

        Box:
            pos: 50, 0

    Box:
        id: moving
        pos: 300, 300
        on_enter: moved_layout.pos = self.pos
"""


class Box(HoverBehavior, Widget):
    pass


class WideBox(Box):
    def is_mouse_inside_widget(self, pos):
        x, y = self.to_window(*self.pos)
        return x - 20 <= pos[0] <= x + 60 and y <= pos[1] <= y + 40


class CountingBox(Box):
    count = 0

    def on_mouse_update(self, *args):
        super().on_mouse_update(*args)
        self.count += 1


class TestHoverBehavior(MDApp):
    def build(self):
        root = Builder.load_string(KV)
        for _ in range(20):
            root.ids.scroll_view.add_widget(Box())
        root.ids.moved_layout.add_widget(Box())
        return root

    def move_mouse(self, widget, x=5, y=5):
        """Returns the widgets that are hovered after the mouse moved."""

        left, bottom = widget.to_window(*widget.pos)
        Window.mouse_pos = (left + x, bottom + y)
        return {
            widget
            for widget in self.root.walk()
            if isinstance(widget, HoverBehavior) and widget.hovering
        }

    def check_layouts(self):
        ids = self.root.ids
        for box in (
            ids.relative_layout,
            ids.nested_layout,
            ids.scatter,
            ids.scroll_view.children[8],
            ids.scroll_view.children[11],
        ):
            assert self.move_mouse(box) == {box}
            assert box.hover_visible

    def check_own_methods(self):
        ids = self.root.ids
        assert self.move_mouse(ids.wide, x=-15) == {ids.wide}

        count = ids.counting.count
        assert self.move_mouse(ids.scatter) == {ids.scatter}
        assert ids.counting.count == count + 1

    def check_moved_widget(self):
        ids = self.root.ids
        box = ids.moved_layout.children[0]
        assert self.move_mouse(ids.moving) == {ids.moving, box}

    def check_memory(self):
        listeners = len(Window.get_property_observers("mouse_pos"))
        box = Box()
        assert len(Window.get_property_observers("mouse_pos")) == listeners

        reference = weakref.ref(box)
        del box
        gc.collect()
        assert reference() is None

    def check(self, *args):
        self.check_layouts()
        self.check_own_methods()
        self.check_moved_widget()
        self.check_memory()
        self.stop()

    def on_start(self):
        # Timers also count the time the application took to start, so this one
        # is created in the first frame.
        Clock.schedule_once(lambda dt: Clock.schedule_once(self.check, 1.2))


if __name__ == "__main__":
    TestHoverBehavior().run()
