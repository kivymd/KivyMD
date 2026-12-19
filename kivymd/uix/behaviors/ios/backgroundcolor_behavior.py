from __future__ import annotations

__all__ = ("IOSBackgroundColorBehavior",)

import math

from kivy.atlas import CoreImage
from kivy.graphics import (
    Color,
    InstructionGroup,
    Mesh,
    PopMatrix,
    PushMatrix,
    Rotate,
    SmoothLine,
)
from kivy.graphics.texture import Texture
from kivy.properties import ColorProperty, ListProperty, ObjectProperty
from kivy.uix.relativelayout import RelativeLayout

from kivymd.uix.behaviors import BaseBackgroundColorBehavior

_WHITE_TEXTURE: Texture | None = None


def _get_white_texture() -> Texture:
    """
    Return a lazily created shared 1x1 white RGBA texture so ``Mesh`` never
    inherits a previously bound texture when ``_texture`` is ``None``.
    """

    global _WHITE_TEXTURE

    if _WHITE_TEXTURE is None:
        texture = Texture.create(size=(1, 1), colorfmt="rgba")
        texture.blit_buffer(
            b"\xff\xff\xff\xff", colorfmt="rgba", bufferfmt="ubyte"
        )
        _WHITE_TEXTURE = texture

    return _WHITE_TEXTURE


