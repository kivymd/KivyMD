"""
Behaviors/Background Color
==========================

.. note:: The following classes are intended for in-house use of the library.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.metrics import dp
            from kivy.lang import Builder

            from kivymd.app import MDApp

            KV = '''
            <ColoredBox@BackgroundColorBehavior+BoxLayout>:
                size_hint: None, None
                size: dp(180), dp(100)
                pos_hint: {"center_x": 0.55, "center_y": 0.5}
                md_bg_color: 0.2, 0.6, 0.9, 1
                line_color: 1, 1, 1, 1
                line_width: dp(2)
                radius: [dp(20), dp(20), dp(20), dp(20)]
                angle: 10

            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                ColoredBox:
            '''


            class ExampleApp(MDApp):
                def build(self):
                    self.theme_cls.theme_style = "Dark"

                    return Builder.load_string(KV)


            ExampleApp().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivy.metrics import dp
            from kivy.uix.boxlayout import BoxLayout

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import BackgroundColorBehavior
            from kivymd.uix.screen import MDScreen


            class ColoredBox(BackgroundColorBehavior, BoxLayout):
                pass


            class ExampleApp(MDApp):
                def build(self):
                    self.theme_cls.theme_style = "Dark"

                    return (
                        MDScreen(
                            ColoredBox(
                                size_hint=(None, None),
                                size=(dp(180), dp(100)),
                                pos_hint={"center_x": 0.55, "center_y": 0.5},
                                md_bg_color=(0.2, 0.6, 0.9, 1),
                                line_color=(1, 1, 1, 1),
                                line_width=dp(2),
                                radius=[dp(20), dp(20), dp(20), dp(20)],
                                angle=10,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            ExampleApp().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/background-color-behavior.png
    :align: center
"""

from __future__ import annotations

__all__ = (
    "BackgroundColorBehavior",
    "BaseBackgroundColorBehavior",
)

from kivy.animation import Animation
from kivy.lang import Builder
from kivy.properties import (
    ColorProperty,
    ListProperty,
    NumericProperty,
    ReferenceListProperty,
    StringProperty,
    VariableListProperty,
)

Builder.load_string(
    """
#:import RelativeLayout kivy.uix.relativelayout.RelativeLayout


<BackgroundColorBehavior>
    canvas:
        PushMatrix
        Rotate:
            angle: self.angle
            origin: self._background_origin
        Color:
            group: "backgroundcolor-behavior-bg-color"
            rgba:
                self._md_bg_color \
                if ( \
                    self._md_bg_color \
                    and (self._md_bg_color[3] > 0 or self.background) \
                ) \
                else [0, 0, 0, 0]
        RoundedRectangle:
            group: "Background_instruction"
            size:
                self.size \
                if ( \
                    self._md_bg_color \
                    and (self._md_bg_color[3] > 0 or self.background) \
                ) \
                else [0, 0]
            pos:
                ( \
                    self.pos \
                    if not isinstance(self, RelativeLayout) \
                    else (0, 0) \
                ) \
                if ( \
                    self._md_bg_color \
                    and (self._md_bg_color[3] > 0 or self.background) \
                ) \
                else [0, 0]
            radius: root.radius if root.radius else [0, 0, 0, 0]
            source: root.background
        Color:
            rgba:
                self.line_color \
                if ( \
                    self.line_color \
                    and len(self.line_color) >= 4 \
                    and self.line_color[3] > 0 \
                    and self.line_width > 0 \
                ) \
                else (0, 0, 0, 0)
        SmoothLine:
            width:
                root.line_width \
                if ( \
                    self.line_color \
                    and len(self.line_color) >= 4 \
                    and self.line_color[3] > 0 \
                    and self.line_width > 0 \
                ) \
                else 0.001
            rounded_rectangle:
                ( \
                    [ \
                        0, \
                        0, \
                        self.width, \
                        self.height, \
                        *(root.radius if root.radius else [0, 0, 0, 0]), \
                    ] \
                    if isinstance(self, RelativeLayout) \
                    else [ \
                        self.x, \
                        self.y, \
                        self.width, \
                        self.height, \
                        *(root.radius if root.radius else [0, 0, 0, 0]), \
                    ] \
                ) \
                if ( \
                    self.line_color \
                    and len(self.line_color) >= 4 \
                    and self.line_color[3] > 0 \
                    and self.line_width > 0 \
                ) \
                else [0, 0, 0, 0, 0]
        PopMatrix
""",
    filename="BackgroundColorBehavior.kv",
)


