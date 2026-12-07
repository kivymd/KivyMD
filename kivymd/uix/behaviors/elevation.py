"""
Behaviors/Elevation
===================

.. seealso::

    `Material Design spec, Elevation <https://material.io/design/environment/elevation.html>`_

.. rubric:: Elevation is the relative distance between two surfaces along the z-axis.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/elevation-previous.png
    :align: center

To create an elevation effect, use the :class:`~CommonElevationBehavior` class.
For example, let's create a button with a rectangular elevation effect:

.. tabs::

    .. tab:: Declarative style with KV

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import (
                RippleBehavior,
                BackgroundColorBehavior,
                CommonElevationBehavior,
            )

            KV = '''
            <ElevationWidget>
                size_hint: None, None
                size: "250dp", "50dp"


            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                # With elevation effect
                ElevationWidget:
                    pos_hint: {"center_x": .5, "center_y": .6}
                    theme_elevation_level: "Custom"
                    elevation_level: 4
                    theme_shadow_offset: "Custom"
                    shadow_offset: 0, -6
                    theme_shadow_softness: "Custom"
                    shadow_softness: 4

                # Without elevation effect
                ElevationWidget:
                    pos_hint: {"center_x": .5, "center_y": .4}
            '''


            class ElevationWidget(
                RippleBehavior,
                CommonElevationBehavior,
                ButtonBehavior,
                BackgroundColorBehavior,
            ):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.md_bg_color = "red"


            class Example(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative python style

        .. code-block:: python

            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import (
                RippleBehavior,
                BackgroundColorBehavior,
                CommonElevationBehavior,
            )
            from kivymd.uix.screen import MDScreen


            class ElevationWidget(
                RippleBehavior,
                CommonElevationBehavior,
                ButtonBehavior,
                BackgroundColorBehavior,
            ):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.md_bg_color = "red"
                    self.size_hint = (None, None)
                    self.size = ("250dp", "50dp")


            class Example(MDApp):
                def build(self):
                    return (
                        MDScreen(
                            ElevationWidget(
                                pos_hint={"center_x": .5, "center_y": .6},
                                theme_elevation_level="Custom",
                                theme_shadow_softness="Custom",
                                theme_shadow_softness="Custom",
                                shadow_softness=4,
                                elevation_level=4,
                                shadow_offset=(0, -6),
                            ),
                            ElevationWidget(
                                pos_hint={"center_x": .5, "center_y": .4},
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/rectangular-elevation-effect.png
    :align: center

.. warning::

    If before the KivyMD 1.1.0 library version you used the elevation property
    with an average value of `12` for the shadow, then starting with the KivyMD
    1.1.0 library version, the average value of the elevation property will be
    somewhere `4`.

Similarly, create a circular button:

.. tabs::

    .. tab:: Declarative style with KV

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import RippleBehavior, CommonElevationBehavior
            from kivymd.uix.floatlayout import MDFloatLayout

            KV = '''
            <CircularElevationButton>
                size_hint: None, None
                size: "100dp", "100dp"
                radius: self.size[0] / 2
                shadow_radius: self.radius[0]
                md_bg_color: "red"

                MDIcon:
                    icon: "hand-heart"
                    halign: "center"
                    valign: "center"
                    pos_hint: {"center_x": .5, "center_y": .5}
                    size: root.size
                    pos: root.pos
                    theme_font_size: "Custom"
                    font_size: root.size[0] * .6
                    theme_text_color: "Custom"
                    text_color: "white"


            MDScreen:
                 md_bg_color: self.theme_cls.backgroundColor

                CircularElevationButton:
                    pos_hint: {"center_x": .5, "center_y": .6}
                    theme_elevation_level: "Custom"
                    theme_shadow_softness: "Custom"
                    elevation_level: 4
                    shadow_softness: 4
            '''


            class CircularElevationButton(
                CommonElevationBehavior,
                RippleBehavior,
                ButtonBehavior,
                MDFloatLayout,
            ):
                pass


            class Example(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative python style

        .. code-block:: python

            from kivy.metrics import dp
            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import RippleBehavior, CommonElevationBehavior
            from kivymd.uix.floatlayout import MDFloatLayout
            from kivymd.uix.label import MDIcon
            from kivymd.uix.screen import MDScreen


            class CircularElevationButton(
                CommonElevationBehavior,
                RippleBehavior,
                ButtonBehavior,
                MDFloatLayout,
            ):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.size_hint = (None, None)
                    self.size = (dp(100), dp(100))
                    self.radius = dp(100) / 2
                    self.shadow_radius = dp(100) / 2
                    self.md_bg_color = "red"
                    self.add_widget(
                        MDIcon(
                            icon="hand-heart",
                            halign="center",
                            valign="center",
                            pos_hint={"center_x": .5, "center_y": .5},
                            size=self.size,
                            theme_text_color="Custom",
                            text_color="white",
                            theme_font_size="Custom",
                            font_size=self.size[0] * 0.6,
                        )
                    )


            class Example(MDApp):
                def build(self):
                    return (
                        MDScreen(
                            CircularElevationButton(
                                pos_hint={"center_x": .5, "center_y": .5},
                                theme_elevation_level="Custom",
                                elevation_level=4,
                                theme_shadow_softness="Custom",
                                shadow_softness=4,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/circular-elevation-effect.png
    :align: center

Animating the elevation
-----------------------

.. tabs::

    .. tab:: Declarative style with KV

        .. code-block:: python

            from kivy.animation import Animation
            from kivy.lang import Builder
            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import CommonElevationBehavior, RippleBehavior
            from kivymd.uix.widget import MDWidget

            KV = '''
            MDScreen:

                ElevatedWidget:
                    pos_hint: {'center_x': .5, 'center_y': .5}
                    size_hint: None, None
                    size: 100, 100
                    md_bg_color: 0, 0, 1, 1
                    elevation: 2
                    radius: dp(18)
            '''


            class ElevatedWidget(
                CommonElevationBehavior,
                RippleBehavior,
                ButtonBehavior,
                MDWidget,
            ):
                _elev = 0  # previous elevation value

                def on_press(self, *args):
                    if not self._elev:
                        self._elev = self.elevation
                    Animation(elevation=self.elevation + 2, d=0.4).start(self)

                def on_release(self, *args):
                    Animation.cancel_all(self, "elevation")
                    Animation(elevation=self._elev, d=0.1).start(self)


            class Example(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative python style

        .. code-block:: python

            from kivy.animation import Animation
            from kivy.uix.behaviors import ButtonBehavior
            from kivy.metrics import dp

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import CommonElevationBehavior, RippleBehavior
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.widget import MDWidget


            class ElevatedWidget(
                CommonElevationBehavior,
                RippleBehavior,
                ButtonBehavior,
                MDWidget,
            ):
                _elev = 0  # previous elevation value

                def on_press(self, *args):
                    if not self._elev:
                        self._elev = self.elevation
                    Animation(elevation=self.elevation + 2, d=0.4).start(self)

                def on_release(self, *args):
                    Animation.cancel_all(self, "elevation")
                    Animation(elevation=self._elev, d=0.1).start(self)


            class Example(MDApp):
                def build(self):
                    return (
                        MDScreen(
                            ElevatedWidget(
                                pos_hint={'center_x': .5, 'center_y': .5},
                                size_hint=(None, None),
                                size=(100, 100),
                                md_bg_color="blue",
                                elevation=2,
                                radius=dp(18),
                            )
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/rectangular-elevation-animation-effect.gif
    :align: center

API break
=========

2.0.0 version
-------------

.. code-block:: python

    from kivy.lang import Builder
    from kivy.uix.behaviors import ButtonBehavior

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import (
        RectangularRippleBehavior,
        BackgroundColorBehavior,
        CommonElevationBehavior,
    )

    KV = '''
    <ElevationWidget>
        size_hint: None, None
        size: "250dp", "50dp"


    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor

        # With elevation effect
        ElevationWidget:
            pos_hint: {"center_x": .5, "center_y": .6}
            theme_elevation_level: "Custom"
            elevation_level: 4
            theme_shadow_offset: "Custom"
            shadow_offset: 0, -6
            theme_shadow_softness: "Custom"
            shadow_softness: 4

        # Without elevation effect
        ElevationWidget:
            pos_hint: {"center_x": .5, "center_y": .4}
    '''


    class ElevationWidget(
        RectangularRippleBehavior,
        CommonElevationBehavior,
        ButtonBehavior,
        BackgroundColorBehavior,
    ):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.md_bg_color = "red"


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()


3.0.0 version
-------------

.. code-block:: python

    from kivy.lang import Builder
    from kivy.uix.behaviors import ButtonBehavior
    from kivy.uix.widget import Widget

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import (
        RippleBehavior,
        BackgroundColorBehavior,
        ElevationBehavior,
    )

    KV = '''
    <ElevationWidget>
        size_hint: None, None
        size: "250dp", "50dp"


    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor

        # With elevation effect
        ElevationWidget:
            pos_hint: {"center_x": .5, "center_y": .6}
            theme_elevation_level: "Custom"
            elevation_level: 4
            theme_shadow_offset: "Custom"
            shadow_offset: 0, -6
            theme_shadow_softness: "Custom"
            shadow_softness: 4

        # Without elevation effect
        ElevationWidget:
            pos_hint: {"center_x": .5, "center_y": .4}
    '''


    class ElevationWidget(
        RippleBehavior,
        ElevationBehavior,
        ButtonBehavior,
        BackgroundColorBehavior,
        Widget,
    ):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.md_bg_color = "red"


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()
"""

