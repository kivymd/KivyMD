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
from kivy.clock import Clock
from kivy.graphics import (
    Color,
    PopMatrix,
    PushMatrix,
    Rotate,
    RoundedRectangle,
    SmoothLine,
)
from kivy.properties import (
    ColorProperty,
    ListProperty,
    NumericProperty,
    ReferenceListProperty,
    StringProperty,
    VariableListProperty,
)
from kivy.uix.relativelayout import RelativeLayout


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
        """
        Fired when the values of :attr:`pos` change.

        Updates :attr:`_background_origin` using :attr:`background_origin` if
        set, or falls back to the widget's :attr:`center`.
        """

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
        """
        Initialize internal state flags and instruction references, bind
        geometry and style properties, and lazily create active canvas
        instructions.
        """

        self._bg_init_done = False
        self._bg_created = False
        self._rotate_created = False
        self._outline_created = False

        self._push_matrix: PushMatrix | None = None
        self._rotate_instr: Rotate | None = None
        self._pop_matrix: PopMatrix | None = None

        self._bg_color_instr: Color | None = None
        self._bg_rect_instr: RoundedRectangle | None = None

        self._line_color_instr: Color | None = None
        self._line_instr: SmoothLine | None = None

        super().__init__(**kwarg)

        self._md_bg_color = self.md_bg_color
        self._bg_init_done = True

        self.bind(
            pos=self._on_geometry_or_style_change,
            size=self._on_geometry_or_style_change,
            center=self._on_geometry_or_style_change,
            radius=self._on_geometry_or_style_change,
            background=self._on_bg_trigger,
            _md_bg_color=self._on_bg_trigger,
            angle=self._on_rotate_trigger,
            background_origin=self._on_rotate_trigger,
            line_color=self._on_outline_trigger,
            line_width=self._on_outline_trigger,
        )

        if self._has_bg_value():
            self._ensure_bg_instructions()
            self._update_bg_instructions()

        if self._has_rotate_value():
            self._ensure_rotate_instructions()
            self._update_rotate_instructions()

        if self._has_outline_value():
            self._ensure_outline_instructions()
            self._update_outline_instructions()

        Clock.schedule_once(self._ensure_matrix_balance, 0)

    @staticmethod
    def _is_non_zero_color(color) -> bool:
        """
        Return ``True`` if ``color`` has at least 4 components and alpha > 0.
        """

        return bool(color and len(color) >= 4 and color[3] > 0)

    def _has_bg_value(self) -> bool:
        """
        Return ``True`` if a background image or non-transparent color is set.
        """

        return (
            bool(self.background)
            or self._is_non_zero_color(self.md_bg_color)
            or self._is_non_zero_color(self._md_bg_color)
        )

    def _has_rotate_value(self) -> bool:
        """Return ``True`` if a rotation angle or rotation origin is configured."""

        return bool(self.angle) or bool(self.background_origin)

    def _has_outline_value(self) -> bool:
        """Return ``True`` if a visible outline color is set."""

        return self._is_non_zero_color(self.line_color)

    def _get_radius(self) -> list:
        """Return corner radii as a 4-element list."""

        return list(self.radius) if self.radius else [0, 0, 0, 0]

    def _get_local_pos(self) -> tuple[float, float]:
        """
        Return ``(0, 0)`` for :class:`~kivy.uix.relativelayout.RelativeLayout`
        or ``(self.x, self.y)`` for standard widgets.
        """

        if isinstance(self, RelativeLayout):
            return (0, 0)

        return (self.x, self.y)

    def _canvas_insert_start(self) -> int:
        """
        Return the insertion index in ``self.canvas`` right after
        ``canvas.before`` if it exists, or ``0`` otherwise.
        """

        if self.canvas is None:
            return 0

        if self.canvas.has_before:
            try:
                return self.canvas.children.index(self.canvas.before) + 1
            except ValueError:
                pass

        return 0

    def _first_own_instruction_index(self) -> int:
        """
        Return the index of the first already-created instruction belonging to
        this behavior, or the base canvas insertion index.
        """

        children = self.canvas.children

        for instr in (
            self._push_matrix,
            self._bg_color_instr,
            self._line_color_instr,
        ):
            if instr is not None:
                try:
                    return children.index(instr)
                except ValueError:
                    pass

        return self._canvas_insert_start()

    def _last_own_instruction_index(self) -> int:
        """
        Return the index immediately after the last already-created instruction
        belonging to this behavior, or the base canvas insertion index.
        """

        children = self.canvas.children

        for instr in (
            self._pop_matrix,
            self._line_instr,
            self._bg_rect_instr,
            self._rotate_instr,
        ):
            if instr is not None:
                try:
                    return children.index(instr) + 1
                except ValueError:
                    pass

        return self._canvas_insert_start()

    def _ensure_matrix_balance(self, *args) -> None:
        """
        Ensure unmatched :class:`~kivy.graphics.PushMatrix` instructions in
        ``canvas.before`` / ``canvas.after`` are closed by appending missing
        :class:`~kivy.graphics.PopMatrix` instructions to ``canvas.after``.
        """

        if self.canvas is None or not self.canvas.has_before:
            return

        before_children = self.canvas.before.children
        after_children = (
            self.canvas.after.children if self.canvas.has_after else []
        )

        pushes = sum(isinstance(i, PushMatrix) for i in before_children) + sum(
            isinstance(i, PushMatrix) for i in after_children
        )
        pops = sum(isinstance(i, PopMatrix) for i in before_children) + sum(
            isinstance(i, PopMatrix) for i in after_children
        )

        missing = pushes - pops

        if missing > 0:
            for _ in range(missing):
                self.canvas.after.add(PopMatrix())

    def _update_rotate_instructions(self) -> None:
        """
        Synchronize rotation angle and origin point with current widget state.
        """

        self.update_background_origin(self, self.pos)

        if not self._rotate_created or self._rotate_instr is None:
            return

        self._rotate_instr.angle = self.angle
        self._rotate_instr.origin = [
            float(self._background_origin[0]),
            float(self._background_origin[1]),
        ]

    def _update_bg_instructions(self) -> None:
        """
        Synchronize background color, image source, position, size, and radius.
        """

        if not self._bg_created:
            return

        has_bg = bool(
            self._md_bg_color and (self._md_bg_color[3] > 0 or self.background)
        )
        radius = self._get_radius()

        if self._bg_color_instr is not None:
            self._bg_color_instr.rgba = (
                self._md_bg_color if has_bg else [0, 0, 0, 0]
            )

        if self._bg_rect_instr is not None:
            self._bg_rect_instr.size = list(self.size) if has_bg else [0, 0]
            self._bg_rect_instr.pos = (
                list(self._get_local_pos()) if has_bg else [0, 0]
            )
            self._bg_rect_instr.radius = radius
            self._bg_rect_instr.source = self.background

    def _update_outline_instructions(self) -> None:
        """Synchronize outline color, width, and rounded rectangle geometry."""

        if not self._outline_created:
            return

        has_line = bool(
            self.line_color
            and len(self.line_color) >= 4
            and self.line_color[3] > 0
            and self.line_width > 0
        )
        radius = self._get_radius()
        lx, ly = self._get_local_pos()

        if self._line_color_instr is not None:
            self._line_color_instr.rgba = (
                self.line_color if has_line else (0, 0, 0, 0)
            )

        if self._line_instr is not None:
            self._line_instr.width = self.line_width if has_line else 0.001
            self._line_instr.rounded_rectangle = (
                [lx, ly, self.width, self.height, *radius]
                if has_line
                else [0, 0, 0, 0, 0]
            )

    def _on_bg_trigger(self, *args) -> None:
        """
        Ensure and update background instructions when background properties
        change.
        """

        if self._has_bg_value():
            self._ensure_bg_instructions()
        self._update_bg_instructions()

    def _on_rotate_trigger(self, *args) -> None:
        """
        Ensure and update rotation instructions when angle or origin changes.
        """

        if self._has_rotate_value():
            self._ensure_rotate_instructions()
        self._update_rotate_instructions()

    def _on_outline_trigger(self, *args) -> None:
        """
        Ensure and update outline instructions when line color or width
        changes.
        """

        if self._has_outline_value():
            self._ensure_outline_instructions()
        self._update_outline_instructions()

    def _on_geometry_or_style_change(self, *args) -> None:
        """
        Update all already created canvas instructions on geometry or radius
        changes.
        """

        if self._rotate_created:
            self._update_rotate_instructions()
        if self._bg_created:
            self._update_bg_instructions()
        if self._outline_created:
            self._update_outline_instructions()

    def _ensure_rotate_instructions(self) -> None:
        """
        Lazily create :class:`~kivy.graphics.PushMatrix`,
        :class:`~kivy.graphics.Rotate`, and :class:`~kivy.graphics.PopMatrix`
        in ``self.canvas`` wrapping this behavior's own instructions.
        """

        if self._rotate_created or self.canvas is None:
            return

        self._rotate_created = True
        self.update_background_origin(self, self.pos)

        self._push_matrix = PushMatrix()
        self._rotate_instr = Rotate(
            angle=self.angle,
            origin=[
                float(self._background_origin[0]),
                float(self._background_origin[1]),
            ],
        )
        self._pop_matrix = PopMatrix()

        start_idx = self._first_own_instruction_index()
        end_idx = self._last_own_instruction_index()

        self.canvas.insert(end_idx, self._pop_matrix)
        self.canvas.insert(start_idx, self._rotate_instr)
        self.canvas.insert(start_idx, self._push_matrix)

    def _ensure_bg_instructions(self) -> None:
        """
        Lazily create background :class:`~kivy.graphics.Color` and
        :class:`~kivy.graphics.RoundedRectangle` instructions in
        ``self.canvas``.
        """

        if self._bg_created or self.canvas is None:
            return

        self._bg_created = True

        self._bg_color_instr = Color(
            group="backgroundcolor-behavior-bg-color",
            rgba=[0, 0, 0, 0],
        )
        self._bg_rect_instr = RoundedRectangle(
            group="Background_instruction",
            size=[0, 0],
            pos=[0, 0],
            radius=self._get_radius(),
            source=self.background,
        )

        if self._outline_created and self._line_color_instr is not None:
            try:
                idx = self.canvas.children.index(self._line_color_instr)
            except ValueError:
                idx = self._canvas_insert_start()
        elif self._rotate_created and self._rotate_instr is not None:
            try:
                idx = self.canvas.children.index(self._rotate_instr) + 1
            except ValueError:
                idx = self._canvas_insert_start()
        else:
            idx = self._canvas_insert_start()

        self.canvas.insert(idx, self._bg_rect_instr)
        self.canvas.insert(idx, self._bg_color_instr)

    def _ensure_outline_instructions(self) -> None:
        """
        Lazily create outline :class:`~kivy.graphics.Color` and
        :class:`~kivy.graphics.SmoothLine` instructions in ``self.canvas``.
        """

        if self._outline_created or self.canvas is None:
            return

        self._outline_created = True

        self._line_color_instr = Color(rgba=[0, 0, 0, 0])
        self._line_instr = SmoothLine(
            width=self.line_width if self.line_width > 0 else 0.001,
            rounded_rectangle=[0, 0, 0, 0, 0],
        )

        if self._bg_created and self._bg_rect_instr is not None:
            try:
                idx = self.canvas.children.index(self._bg_rect_instr) + 1
            except ValueError:
                idx = self._canvas_insert_start()
        elif self._rotate_created and self._rotate_instr is not None:
            try:
                idx = self.canvas.children.index(self._rotate_instr) + 1
            except ValueError:
                idx = self._canvas_insert_start()
        else:
            idx = self._canvas_insert_start()

        self.canvas.insert(idx, self._line_instr)
        self.canvas.insert(idx, self._line_color_instr)

    def on_md_bg_color(self, instance, color: list | str) -> None:
        """
        Fired when the values of :attr:`md_bg_color` change.

        Creates background instructions lazily if needed and animates
        :attr:`_md_bg_color` when theme style switch animation is enabled.
        """

        if self._bg_init_done and self._is_non_zero_color(color):
            self._ensure_bg_instructions()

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