class BaseBackgroundColorBehavior:
    """
    An abstract base class for managing the graphical properties of a widget's
    background.
    """

    background = StringProperty()
    """
    Background image path.

    :attr:`background` is a :class:`~kivy.properties.StringProperty`
    and defaults to `''`.
    """

    radius = VariableListProperty([0], length=4)
    """
    Canvas radius.

    .. code-block:: python

        # Top left corner slice.
        MDBoxLayout:
            md_bg_color: app.theme_cls.primary_color
            radius: [25, 0, 0, 0]

    :attr:`radius` is an :class:`~kivy.properties.VariableListProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    # FIXME: in this case, we will not be able to animate this property
    #  using the `Animation` class.
    md_bg_color = ColorProperty([0, 0, 0, 0])
    """
    The background color of the widget (:class:`~kivy.uix.widget.Widget`)
    that will be inherited from the :attr:`BackgroundColorBehavior` class.

    For example:

    .. code-block:: kv

        Widget:
            canvas:
                Color:
                    rgba: 0, 1, 1, 1
                Rectangle:
                    size: self.size
                    pos: self.pos

    similar to code:

    .. code-block:: kv

        <MyWidget@BackgroundColorBehavior>
            md_bg_color: 0, 1, 1, 1

    :attr:`md_bg_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    line_color = ColorProperty([0, 0, 0, 0])
    """
    If a custom value is specified for the `line_color` parameter, the border
    of the specified color will be used to border the widget:

    .. code-block:: kv

        MDBoxLayout:
            size_hint: .5, .2
            md_bg_color: 0, 1, 1, .5
            line_color: 0, 0, 1, 1
            radius: [24, ]

    .. versionadded:: 0.104.2

    :attr:`line_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    line_width = NumericProperty(1)
    """
    Border of the specified width will be used to border the widget.

    .. versionadded:: 1.0.0

    :attr:`line_width` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `1`.
    """

    angle = NumericProperty(0)
    """
    Background rotation angle in degrees.

    :attr:`angle` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0`.
    """

    background_origin = ListProperty(None)
    """
    Origin point ``[x, y]`` for background rotation. If ``None``, the widget
    center is used.

    :attr:`background_origin` is a :class:`~kivy.properties.ListProperty`
    and defaults to `None`.
    """

    _background_x = NumericProperty(0)
    _background_y = NumericProperty(0)
    _background_origin = ReferenceListProperty(_background_x, _background_y)
    _md_bg_color = ColorProperty([0, 0, 0, 0])

    def update_background_origin(self, instance, pos: list) -> None:
        """Fired when the values of :attr:`pos` change."""

        if self.background_origin:
            self._background_origin = self.background_origin
        else:
            self._background_origin = self.center


class BackgroundColorBehavior(BaseBackgroundColorBehavior):
    """
    A behavior class that implements the rendering and animation logic for a
    widget's background.
    """

    def __init__(self, **kwarg):
        super().__init__(**kwarg)

        self.bind(pos=self.update_background_origin)

    def on_md_bg_color(self, instance, color: list | str) -> None:
        """Fired when the values of :attr:`md_bg_color` change."""

        if (
            hasattr(self, "theme_cls")
            and self.theme_cls.theme_style_switch_animation
            and self.__class__.__name__ != "MDDropdownMenu"
        ):
            Animation(
                _md_bg_color=color,
                d=self.theme_cls.theme_style_switch_animation_duration,
                t="linear",
            ).start(self)
        else:
            self._md_bg_color = color
