"""
Behaviors/Ripple
================

.. rubric:: Classes implements a circular and rectangular ripple effects.

To create a widget with сircular ripple effect, you must create a new class
that inherits from the :class:`~RippleBehavior` class.

For example, let's create an image button with a circular ripple effect:

.. code-block:: python

    from kivy.lang import Builder
    from kivy.uix.behaviors import ButtonBehavior

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import RippleBehavior, BackgroundColorBehavior
    from kivymd.uix.widget import MDWidget

    KV = '''
    MDScreen:

        CircularRippleButton:
            size_hint: None, None
            size: "250dp", "50dp"
            md_bg_color: "red"
            pos_hint: {"center_x": .5, "center_y": .5}
    '''


    class CircularRippleButton(
        MDWidget, RippleBehavior, ButtonBehavior, BackgroundColorBehavior
    ):
        ...


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/circular-ripple-effect.gif
    :align: center

To create a widget with rectangular ripple effect, you must create a new class
that inherits from the :class:`~RippleBehavior` class:

.. code-block:: python

    from kivy.lang import Builder
    from kivy.uix.behaviors import ButtonBehavior

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import RippleBehavior, BackgroundColorBehavior
    from kivymd.uix.widget import MDWidget

    KV = '''
    MDScreen:

        RectangularRippleButton:
            size_hint: None, None
            size: "250dp", "50dp"
            md_bg_color: "red"
            pos_hint: {"center_x": .5, "center_y": .5}
    '''


    class RectangularRippleButton(
        MDWidget, RippleBehavior, ButtonBehavior, BackgroundColorBehavior
    ):
        ...


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/rectangular-ripple-effect.gif
    :align: center

API break
=========

2.0.0 version
-------------

.. code-block:: python

    from kivy.lang import Builder
    from kivy.uix.behaviors import ButtonBehavior

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import RectangularRippleBehavior
    from kivymd.uix.widget import MDWidget

    KV = '''
    MDScreen:

        RectangularRippleButton:
            size_hint: None, None
            size: "250dp", "50dp"
            md_bg_color: "red"
            pos_hint: {"center_x": .5, "center_y": .5}
    '''


    class RectangularRippleButton(MDWidget, RectangularRippleBehavior, ButtonBehavior):
        ...


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()

3.0.0 version
-------------

.. code-block:: python

    from kivy.lang import Builder
    from kivy.uix.behaviors import ButtonBehavior

    from kivymd.app import MDApp
    from kivymd.uix.behaviors import RippleBehavior, BackgroundColorBehavior
    from kivymd.uix.widget import MDWidget

    KV = '''
    MDScreen:

        RectangularRippleButton:
            size_hint: None, None
            size: "250dp", "50dp"
            md_bg_color: "red"
            pos_hint: {"center_x": .5, "center_y": .5}
    '''


    class RectangularRippleButton(
        MDWidget, RippleBehavior, ButtonBehavior, BackgroundColorBehavior
    ):
        ...


    class Example(MDApp):
        def build(self):
            return Builder.load_string(KV)


    Example().run()
"""

__all__ = (
    "RippleBehavior",
    "RectangularRippleBehavior",
    "CircularRippleBehavior",
    "M3RectangularRippleBehavior",
    "M3CircularRippleBehavior",
)

import math
import os

from kivy import Logger
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.graphics import RenderContext, RoundedRectangle, Translate
from kivy.properties import (
    BooleanProperty,
    ColorProperty,
    ListProperty,
    NumericProperty,
    OptionProperty,
    VariableListProperty,
)
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.widget import Widget

from kivymd import glsl_path

GLSL_RIPPLE_PATH = os.path.join(glsl_path, "ripple")
GLSL_RIPPLE_VS_PATH = os.path.join(GLSL_RIPPLE_PATH, "ripple_vs.glsl")
GLSL_RIPPLE_FS_PATH = os.path.join(GLSL_RIPPLE_PATH, "ripple_fs.glsl")

with open(GLSL_RIPPLE_VS_PATH, encoding="utf-8") as shader_file:
    RIPPLE_VS = "$HEADER$\n" + shader_file.read()

with open(GLSL_RIPPLE_FS_PATH, encoding="utf-8") as shader_file:
    RIPPLE_FS = "$HEADER$\n" + shader_file.read()