class IOSBackgroundColorBehavior(BaseBackgroundColorBehavior):
    """
    An abstract base class for managing graphical background properties for
    iOS-style widgets with lazy canvas instruction creation.
    """

    bg_color = ColorProperty([0, 0, 0, 0])
    """
    The background color of the widget.

    :attr:`bg_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    _bg_color = ColorProperty([0, 0, 0, 0])
    _line_color = ColorProperty([0, 0, 0, 0])

    _squircle_vertices = ListProperty([])
    _squircle_indices = ListProperty([])
    _squircle_line_points = ListProperty([])

    _texture = ObjectProperty(None, allownone=True)

    def __init__(self, **kwarg) -> None:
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
        self._bg_mesh_instr: Mesh | None = None

        self._line_color_instr: Color | None = None
        self._line_instr: SmoothLine | None = None

        self._bg_group: InstructionGroup | None = None

        super().__init__(**kwarg)

        self._bg_color = (
            self.bg_color if self.bg_color is not None else [0, 0, 0, 0]
        )
        self._line_color = (
            self.line_color if self.line_color is not None else [0, 0, 0, 0]
        )
        self._bg_init_done = True

        self.bind(
            pos=self._on_geometry_or_style_change,
            size=self._on_geometry_or_style_change,
            center=self._on_geometry_or_style_change,
            radius=self._on_geometry_or_style_change,
            _bg_color=self._on_bg_trigger,
            _texture=self._on_bg_trigger,
            angle=self._on_rotate_trigger,
            background_origin=self._on_rotate_trigger,
            _line_color=self._on_outline_trigger,
            line_width=self._on_outline_trigger,
        )

        if self.background:
            self._update_texture(self, self.background)

        if self._has_bg_value():
            self._ensure_bg_instructions()
        if self._has_outline_value():
            self._ensure_outline_instructions()
        if self._has_rotate_value():
            self._ensure_rotate_instructions()
            self._update_rotate_instructions()

        if self._bg_created or self._outline_created:
            self._update_squircle_mesh()
            self._update_bg_instructions()
            self._update_outline_instructions()

    @staticmethod
    def _is_non_zero_color(color) -> bool:
        """
        Return ``True`` if ``color`` has at least 4 components and alpha > 0.
        """

        return bool(color and len(color) >= 4 and color[3] > 0)

    def _has_bg_value(self) -> bool:
        """
        Return ``True`` if a background texture/path or non-transparent color
        is set.
        """

        return (
            self._texture is not None
            or bool(self.background)
            or self._is_non_zero_color(self.bg_color)
            or self._is_non_zero_color(self._bg_color)
        )

    def _has_rotate_value(self) -> bool:
        """
        Return ``True`` if a rotation angle or rotation origin is configured.
        """

        return bool(self.angle) or bool(self.background_origin)

    def _has_outline_value(self) -> bool:
        """
        Return ``True`` if a visible outline color and positive width are set.
        """

        return (
            self._is_non_zero_color(self._line_color)
            or self._is_non_zero_color(self.line_color)
        ) and self.line_width > 0

    def _sync_bg_group(self) -> None:
        """
        Keep rotation, background, and outline instructions ordered inside a
        dedicated ``InstructionGroup`` in ``self.canvas.before``.
        """

        if self.canvas is None:
            return

        if self._bg_group is None:
            self._bg_group = InstructionGroup()
            self.canvas.before.add(self._bg_group)

        group = self._bg_group
        group.clear()

        if self._rotate_created:
            group.add(self._push_matrix)
            group.add(self._rotate_instr)
        if self._bg_created:
            group.add(self._bg_color_instr)
            group.add(self._bg_mesh_instr)
        if self._outline_created:
            group.add(self._line_color_instr)
            group.add(self._line_instr)
        if self._rotate_created:
            group.add(self._pop_matrix)

    def _ensure_rotate_instructions(self) -> None:
        """
        Lazily create rotation instructions wrapping this behavior's
        background and outline instructions in ``self.canvas.before``.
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
        self._sync_bg_group()

    def _ensure_bg_instructions(self) -> None:
        """
        Lazily create background :class:`~kivy.graphics.Color` and
        :class:`~kivy.graphics.Mesh` instructions in ``self.canvas.before``.
        """

        if self._bg_created or self.canvas is None:
            return

        self._bg_created = True

        self._bg_color_instr = Color(rgba=[0, 0, 0, 0])
        self._bg_mesh_instr = Mesh(
            group="IOS_Background_instruction",
            vertices=[],
            indices=[],
            mode="triangle_fan",
            texture=(
                self._texture
                if self._texture is not None
                else _get_white_texture()
            ),
        )
        self._sync_bg_group()

    def _ensure_outline_instructions(self) -> None:
        """
        Lazily create outline :class:`~kivy.graphics.Color` and
        :class:`~kivy.graphics.SmoothLine` instructions in
        ``self.canvas.before``.
        """

        if self._outline_created or self.canvas is None:
            return

        self._outline_created = True

        self._line_color_instr = Color(
            group="ios-backgroundcolor-behavior-line-color",
            rgba=(0, 0, 0, 0),
        )
        self._line_instr = SmoothLine(
            group="IOS_Background_line_instruction",
            points=[],
            width=self.line_width if self.line_width > 0 else 0.001,
            close=True,
        )
        self._sync_bg_group()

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
        Synchronize background color, texture, and squircle mesh geometry.
        """

        if not self._bg_created:
            return

        has_texture = self._texture is not None
        has_bg = has_texture or self._is_non_zero_color(self._bg_color)

        if self._bg_color_instr is not None:
            if has_texture:
                self._bg_color_instr.rgba = (1, 1, 1, 1)
            elif has_bg:
                self._bg_color_instr.rgba = self._bg_color
            else:
                self._bg_color_instr.rgba = [0, 0, 0, 0]

        if self._bg_mesh_instr is not None:
            self._bg_mesh_instr.texture = (
                self._texture if has_texture else _get_white_texture()
            )
            self._bg_mesh_instr.vertices = (
                self._squircle_vertices if has_bg else []
            )
            self._bg_mesh_instr.indices = (
                self._squircle_indices if has_bg else []
            )

    def _update_outline_instructions(self) -> None:
        """
        Synchronize outline color, width, and squircle border points.
        """

        if not self._outline_created:
            return

        has_line = (
            self._is_non_zero_color(self._line_color) and self.line_width > 0
        )

        if self._line_color_instr is not None:
            self._line_color_instr.rgba = (
                self._line_color if has_line else (0, 0, 0, 0)
            )

        if self._line_instr is not None:
            self._line_instr.width = self.line_width if has_line else 0.001
            self._line_instr.points = (
                self._squircle_line_points if has_line else []
            )

    def _on_bg_trigger(self, *args) -> None:
        """
        Ensure and update background instructions when background properties
        change.
        """

        if self._has_bg_value():
            was_created = self._bg_created
            self._ensure_bg_instructions()

            if not was_created:
                self._update_squircle_mesh()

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
            was_created = self._outline_created
            self._ensure_outline_instructions()

            if not was_created:
                self._update_squircle_mesh()

        self._update_outline_instructions()

    def _on_geometry_or_style_change(self, *args) -> None:
        """
        Update active canvas instructions and squircle mesh on geometry or
        radius changes.
        """

        if self._rotate_created:
            self._update_rotate_instructions()

        if self._bg_created or self._outline_created:
            self._update_squircle_mesh()
            if self._bg_created:
                self._update_bg_instructions()
            if self._outline_created:
                self._update_outline_instructions()

    def on_background(self, instance, value: str) -> None:
        """Fired when the values of :attr:`background` change."""

        self._update_texture(instance, value)

    def on_bg_color(self, instance, color: list | str) -> None:
        """Fired when the values of :attr:`bg_color` change."""

        target_color = color if color is not None else [0, 0, 0, 0]

        if self._bg_init_done and self._is_non_zero_color(target_color):
            self._ensure_bg_instructions()

        self._bg_color = target_color

    def on_line_color(self, instance, color: list | str) -> None:
        """Fired when the values of :attr:`line_color` change."""

        target_color = color if color is not None else [0, 0, 0, 0]

        if (
            self._bg_init_done
            and self._is_non_zero_color(target_color)
            and self.line_width > 0
        ):
            self._ensure_outline_instructions()

        self._line_color = target_color

    def _update_texture(self, instance, value: str) -> None:
        """Load a background texture from ``value`` or clear it."""

        if value:
            try:
                self._texture = CoreImage(value).texture
            except Exception:
                self._texture = None
        else:
            self._texture = None

    def _update_squircle_mesh(self, *args) -> None:
        """Recompute squircle mesh vertices, indices, and outline points."""

        w, h = self.width, self.height

        if w <= 0 or h <= 0:
            self._squircle_vertices = []
            self._squircle_indices = []
            self._squircle_line_points = []

            return

        is_relative = isinstance(self, RelativeLayout)
        x = 0.0 if is_relative else self.x
        y = 0.0 if is_relative else self.y

        r = self.radius[0] if self.radius else 0

        def get_uv(px, py):
            u = (px - x) / w
            v = 1.0 - ((py - y) / h)

            return u, v

        if r <= 0:
            pts = [(x, y + h), (x + w, y + h), (x + w, y), (x, y)]
            cx, cy = x + w / 2.0, y + h / 2.0
            cu, cv = get_uv(cx, cy)

            vertices = [cx, cy, cu, cv]
            line_pts = []

            for px, py in pts:
                u, v = get_uv(px, py)
                vertices.extend((px, py, u, v))
                line_pts.extend((px, py))

            self._squircle_vertices = vertices
            self._squircle_indices = [0, 1, 2, 3, 4, 1]
            self._squircle_line_points = line_pts

            return

        K = 1.52866483
        r = min(r, min(w, h) / (2.0 * K))

        def cubic(p0, p1, p2, p3, steps=6):
            points = []

            for i in range(steps + 1):
                t = i / steps
                u = 1.0 - t
                px = (
                    u * u * u * p0[0]
                    + 3.0 * u * u * t * p1[0]
                    + 3.0 * u * t * t * p2[0]
                    + t * t * t * p3[0]
                )
                py = (
                    u * u * u * p0[1]
                    + 3.0 * u * u * t * p1[1]
                    + 3.0 * u * t * t * p2[1]
                    + t * t * t * p3[1]
                )
                points.append((px, py))

            return points

        def TL(a, b):
            return (x + a * r, y + h - b * r)

        def TR(a, b):
            return (x + w - a * r, y + h - b * r)

        def BR(a, b):
            return (x + w - a * r, y + b * r)

        def BL(a, b):
            return (x + a * r, y + b * r)

        pts = []

        def add_line(point):
            if not pts or point != pts[-1]:
                pts.append(point)

        def add_curve(p0, p1, p2, p3):
            curve = cubic(p0, p1, p2, p3)

            if pts and curve:
                curve = curve[1:]

            pts.extend(curve)

        add_line(TL(K, 0))
        add_line(TR(K, 0))

        add_curve(
            TR(K, 0),
            TR(1.08849323, 0),
            TR(0.86840689, 0),
            TR(0.66993427, 0.06549600),
        )
        add_line(TR(0.63149399, 0.07491100))
        add_curve(
            TR(0.63149399, 0.07491100),
            TR(0.37282392, 0.16905899),
            TR(0.16906013, 0.37282401),
            TR(0.07491176, 0.63149399),
        )
        add_curve(
            TR(0.07491176, 0.63149399),
            TR(0.0, 0.86840701),
            TR(0.0, 1.08849299),
            TR(0.0, K),
        )

        add_line(BR(0, K))

        add_curve(
            BR(0, K),
            BR(0, 1.08849323),
            BR(0, 0.86840689),
            BR(0.06549569, 0.66993493),
        )
        add_line(BR(0.07491111, 0.63149399))
        add_curve(
            BR(0.07491111, 0.63149399),
            BR(0.16905883, 0.37282392),
            BR(0.37282392, 0.16905883),
            BR(0.63149399, 0.07491111),
        )
        add_curve(
            BR(0.63149399, 0.07491111),
            BR(0.86840689, 0.0),
            BR(1.08849323, 0.0),
            BR(K, 0.0),
        )

        add_line(BL(K, 0))

        add_curve(
            BL(K, 0),
            BL(1.08849299, 0.0),
            BL(0.86840701, 0.0),
            BL(0.66993397, 0.06549569),
        )
        add_line(BL(0.63149399, 0.07491111))
        add_curve(
            BL(0.63149399, 0.07491111),
            BL(0.37282401, 0.16905883),
            BL(0.16906001, 0.37282392),
            BL(0.07491100, 0.63149399),
        )
        add_curve(
            BL(0.07491100, 0.63149399),
            BL(0.0, 0.86840689),
            BL(0.0, 1.08849323),
            BL(0.0, K),
        )

        add_line(TL(0, K))

        add_curve(
            TL(0, K),
            TL(0.0, 1.08849299),
            TL(0.0, 0.86840701),
            TL(0.06549600, 0.66993397),
        )
        add_line(TL(0.07491100, 0.63149399))
        add_curve(
            TL(0.07491100, 0.63149399),
            TL(0.16906001, 0.37282401),
            TL(0.37282401, 0.16906001),
            TL(0.63149399, 0.07491100),
        )
        add_curve(
            TL(0.63149399, 0.07491100),
            TL(0.86840701, 0.0),
            TL(1.08849299, 0.0),
            TL(K, 0.0),
        )

        unique_pts = []

        for px, py in pts:
            if not unique_pts:
                unique_pts.append((px, py))
                continue
            lx, ly = unique_pts[-1]

            if math.hypot(px - lx, py - ly) > 0.001:
                unique_pts.append((px, py))

        cx = x + w / 2.0
        cy = y + h / 2.0
        cu, cv = get_uv(cx, cy)

        vertices = [cx, cy, cu, cv]
        line_pts = []

        for px, py in unique_pts:
            u, v = get_uv(px, py)
            vertices.extend((px, py, u, v))
            line_pts.extend((px, py))

        self._squircle_vertices = vertices
        self._squircle_indices = list(range(len(unique_pts) + 1))
        self._squircle_indices.append(1)
        self._squircle_line_points = line_pts
