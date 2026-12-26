"""
Components/RelativeLayout
=========================

:class:`~kivy.uix.relativelayout.RelativeLayout` class equivalent.
Simplifies working with some widget properties. For example:

RelativeLayout
--------------

.. tabs::

    .. tab:: KV

        .. code-block:: kv

            RelativeLayout:
                canvas:
                    Color:
                        rgba: app.theme_cls.primaryColor
                    Rectangle:
                        pos: self.pos
                        size: self.size

    .. tab:: Python

        .. code-block:: python

            from kivy.uix.relativelayout import RelativeLayout
            from kivy.graphics import Color, Rectangle
            from kivymd.app import MDApp

            class MyApp(MDApp):
                def build(self):
                    layout = RelativeLayout()

                    with layout.canvas:
                        Color(*self.theme_cls.primaryColor)
                        self.rect = Rectangle(pos=layout.pos, size=layout.size)

                    layout.bind(pos=self.update_rect, size=self.update_rect)

                    return layout

                def update_rect(self, layout, value):
                    self.rect.pos = layout.pos
                    self.rect.size = layout.size

            MyApp().run()

MDRelativeLayout
----------------

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: kv

            MDRelativeLayout:
                md_bg_color: app.theme_cls.primaryColor

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.uix.relativelayout import MDRelativeLayout
            from kivymd.app import MDApp

            class MyApp(MDApp):
                def build(self):
                    return MDRelativeLayout(
                        md_bg_color=self.theme_cls.primaryColor
                    )

            MyApp().run()

IOSRelativeLayout
-----------------

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: kv

            IOSRelativeLayout:
                bg_color: app.theme_cls.primaryColor

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.uix.relativelayout import IOSRelativeLayout
            from kivymd.app import MDApp

            class MyApp(MDApp):
                def build(self):
                    return IOSRelativeLayout(
                        bg_color=self.theme_cls.primaryColor
                    )

            MyApp().run()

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
    height: self.minimum_width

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
    "MDRelativeLayout",
    "IOSRelativeLayout",
)

from kivy.uix.relativelayout import RelativeLayout

from kivymd.theming import ThemableBehavior
from kivymd.uix import MDAdaptiveWidget
from kivymd.uix.behaviors import BackgroundColorBehavior, DeclarativeBehavior
from kivymd.uix.behaviors.ios.backgroundcolor_behavior import (
    IOSBackgroundColorBehavior,
)


class MDRelativeLayout(
    DeclarativeBehavior,
    ThemableBehavior,
    BackgroundColorBehavior,
    RelativeLayout,
    MDAdaptiveWidget,
):
    """
    Relative layout class.

    For more information see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~kivy.uix.relativelayout.RelativeLayout` and
    :class:`~kivymd.uix.MDAdaptiveWidget`
    classes documentation.
    """


class IOSRelativeLayout(
    DeclarativeBehavior,
    ThemableBehavior,
    IOSBackgroundColorBehavior,
    RelativeLayout,
    MDAdaptiveWidget,
):
    """
    iOS Relative layout class.

    .. versionadded:: 2.0.1

    For more information see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.ios.backgroundcolor_behavior.IOSBackgroundColorBehavior` and
    :class:`~kivy.uix.relativelayout.RelativeLayout` and
    :class:`~kivymd.uix.MDAdaptiveWidget`
    classes documentation.
    """