class RippleBehavior:
    """
    Material 3 base class for ripple effect.

    .. versionchanged:: 3.0.0
        Renamed :class:`~kivymd.uix.behaviors.ripple.RectangularRippleBehavior`,
        :class:`~kivymd.uix.behaviors.ripple.CircularRippleBehavior`,
        :class:`~kivymd.uix.behaviors.ripple.M3RectangularRippleBehavior`,
        and :class:`~kivymd.uix.behaviors.ripple.M3CircularRippleBehavior`
        to :class:`~kivymd.uix.behaviors.ripple.RippleBehavior`.
    """

    ripple_scale = NumericProperty(2.75)
    """
    Ripple effect scale.

    .. code-block:: kv

        CircularRippleButton:
            ripple_scale: .5

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ripple-scale-05.gif
       :align: center

    .. code-block:: kv

        CircularRippleButton:
            ripple_scale: 1

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ripple-scale-1.gif
       :align: center

    :attr:`ripple_scale` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `2.75`.
    """

    ripple_duration_in_fast = NumericProperty(450)
    """
    Ripple duration when touching to widget.

    .. code-block:: kv

        CircularRippleButton:
            ripple_duration_in_fast: 200

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ripple-duration-in-fast.gif
       :align: center

    :attr:`ripple_duration_in_fast` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `450`.
    """

    ripple_duration_in_slow = NumericProperty(375)
    """
    Ripple duration when long touching to widget.

    .. code-block:: kv

        CircularRippleButton:
            ripple_duration_in_slow: 1000

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ripple-duration-in-slow.gif
       :align: center

    :attr:`ripple_duration_in_slow` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `375`.
    """

    ripple_alpha = NumericProperty(0.5)
    """
    Alpha channel values for ripple effect.

    .. code-block:: kv

        CircularRippleButton:
            ripple_alpha: .9
            ripple_color: app.theme_cls.primary_color

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ripple-alpha.gif
       :align: center

    :attr:`ripple_alpha` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.2`.
    """

    ripple_origin_to_center = BooleanProperty(False)
    """
    Move the ripple origin from the touch position to the widget center while
    the animation progresses.

    :attr:`ripple_origin_to_center` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `True`.
    """

    ripple_effect = BooleanProperty(True)
    """
    Should I use the ripple effect.

    :attr:`ripple_effect` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `True`.
    """

    sparkle_color = ColorProperty(None)
    """
    Sparkle color in (r, g, b, a) format.

    :attr:`sparkle_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `ripple_color` with alpha set to `1.0`.
    """

    ripple_color = ColorProperty(None)
    """
    Ripple color in (r, g, b, a) format.

    .. code-block:: kv

        CircularRippleButton:
            ripple_color: app.theme_cls.primary_color

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ripple-color.gif
       :align: center

    :attr:`ripple_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    ripple_func = OptionProperty(
        "standard", options=["standard", "decelerated", "accelerate", "linear"]
    )
    """
    Type of animation for ripple in effect.

    Available options are: 'standard', 'decelerated', 'accelerate', 'linear'.

    :attr:`ripple_func` is an :class:`~kivy.properties.OptionProperty`
    and defaults to `'standard'`.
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

    _anim_progress = NumericProperty(0.0)
    _touch_pos = ListProperty([0.0, 0.0])
    _max_radius = NumericProperty(0.0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self._clock_event = None
        self._start_time = 0.0
        self._noise_phase = 0.0
        self._turb_phase = 0.0
        self._ripple_rc = None
        self._ripple_translate = None
        self._ripple_rect = None
        self._reordering_canvas = False

        self.bind(ripple_effect=self._on_ripple_effect_changed)

        if self.ripple_effect:
            Clock.schedule_once(self._set_canvas)

    def on_touch_down(self, touch):
        """
        Start the ripple and sparkle animation when the widget is touched.
        """

        if not self.ripple_effect:
            return super().on_touch_down(touch)

        if not self.collide_point(*touch.pos):
            return super().on_touch_down(touch)

        self._ensure_on_top()

        if self.ripple_origin_to_center:
            self._touch_pos = [self.center_x, self.center_y]
        else:
            self._touch_pos = [float(touch.x), float(touch.y)]

        dx = max(
            abs(self._touch_pos[0] - self.x),
            abs(self.right - self._touch_pos[0]),
        )
        dy = max(
            abs(self._touch_pos[1] - self.y), abs(self.top - self._touch_pos[1])
        )
        self._max_radius = math.sqrt(dx * dx + dy * dy)

        if self._clock_event:
            self._clock_event.cancel()
            self._clock_event = None

        Animation.cancel_all(self, "_anim_progress")
        self._anim_progress = 0.0
        self._start_time = Clock.get_time()
        self._noise_phase = 0.0
        self._turb_phase = 0.0

        self._clock_event = Clock.schedule_interval(self._tick, 1 / 60.0)

        trans_map = {
            "standard": "easing_standard",
            "decelerated": "easing_decelerated",
            "accelerate": "easing_accelerated",
            "linear": "easing_linear",
        }
        t_func = trans_map.get(self.ripple_func, "out_quad")
        duration = self.ripple_duration_in_fast / 1000.0

        anim = Animation(_anim_progress=1.0, duration=duration, t=t_func)
        anim.bind(on_complete=lambda *a: self.finish_ripple())
        anim.start(self)

        return super().on_touch_down(touch) or True

    def finish_ripple(self, *args) -> None:
        """
        Stop the phase update clock, reset animation progress, and sync
        uniforms.
        """

        if self._clock_event:
            self._clock_event.cancel()
            self._clock_event = None

        self._anim_progress = 0.0
        self._update_uniforms()

    def _tick(self, dt):
        """Advance noise and turbulence time phases during an active ripple."""

        t = Clock.get_time() - self._start_time
        self._noise_phase = t * 4.0
        self._turb_phase = t * 2.0
        self._update_uniforms()

    def _update_radius(self, *args):
        """
        Synchronize the ripple rounded rectangle corner radii with
        :attr:`radius`.
        """

        if hasattr(self, "radius") and self._ripple_rect is not None:
            self._ripple_rect.radius = self.radius
            self._update_uniforms()

    def _update_uniforms(self, *a):
        """
        Update geometry transform, touch coordinates, and GLSL shader uniforms.
        """

        if (
            self._ripple_rc is None
            or self._ripple_rect is None
            or not self.ripple_effect
        ):
            print("_update_uniforms return")
            return

        w = max(float(self.width), 1.0)
        h = max(float(self.height), 1.0)

        if self._ripple_translate is not None:
            if self._needs_manual_translate():
                self._ripple_translate.xy = (float(self.x), float(self.y))
            else:
                self._ripple_translate.xy = (0.0, 0.0)

        self._ripple_rect.pos = (0.0, 0.0)
        self._ripple_rect.size = (w, h)

        if hasattr(self, "radius"):
            self._ripple_rect.radius = self.radius

        if self._needs_manual_translate():
            local_x = float(self._touch_pos[0]) - float(self.x)
            local_y = float(self._touch_pos[1]) - float(self.y)
        else:
            local_x, local_y = self.to_local(
                self._touch_pos[0], self._touch_pos[1]
            )

        if self.ripple_color:
            c = self.ripple_color
            alpha = (
                float(c[3]) * float(self.ripple_alpha)
                if len(c) >= 4
                else float(self.ripple_alpha)
            )
            r_c = [float(c[0]), float(c[1]), float(c[2]), alpha]
        else:
            r_c = [1.0, 1.0, 1.0, float(self.ripple_alpha)]

        if self.sparkle_color:
            sc = self.sparkle_color
            s_c = [
                float(sc[0]),
                float(sc[1]),
                float(sc[2]),
                float(sc[3]) if len(sc) >= 4 else 1.0,
            ]
        else:
            s_c = [1.0, 1.0, 1.0, 1.0]

        radius = self.radius if hasattr(self, "radius") else [0, 0, 0, 0]

        if isinstance(radius, (int, float)):
            r_val = [float(radius)] * 4
        elif len(radius) == 1:
            r_val = [float(radius[0])] * 4
        elif len(radius) == 2:
            r_val = [
                float(radius[0]),
                float(radius[1]),
                float(radius[0]),
                float(radius[1]),
            ]
        elif len(radius) >= 4:
            r_val = [
                float(radius[0]),
                float(radius[1]),
                float(radius[2]),
                float(radius[3]),
            ]
        else:
            r_val = [0.0, 0.0, 0.0, 0.0]

        rc = self._ripple_rc
        rc["in_widgetPos"] = [0.0, 0.0]
        rc["in_widgetSize"] = [w, h]
        rc["in_touch"] = [float(local_x), float(local_y)]
        rc["in_progress"] = float(self._anim_progress)
        rc["in_noisePhase"] = float(self._noise_phase)
        rc["in_turbulencePhase"] = float(self._turb_phase)
        rc["in_radius"] = r_val
        rc["in_color"] = r_c
        rc["in_sparkleColor"] = s_c

        scale = self.ripple_scale if self.ripple_scale is not None else 2.75

        if self.ripple_origin_to_center:
            cx = w * 0.5
            cy = h * 0.5
            max_dist = math.sqrt(cx * cx + cy * cy)
            rc["in_maxRadius"] = float(max_dist) * scale
        else:
            rc["in_maxRadius"] = float(max(self._max_radius, 1.0)) * (
                scale / 2.75
            )

    def _set_canvas(self, *args):
        """
        Create the ripple :class:`~kivy.graphics.RenderContext` and bind
        properties.
        """

        if self._ripple_rc is not None or not self.ripple_effect:
            print("_set_canvas return")
            return

        self._ripple_rc = RenderContext(
            use_parent_projection=True,
            use_parent_modelview=True,
            clear_color=(0.0, 0.0, 0.0, 0.0),
        )
        self._ripple_rc.shader.vs = RIPPLE_VS
        self._ripple_rc.shader.fs = RIPPLE_FS

        with self._ripple_rc:
            self._ripple_translate = Translate(0.0, 0.0, 0.0)
            self._ripple_rect = RoundedRectangle(
                pos=(0.0, 0.0),
                size=self.size,
                radius=self.radius,
            )

        self.canvas.add(self._ripple_rc)

        self.bind(
            pos=self._update_uniforms,
            size=self._update_uniforms,
            radius=self._update_radius,
            _anim_progress=self._update_uniforms,
            _touch_pos=self._update_uniforms,
            _max_radius=self._update_uniforms,
            ripple_color=self._update_uniforms,
            sparkle_color=self._update_uniforms,
            ripple_alpha=self._update_uniforms,
            ripple_origin_to_center=self._update_uniforms,
            ripple_scale=self._update_uniforms,
        )
        if hasattr(self, "md_bg_color"):
            self.bind(md_bg_color=self._ensure_on_top)

        self._update_uniforms()

        Clock.schedule_once(self._ensure_on_top)

    def _needs_manual_translate(self) -> bool:
        """
        Return ``True`` if the widget does not offset its canvas like
        ``RelativeLayout``.
        """

        return not isinstance(self, RelativeLayout)

    def _ensure_on_top(self, *args):
        """Keep the ripple render context at the top of the widget's canvas."""

        if (
            self._reordering_canvas
            or self._ripple_rc is None
            or not self.ripple_effect
        ):
            print("_ensure_on_top return")
            return

        if self.canvas.children and self.canvas.children[-1] is self._ripple_rc:
            return

        self._reordering_canvas = True

        try:
            if self._ripple_rc in self.canvas.children:
                self.canvas.remove(self._ripple_rc)
            self.canvas.add(self._ripple_rc)
        finally:
            self._reordering_canvas = False

    def _on_ripple_effect_changed(self, instance, value):
        if value:
            if self._ripple_rc is None:
                Clock.schedule_once(self._set_canvas)
            elif self._ripple_rc not in self.canvas.children:
                self.canvas.add(self._ripple_rc)
                self._ensure_on_top()
        else:
            Animation.cancel_all(self, "_anim_progress")
            self.finish_ripple()
            if (
                self._ripple_rc is not None
                and self._ripple_rc in self.canvas.children
            ):
                self.canvas.remove(self._ripple_rc)


# Deprecated classes.


class _DeprecatedRippleMeta(type(Widget)):
    """Metaclass that automatically logs a warning when created."""

    def __call__(cls, *args, **kwargs):
        Logger.warning(
            f"KivyMD: Do not use more "
            f"`kivymd.uix.behaviors.{cls.__name__}` class. "
            f"Use `kivymd.uix.behaviors.RippleBehavior` class instead"
        )

        return super().__call__(*args, **kwargs)


class CircularRippleBehavior(RippleBehavior, metaclass=_DeprecatedRippleMeta):
    """
    Class circular a rectangular ripple effect.

    .. deprecated:: 3.0.0
    """


class RectangularRippleBehavior(
    RippleBehavior, metaclass=_DeprecatedRippleMeta
):
    """
    Class implements a rectangular ripple effect.

    .. deprecated:: 3.0.0
    """


class M3CircularRippleBehavior(RippleBehavior, metaclass=_DeprecatedRippleMeta):
    """
    Material 3 circular ripple behavior.

    .. versionadded:: 2.0.0

    .. deprecated:: 3.0.0
    """


class M3RectangularRippleBehavior(
    RippleBehavior, metaclass=_DeprecatedRippleMeta
):
    """
    Material 3 rectangular ripple behavior

    .. versionadded:: 2.0.0

    .. deprecated:: 3.0.0
    """
