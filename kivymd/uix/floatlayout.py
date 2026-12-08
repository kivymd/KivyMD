"""
Components/FloatLayout
======================

:class:`~kivy.uix.floatlayout.FloatLayout` class equivalent. Simplifies working
with some widget properties. For example:

FloatLayout
-----------

.. tabs::

    .. tab:: KV

        .. code-block:: kv

            FloatLayout:
                canvas:
                    Color:
                        rgba: app.theme_cls.primaryColor
                    Rectangle:
                        pos: self.pos
                        size: self.size

    .. tab:: Python

        .. code-block:: python

            from kivy.uix.floatlayout import FloatLayout
            from kivy.graphics import Color, Rectangle
            from kivy.app import App

            class MyApp(App):
                def build(self):
                    layout = FloatLayout()

                    with layout.canvas:
                        Color(*self.theme_cls.primary_color)
                        self.rect = Rectangle(pos=layout.pos, size=layout.size)

                    return layout

            MyApp().run()

MDFloatLayout
-------------

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: kv

            MDFloatLayout:
                md_bg_color: app.theme_cls.primaryColor

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.uix.floatlayout import MDFloatLayout
            from kivymd.app import MDApp

            class MyApp(App):
                def build(self):
                    return MDFloatLayout(
                        md_bg_color=self.theme_cls.primaryColor
                    )

            MyApp().run()

IOSFloatLayout
--------------

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: kv

            IOSFloatLayout:
                bg_color: app.theme_cls.primaryColor

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.uix.floatlayout import IOSFloatLayout
            from kivymd.app import MDApp

            class MyApp(App):
                def build(self):
                    return IOSFloatLayout(
                        bg_color=self.theme_cls.primaryColor
                    )

            MyApp().run()

.. Warning:: For a :class:`~kivy.uix.floatlayout.FloatLayout`, the
    ``minimum_size`` attributes are always 0, so you cannot use
    ``adaptive_size`` and related options.

Available options are:
----------------------

- adaptive_height_
- adaptive_width_
- adaptive_size_

.. adaptive_height:

adaptive_height
---------------

.. code-block:: kv

    adaptive_height: True

Equivalent

.. code-block:: kv

    size_hint_y: None
    height: self.minimum_height

.. adaptive_width:

adaptive_width
--------------

.. code-block:: kv

    adaptive_width: True

Equivalent

.. code-block:: kv

    size_hint_x: None
    width: self.minimum_width

.. adaptive_size:

adaptive_size
-------------

.. code-block:: kv

    adaptive_size: True

Equivalent

.. code-block:: kv

    size_hint: None, None
    size: self.minimum_size
"""

__all__ = (
    "MDFloatLayout",
    "IOSFloatLayout",
    "IOSMetaballContainer",
)

from kivy.clock import Clock
from kivy.uix.floatlayout import FloatLayout

from kivymd.theming import ThemableBehavior
from kivymd.uix import MDAdaptiveWidget
from kivymd.uix.behaviors import BackgroundColorBehavior, DeclarativeBehavior
from kivymd.uix.behaviors.ios.backgroundcolor_behavior import (
    IOSBackgroundColorBehavior,
)
from kivymd.uix.behaviors.ios.metaball_behavior import IOSMetaballBehavior


class MDFloatLayout(
    DeclarativeBehavior,
    ThemableBehavior,
    BackgroundColorBehavior,
    FloatLayout,
    MDAdaptiveWidget,
):
    """
    Float layout class.

    For more information see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~kivy.uix.floatlayout.FloatLayout` and
    :class:`~kivymd.uix.MDAdaptiveWidget`
    classes documentation.
    """


class IOSFloatLayout(
    DeclarativeBehavior,
    ThemableBehavior,
    IOSBackgroundColorBehavior,
    FloatLayout,
    MDAdaptiveWidget,
):
    """
    iOS Float layout class.

    .. versionadded:: 2.0.1

    For more information see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.ios.backgroundcolor_behavior.IOSBackgroundColorBehavior` and
    :class:`~kivy.uix.floatlayout.FloatLayout` and
    :class:`~kivymd.uix.MDAdaptiveWidget`
    classes documentation.
    """


class IOSMetaballContainer(IOSMetaballBehavior, MDFloatLayout):
    """
    Layout container managing liquid metaball UI components, layout bindings,
    and widget life cycles.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.metaball_behavior.IOSMetaballBehavior` and
    :class:`~kivymd.uix.floatlayout.MDFloatLayout`
    classes documentation.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.bind(size=self._on_size)

    def on_parent(self, instance, parent) -> None:
        """Stops the schedule when the container is deleted."""

        if parent is None:
            Clock.unschedule(self._update_shader_uniforms)

    def add_widget(self, widget, *args, **kwargs) -> None:
        super().add_widget(widget, *args, **kwargs)

        self._prepare_child(widget)

        if (
            hasattr(widget, "_glass_rc")
            and hasattr(widget, "_metaball_shader_owner")
            and widget not in self._initial_states
        ):
            Clock.schedule_once(lambda dt: self._store_initial_state(widget))

    def _on_size(self, instance, value) -> None:
        """Recalculates position hints and centers when container resizes."""

        if not self.width or not self.height:
            return

        center_x = self.x + self.width * 0.5
        center_y = self.y + self.height * 0.5

        for mb, state in self._initial_states.items():
            if self.is_merged:
                mb.center_x = center_x
                mb.center_y = center_y
            elif state.get("pos_hint"):
                mb.pos_hint = dict(state["pos_hint"])