from __future__ import annotations

__all__ = (
    "ElevationBehavior",
    "CommonElevationBehavior",
)

import os

from kivy import Logger
from kivy.clock import Clock
from kivy.graphics import Rectangle, RenderContext, Rotate, Scale, Translate
from kivy.metrics import dp
from kivy.properties import (
    BoundedNumericProperty,
    ColorProperty,
    DictProperty,
    ListProperty,
    NumericProperty,
    VariableListProperty,
)
from kivy.uix.relativelayout import RelativeLayout

from kivymd import glsl_path

GLSL_ELEVATION_PATH = os.path.join(glsl_path, "elevation")
GLSL_ELEVATION_VS_PATH = os.path.join(GLSL_ELEVATION_PATH, "elevation_vs.glsl")
GLSL_ELEVATION_FS_PATH = os.path.join(GLSL_ELEVATION_PATH, "elevation_fs.glsl")

with open(GLSL_ELEVATION_VS_PATH, encoding="utf-8") as shader_file:
    ELEVATION_VS = "$HEADER$\n" + shader_file.read()

with open(GLSL_ELEVATION_FS_PATH, encoding="utf-8") as shader_file:
    ELEVATION_FS = "$HEADER$\n" + shader_file.read()


class ElevationBehavior:
    """
    Class for rectangular and circular elevation behavior rendered via a custom
    GLSL shader.

    .. versionchanged:: 3.0.0
        Renamed from :class:`~kivymd.uix.behaviors.elevation.CommonElevationBehavior`
        to :class:`ElevationBehavior`.
    """

    elevation_level = BoundedNumericProperty(0, min=0, max=5)
    """
    Elevation level (values from 0 to 5)

    .. versionadded:: 1.2.0

    :attr:`elevation_level` is an :class:`~kivy.properties.BoundedNumericProperty`
    and defaults to `0`.
    """

    elevation_levels = DictProperty(
        {
            0: 0,
            1: dp(8),
            2: dp(12),
            3: dp(16),
            4: dp(20),
            5: dp(24),
        }
    )
    """
    Elevation is measured as the distance between components along the z-axis
    in density-independent pixels (dps).

    .. versionadded:: 1.2.0

    :attr:`elevation_levels` is an :class:`~kivy.properties.DictProperty`
    and defaults to `{0: dp(0), 1: dp(8), 2: dp(23), 3: dp(16), 4: dp(20), 5: dp(24)}`.
    """

    elevation = BoundedNumericProperty(0, min=0, errorvalue=0)
    """
    Elevation of the widget.

    :attr:`elevation` is an :class:`~kivy.properties.BoundedNumericProperty`
    and defaults to `0`.
    """

    shadow_radius = VariableListProperty([0], length=4)
    """
    Radius of the corners of the shadow.

    .. versionadded:: 1.1.0

    You don't have to use this parameter.
    The radius of the elevation effect is calculated automatically one way
    or another based on the radius of the parent widget, for example:

    .. code-block:: python

        from kivy.lang import Builder

        from kivymd.app import MDApp

        KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDCard:
                    radius: dp(12), dp(46), dp(12), dp(46)
                    size_hint: .5, .3
                    pos_hint: {"center_x": .5, "center_y": .5}
                    theme_elevation_level: "Custom"
                    elevation_level: 2
                    theme_shadow_softness: "Custom"
                    shadow_softness: 4
                    theme_shadow_offset: "Custom"
                    shadow_offset: (2, -2)
        '''


        class Test(MDApp):
            def build(self):
                return Builder.load_string(KV)


        Test().run()

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-radius.png
        :align: center

    :attr:`shadow_radius` is an :class:`~kivy.properties.VariableListProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    shadow_softness = NumericProperty(0.0)
    """
    Softness of the shadow.

    .. versionadded:: 1.1.0

    .. code-block:: python

        from kivy.lang import Builder

        from kivymd.app import MDApp
        from kivymd.uix.behaviors import BackgroundColorBehavior, CommonElevationBehavior

        KV = '''
        <ElevationWidget>
            size_hint: None, None
            size: "250dp", "50dp"


        MDScreen:
            md_bg_color: self.theme_cls.backgroundColor

            ElevationWidget:
                pos_hint: {"center_x": .5, "center_y": .6}
                theme_elevation_level: "Custom"
                elevation_level: 5
                theme_shadow_softness: "Custom"
                shadow_softness: 6

            ElevationWidget:
                pos_hint: {"center_x": .5, "center_y": .4}
                theme_elevation_level: "Custom"
                elevation_level: 5
                theme_shadow_softness: "Custom"
                shadow_softness: 12
        '''


        class ElevationWidget(CommonElevationBehavior, BackgroundColorBehavior):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.md_bg_color = "blue"


        class Example(MDApp):
            def build(self):
                return Builder.load_string(KV)


        Example().run()

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-softness.png
        :align: center

    :attr:`shadow_softness` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.0`.
    """

    shadow_offset = ListProperty((0, 0))
    """
    Offset of the shadow.

    .. versionadded:: 1.1.0

    .. code-block:: python

        from kivy.lang import Builder

        from kivymd.app import MDApp
        from kivymd.uix.behaviors import BackgroundColorBehavior, CommonElevationBehavior

        KV = '''
        <ElevationWidget>
            size_hint: None, None
            size: "100dp", "100dp"


        MDScreen:
            md_bg_color: self.theme_cls.backgroundColor

            ElevationWidget:
                pos_hint: {"center_x": .5, "center_y": .5}
                theme_elevation_level: "Custom"
                elevation_level: 5
                shadow_radius: dp(6)
                theme_shadow_softness: "Custom"
                shadow_softness: 12
                theme_shadow_offset: "Custom"
                shadow_offset: -12, -12
        '''


        class ElevationWidget(CommonElevationBehavior, BackgroundColorBehavior):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.md_bg_color = "blue"


        class Example(MDApp):
            def build(self):
                return Builder.load_string(KV)


        Example().run()

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-offset-1.png
        :align: center

    .. code-block:: kv

        ElevationWidget:
            shadow_offset: 12, -12

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-offset-2.png
        :align: center

    .. code-block:: kv

        ElevationWidget:
            shadow_offset: 12, 12

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-offset-3.png
        :align: center

    .. code-block:: kv

        ElevationWidget:
            shadow_offset: -12, 12

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-offset-4.png
        :align: center

    :attr:`shadow_offset` is an :class:`~kivy.properties.ListProperty`
    and defaults to `(0, 0)`.
    """

    shadow_color = ColorProperty([0, 0, 0, 0.6])
    """
    Offset of the shadow.

    .. versionadded:: 1.1.0

    .. code-block:: python

        ElevationWidget:
            shadow_color: 0, 0, 1, .8

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/shadow-color.png
        :align: center

    :attr:`shadow_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `[0, 0, 0, 0.6]`.
    """

    scale_value_x = NumericProperty(1)
    """
    X-axis value.

    .. versionadded:: 1.2.0

    :attr:`scale_value_x` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `1`.
    """

    scale_value_y = NumericProperty(1)
    """
    Y-axis value.

    .. versionadded:: 1.2.0

    :attr:`scale_value_y` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `1`.
    """

    scale_value_z = NumericProperty(1)
    """
    Z-axis value.

    .. versionadded:: 1.2.0

    :attr:`scale_value_z` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `1`.
    """

    scale_value_center = ListProperty()
    """
    Origin of the scale.

    .. versionadded:: 1.2.0

    The format of the origin can be either (x, y) or (x, y, z).

    :attr:`scale_value_center` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `[]`.
    """

    rotate_value_angle = NumericProperty(0)
    """
    Property for getting/setting the angle of the rotation.

    .. versionadded:: 1.2.0

    :attr:`rotate_value_angle` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0`.
    """

    rotate_value_axis = ListProperty((0, 0, 1))
    """
    Property for getting/setting the axis of the rotation.

    .. versionadded:: 1.2.0

    :attr:`rotate_value_axis` is an :class:`~kivy.properties.ListProperty`
    and defaults to `(0, 0, 1)`.
    """

    _elevation_level = 0
    _shadow_softness = 0
    _shadow_color = (0, 0, 0, 0)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self._elev_rc = None
        self._elev_translate = None
        self._elev_scale = None
        self._elev_rotate = None
        self._elev_rect = None
        self._reordering_elev_canvas = False

        Clock.schedule_once(self._setup_elevation_canvas, -1)

    def _needs_manual_translate(self) -> bool:
        return not isinstance(self, RelativeLayout)

    def _resolve_radius(self) -> list[float]:
        if list(self.shadow_radius) != [0.0, 0.0, 0.0, 0.0]:
            raw = self.shadow_radius
        elif hasattr(self, "radius") and self.radius:
            raw = self.radius
        else:
            raw = [0.0, 0.0, 0.0, 0.0]

        if isinstance(raw, (int, float)):
            return [float(raw)] * 4
        if len(raw) == 1:
            return [float(raw[0])] * 4
        if len(raw) == 2:
            return [float(raw[0]), float(raw[1]), float(raw[0]), float(raw[1])]
        if len(raw) >= 4:
            return [float(raw[0]), float(raw[1]), float(raw[2]), float(raw[3])]

        return [0.0, 0.0, 0.0, 0.0]

    def _resolve_blur_radius(self) -> float:
        level_blur = float(self.elevation_levels.get(self.elevation_level, 0.0))

        if level_blur > 0.0:
            return level_blur
        if self.elevation > 0:
            return float(self.elevation) * dp(4)

        return 0.0

    def _update_elevation_shader(self, *args):
        if self._elev_rc is None or self._elev_rect is None:
            return

        w = max(float(self.width), 1.0)
        h = max(float(self.height), 1.0)

        blur = self._resolve_blur_radius()
        softness = max(float(self.shadow_softness), 0.0)
        pad_x = max(
            blur * 3.0 + softness * 2.5 + abs(float(self.shadow_offset[0])),
            dp(36),
        )
        pad_y = max(
            blur * 3.0 + softness * 2.5 + abs(float(self.shadow_offset[1])),
            dp(36),
        )

        rect_w = w + pad_x * 2.0
        rect_h = h + pad_y * 2.0

        tx = float(self.x) - pad_x
        ty = float(self.y) - pad_y

        origin = (
            tuple(self.scale_value_center)
            if len(self.scale_value_center) >= 2
            else (
                (
                    float(self.x + w * 0.5)
                    if self._needs_manual_translate()
                    else w * 0.5
                ),
                (
                    float(self.y + h * 0.5)
                    if self._needs_manual_translate()
                    else h * 0.5
                ),
            )
        )
        rot_origin = (
            (float(self.x + w * 0.5), float(self.y + h * 0.5))
            if self._needs_manual_translate()
            else (w * 0.5, h * 0.5)
        )

        if self._elev_scale is not None:
            self._elev_scale.x = float(self.scale_value_x)
            self._elev_scale.y = float(self.scale_value_y)
            self._elev_scale.z = float(self.scale_value_z)
            self._elev_scale.origin = origin

        if self._elev_rotate is not None:
            self._elev_rotate.angle = float(self.rotate_value_angle)
            self._elev_rotate.axis = tuple(self.rotate_value_axis)
            self._elev_rotate.origin = rot_origin

        if self._elev_translate is not None:
            self._elev_translate.xy = (tx, ty)

        self._elev_rect.pos = (0.0, 0.0)
        self._elev_rect.size = (rect_w, rect_h)

        rc = self._elev_rc
        rc["in_rect_size"] = [rect_w, rect_h]
        rc["in_widget_size"] = [w, h]
        rc["in_offset"] = [
            float(self.shadow_offset[0]),
            float(self.shadow_offset[1]),
        ]
        rc["in_blur"] = blur
        rc["in_spread"] = softness
        rc["in_radius"] = self._resolve_radius()

        r, g, b, a = (float(v) for v in self.shadow_color[:4])
        rc["in_color"] = [r, g, b, a * float(self.opacity)]

    def _setup_elevation_canvas(self, *args):
        if self._elev_rc is not None:
            return

        self._elev_rc = RenderContext(
            use_parent_projection=True,
            use_parent_modelview=True,
            clear_color=(0.0, 0.0, 0.0, 0.0),
        )
        self._elev_rc.shader.vs = ELEVATION_VS
        self._elev_rc.shader.fs = ELEVATION_FS

        with self._elev_rc:
            self._elev_scale = Scale(1.0, 1.0, 1.0)
            self._elev_rotate = Rotate(0.0, 0.0, 0.0, 1.0)
            self._elev_translate = Translate(0.0, 0.0, 0.0)
            self._elev_rect = Rectangle(pos=(0.0, 0.0), size=self.size)

        self.canvas.before.insert(0, self._elev_rc)

        self.bind(
            opacity=self._update_elevation_shader,
            pos=self._update_elevation_shader,
            size=self._update_elevation_shader,
            elevation_level=self._update_elevation_shader,
            elevation_levels=self._update_elevation_shader,
            elevation=self._update_elevation_shader,
            shadow_radius=self._update_elevation_shader,
            shadow_softness=self._update_elevation_shader,
            shadow_offset=self._update_elevation_shader,
            shadow_color=self._update_elevation_shader,
            scale_value_x=self._update_elevation_shader,
            scale_value_y=self._update_elevation_shader,
            scale_value_z=self._update_elevation_shader,
            scale_value_center=self._update_elevation_shader,
            rotate_value_angle=self._update_elevation_shader,
            rotate_value_axis=self._update_elevation_shader,
        )

        if hasattr(self, "radius"):
            self.bind(radius=self._update_elevation_shader)

        self._update_elevation_shader()


# Deprecated classes.


class CommonElevationBehavior(ElevationBehavior):
    """
    Common base class for rectangular and circular elevation behavior.

    .. deprecated:: 3.0.0
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        Logger.warning(
            "KivyMD: Do not use more "
            "`kivymd.uix.behaviors.CommonElevationBehavior` class. "
            "Use `kivymd.uix.behaviors.ElevationBehavior` class instead"
        )
