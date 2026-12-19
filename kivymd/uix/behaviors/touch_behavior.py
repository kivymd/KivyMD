"""
Behaviors/Touch
===============

.. rubric:: Provides easy access to events.

The following events are available:

- on_long_touch
- on_double_tap
- on_triple_tap

Usage
-----

.. code-block:: python

    from kivy.lang import Builder
    from kivy.properties import StringProperty

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import TouchBehavior
    from kivymd.uix.button import MDButton

    KV = '''
    <TouchBehaviorButton>
        style: "elevated"

        MDButtonText:
            text: root.text


    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor

        TouchBehaviorButton:
            text: "TouchBehavior"
            pos_hint: {"center_x": .5, "center_y": .5}
    '''


    class TouchBehaviorButton(MDButton, TouchBehavior):
        text = StringProperty()

        def on_long_touch(self, *args):
            print("<on_long_touch> event")

        def on_double_tap(self, *args):
            print("<on_double_tap> event")

        def on_triple_tap(self, *args):
            print("<on_triple_tap> event")


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()
"""

__all__ = ("TouchBehavior",)

from kivy.clock import Clock
from kivy.config import Config
from kivy.properties import NumericProperty

_TRIPLE_TAP_DELAY = Config.getint("postproc", "triple_tap_time") / 1000.0


class TouchBehavior:
    """
    Mixin behavior that dispatches :meth:`on_long_touch`,
    :meth:`on_double_tap`, and :meth:`on_triple_tap` events for touches
    starting within the widget bounds while it is enabled.

    Double-tap dispatch is delayed by Kivy's ``triple_tap_time`` window so
    that a triple tap suppresses the preceding double-tap event.
    """

    duration_long_touch = NumericProperty(0.4)
    """
    Time for a long touch.

    :attr:`duration_long_touch` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.4`.
    """

    def __init__(self, **kwargs):
        self._touch_events = None
        self._double_tap_event = None

        super().__init__(**kwargs)

        self.bind(
            on_touch_down=self.create_clock, on_touch_up=self.delete_clock
        )

    def create_clock(self, widget, touch, *args) -> None:
        """
        Schedules a long-touch event and dispatches double/triple tap events
        when the touch starts inside the widget and the widget is enabled.
        """

        if not self.disabled and self.collide_point(touch.x, touch.y):
            if self._touch_events is None:
                self._touch_events = {}

            if touch.uid not in self._touch_events:
                self._touch_events[touch.uid] = Clock.schedule_once(
                    lambda _dt: self._dispatch_long_touch(touch),
                    self.duration_long_touch,
                )

            if touch.is_triple_tap:
                if self._double_tap_event is not None:
                    self._double_tap_event.cancel()
                    self._double_tap_event = None

                self.on_triple_tap(touch, *args)
            elif touch.is_double_tap:
                if self._double_tap_event is not None:
                    self._double_tap_event.cancel()

                self._double_tap_event = Clock.schedule_once(
                    lambda _dt: self._dispatch_double_tap(touch, *args),
                    _TRIPLE_TAP_DELAY,
                )

    def delete_clock(self, widget, touch, *args) -> None:
        """Cancels a scheduled long-touch event for the given touch."""

        if self._touch_events:
            event = self._touch_events.pop(touch.uid, None)

            if event is not None:
                event.cancel()

    def _dispatch_long_touch(self, touch) -> None:
        if self._touch_events:
            self._touch_events.pop(touch.uid, None)

        if not self.disabled:
            self.on_long_touch(touch)

    def _dispatch_double_tap(self, touch, *args):
        self._double_tap_event = None

        if not self.disabled:
            self.on_double_tap(touch, *args)

    def on_long_touch(self, touch, *args) -> None:
        """Fired when the widget is pressed for a long time."""

    def on_double_tap(self, touch, *args) -> None:
        """Fired by double-clicking on the widget."""

    def on_triple_tap(self, touch, *args) -> None:
        """Fired by triple clicking on the widget."""
