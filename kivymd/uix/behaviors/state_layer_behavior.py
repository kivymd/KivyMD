"""
Behaviors/State Layer
=====================

Provides :class:`~StateLayerBehavior`, a mixin built on top of
:class:`~kivymd.uix.behaviors.focus_behavior.StateFocusBehavior` that renders
`Material Design 3` state layers (hover, press, drag, and disabled overlays)
on ``canvas.after`` using a ``RoundedRectangle`` colored by
:attr:`~StateLayerBehavior.state_layer_color`.

The class also defines default `Material Design 3` opacity properties for
disabled states across `KivyMD` components (such as buttons, cards, chips,
switches, checkboxes, list items, and text fields) and updates
:attr:`~StateLayerBehavior.state_layer_color` in response to interaction and
``disabled`` state changes.

.. seealso::

   `Material Design spec, State layers <https://m3.material.io/foundations/interaction/states/state-layers>`_

Example
=======

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.metrics import dp
            from kivy.properties import ListProperty, StringProperty
            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors.state_layer_behavior import StateLayerBehavior
            from kivymd.uix.boxlayout import MDBoxLayout

            KV = '''
            <InteractiveTile>:
                orientation: "vertical"
                padding: dp(16)
                spacing: dp(6)
                size_hint: None, None
                size: dp(240), dp(120)
                radius: [dp(16), ]
                md_bg_color: app.theme_cls.surfaceContainerLowColor
                _md_bg_color: self.md_bg_color

                MDLabel:
                    text: root.title
                    font_style: "Title"
                    role: "medium"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.onSurfaceColor

                MDLabel:
                    id: subtitle
                    text: root.subtitle
                    font_style: "Body"
                    role: "small"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.onSurfaceVariantColor

            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                InteractiveTile:
                    id: tile
                    title: "Hover or Press Me"
                    subtitle: "Uses StateLayerBehavior overlay"
                    pos_hint: {"center_x": .5, "center_y": .5}
                    focus_behavior: True
                    on_leave:
                        self.state_layer_color = [0, 0, 0, 0]
                        self.ids.subtitle.text = "Uses StateLayerBehavior leave"
                    on_enter:
                        self.state_layer_color = app.theme_cls.onSurfaceColor[:-1] + [self.state_hover]
                        self.ids.subtitle.text = "Uses StateLayerBehavior enter"
                    on_press:
                        self.state_layer_color = app.theme_cls.onSurfaceColor[:-1] + [self.state_press]
                        self.ids.subtitle.text = "Uses StateLayerBehavior pressed"
                    on_release:
                        self.state_layer_color = app.theme_cls.onSurfaceColor[:-1] + [self.state_hover]
                        self.ids.subtitle.text = "Uses StateLayerBehavior released"
            '''


            class InteractiveTile(ButtonBehavior, StateLayerBehavior, MDBoxLayout):
                title = StringProperty("")
                subtitle = StringProperty("")
                radius = ListProperty([dp(16)])


            class ExampleApp(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            ExampleApp().run()

    .. tab:: Declarative python style

        .. code-block:: python

            from kivy.metrics import dp
            from kivy.properties import ListProperty, StringProperty
            from kivy.uix.behaviors import ButtonBehavior

            from kivymd.app import MDApp
            from kivymd.uix.behaviors.state_layer_behavior import StateLayerBehavior
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.label import MDLabel
            from kivymd.uix.screen import MDScreen


            class InteractiveTile(ButtonBehavior, StateLayerBehavior, MDBoxLayout):
                title = StringProperty("")
                subtitle = StringProperty("")
                radius = ListProperty([dp(16), ])

                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.orientation = "vertical"
                    self.padding = dp(16)
                    self.spacing = dp(6)
                    self.size_hint = (None, None)
                    self.size = (dp(240), dp(120))
                    self.focus_behavior = True

                    self.widgets = [
                        MDLabel(
                            text=self.title,
                            font_style="Title",
                            role="medium",
                            theme_text_color="Custom",
                        ),
                        MDLabel(
                            id="subtitle",
                            text=self.subtitle,
                            font_style="Body",
                            role="small",
                            theme_text_color="Custom",
                        )
                    ]

                def on_enter(self, *args):
                    super().on_enter()

                    self.state_layer_color = self.theme_cls.onSurfaceColor[:-1] + [
                        self.state_hover
                    ]
                    self.get_ids().subtitle.text = "Uses StateLayerBehavior enter"

                def on_leave(self, *args):
                    super().on_leave()

                    self.state_layer_color = [0, 0, 0, 0]
                    self.get_ids().subtitle.text = "Uses StateLayerBehavior leave"

                def on_press(self, *args):
                    super().on_press(*args)

                    self.state_layer_color = self.theme_cls.onSurfaceColor[:-1] + [
                        self.state_press
                    ]
                    self.get_ids().subtitle.text = "Uses StateLayerBehavior pressed"

                def on_release(self, *args):
                    super().on_release(*args)

                    self.state_layer_color = self.theme_cls.onSurfaceColor[:-1] + [
                        self.state_hover
                    ]
                    self.get_ids().subtitle.text = "Uses StateLayerBehavior released"


            class ExampleApp(MDApp):
                def build(self):
                    self.theme_cls.theme_style = "Dark"
                    return MDScreen(
                        InteractiveTile(
                            title="Hover or Press Me",
                            subtitle="Uses StateLayerBehavior overlay",
                            pos_hint={"center_x": 0.5, "center_y": 0.5},
                            md_bg_color=self.theme_cls.surfaceContainerLowColor,
                        ),
                        md_bg_color=self.theme_cls.backgroundColor
                    )


            ExampleApp().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/state-layer-behavior-example.gif
    :align: center
"""

from kivy import platform
from kivy.graphics import (
    Color,
    InstructionGroup,
    PopMatrix,
    PushMatrix,
    Rotate,
    RoundedRectangle,
)
from kivy.properties import BooleanProperty, ColorProperty, NumericProperty

from kivymd.uix.behaviors.focus_behavior import StateFocusBehavior

# TODO: Add methods `set_text_color` and `set_icon_color`
#  (methods that set the color of text and icons in the state
#  `on_enter` and `on_leave` and `pressed`).

_STATE_LAYER_WIDGET_NAMES = (
    "MDCard",
    "MDTextField",
    "MDIconButton",
    "MDButton",
    "MDFabButton",
    "MDExtendedFabButton",
    "MDSegmentedButton",
    "MDChip",
    "MDSwitch",
    "MDCheckbox",
    "MDListItem",
    "BaseListItem",
    "MDTabsItem",
    "MDNavigationDrawerItem",
)
_WIDGET_NAME_CACHE: dict[type, str | None] = {}


class StateLayerBehavior(StateFocusBehavior):
    state_layer_color = ColorProperty([0, 0, 0, 0])
    """
    The color of the layer state.

    :attr:`state_layer_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    state_hover = NumericProperty(0.08)
    """
    The transparency level of the layer as a percentage when hovering.

    :attr:`state_hover` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.08`.
    """

    state_press = NumericProperty(0.12)
    """
    The transparency level of the layer as a percentage when pressed.

    :attr:`state_press` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.12`.
    """

    state_drag = NumericProperty(0.16)
    """
    The transparency level of the layer as a percentage when dragged.

    :attr:`state_drag` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.16`.
    """

    _state_layer = BooleanProperty(False)
    """
    Lazy flag that enables state layer canvas instructions for widgets
    in :data:`_STATE_LAYER_WIDGET_NAMES`.

    :attr:`_state_layer` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    # The transparency value of the disabled state.
    # These values are specified in the M3 specification.

    # -------------------------------------------------------------------------
    #                            MDIconButton
    # -------------------------------------------------------------------------

    # Filled.
    icon_button_filled_opacity_value_disabled_container = NumericProperty(0.12)
    icon_button_filled_opacity_value_disabled_icon = NumericProperty(0.38)

    # Tonal.
    icon_button_tonal_opacity_value_disabled_container = NumericProperty(0.12)
    icon_button_tonal_opacity_value_disabled_icon = NumericProperty(0.38)

    # Outlined.
    icon_button_outlined_opacity_value_disabled_container = NumericProperty(
        0.12
    )
    icon_button_outlined_opacity_value_disabled_line = NumericProperty(0.12)
    icon_button_outlined_opacity_value_disabled_icon = NumericProperty(0.38)

    # Standard.
    icon_button_standard_opacity_value_disabled_icon = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                              MDFabButton
    # -------------------------------------------------------------------------

    fab_button_opacity_value_disabled_container = NumericProperty(0.12)
    fab_button_opacity_value_disabled_icon = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                              MDButton
    # -------------------------------------------------------------------------

    # Filled.
    button_filled_opacity_value_disabled_container = NumericProperty(0.12)
    button_filled_opacity_value_disabled_icon = NumericProperty(0.38)
    button_filled_opacity_value_disabled_text = NumericProperty(0.38)

    # Tonal.
    button_tonal_opacity_value_disabled_container = NumericProperty(0.12)
    button_tonal_opacity_value_disabled_icon = NumericProperty(0.38)
    button_tonal_opacity_value_disabled_text = NumericProperty(0.38)

    # Outlined.
    button_outlined_opacity_value_disabled_container = NumericProperty(0.12)
    button_outlined_opacity_value_disabled_line = NumericProperty(0.12)
    button_outlined_opacity_value_disabled_icon = NumericProperty(0.38)
    button_outlined_opacity_value_disabled_text = NumericProperty(0.38)

    # Elevated.
    button_elevated_opacity_value_disabled_container = NumericProperty(0.12)
    button_elevated_opacity_value_disabled_icon = NumericProperty(0.38)
    button_elevated_opacity_value_disabled_text = NumericProperty(0.38)

    # Text.
    button_text_opacity_value_disabled_icon = NumericProperty(0.38)
    button_text_opacity_value_disabled_text = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                               MDLabel
    # -------------------------------------------------------------------------

    label_opacity_value_disabled_text = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                               MDCard
    # -------------------------------------------------------------------------

    card_filled_opacity_value_disabled_state_container = NumericProperty(0.38)
    card_outlined_opacity_value_disabled_state_container = NumericProperty(0.12)
    card_opacity_value_disabled_state_elevated_container = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                         MDSegmentedButton
    # -------------------------------------------------------------------------

    segmented_button_opacity_value_disabled_container = NumericProperty(0.12)
    segmented_button_opacity_value_disabled_container_active = NumericProperty(
        0.38
    )
    segmented_button_opacity_value_disabled_line = NumericProperty(0.12)
    segmented_button_opacity_value_disabled_icon = NumericProperty(0.38)
    segmented_button_opacity_value_disabled_text = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                              MDChip
    # -------------------------------------------------------------------------

    chip_opacity_value_disabled_container = NumericProperty(0.12)
    chip_opacity_value_disabled_text = NumericProperty(0.38)
    chip_opacity_value_disabled_icon = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                              MDSwitch
    # -------------------------------------------------------------------------

    switch_opacity_value_disabled_line = NumericProperty(0.12)
    switch_opacity_value_disabled_container = NumericProperty(0.12)
    switch_thumb_opacity_value_disabled_container = NumericProperty(0.38)
    switch_opacity_value_disabled_icon = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                              MDCheckbox
    # -------------------------------------------------------------------------

    checkbox_opacity_value_disabled_container = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                                List
    # -------------------------------------------------------------------------

    list_opacity_value_disabled_container = NumericProperty(0.38)
    list_opacity_value_disabled_leading_avatar = NumericProperty(0.38)

    # -------------------------------------------------------------------------
    #                             MDTextField
    # -------------------------------------------------------------------------

    text_field_filled_opacity_value_disabled_state_container = NumericProperty(
        0.18
    )
    text_field_outlined_opacity_value_disabled_state_container = (
        NumericProperty(0)
    )
    text_field_opacity_value_disabled_max_length_label = NumericProperty(0.60)
    text_field_opacity_value_disabled_helper_text_label = NumericProperty(0.60)
    text_field_opacity_value_disabled_hint_text_label = NumericProperty(0.60)
    text_field_opacity_value_disabled_leading_icon = NumericProperty(0.60)
    text_field_opacity_value_disabled_trailing_icon = NumericProperty(0.60)
    text_field_opacity_value_disabled_line = NumericProperty(0.12)

    _state = 0.0
    _bg_color = (0, 0, 0, 0)
    _is_already_disabled = False
    _shadow_softness = [0, 0]
    _elevation_level = 0

    _state_layer_group: InstructionGroup | None = None
    _state_layer_rotate: Rotate | None = None
    _state_layer_color_inst: Color | None = None
    _state_layer_rect: RoundedRectangle | None = None
    _state_layer_bound_props: tuple[str, ...] = ()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if (
                "_state_layer" not in kwargs
                and self._match_widget_name(self) is not None
        ):
            self._state_layer = True

    def _is_state_layer_active(self) -> bool:
        """
        Returns ``True`` only for instances matching
        :data:`_STATE_LAYER_WIDGET_NAMES` with ``_state_layer`` enabled.
        """

        return bool(
            getattr(self, "_state_layer", False)
            and self._match_widget_name(self) is not None
        )

    def _get_state_layer_bindings(self) -> tuple[str, ...]:
        """Returns widget property names bound to update the state layer."""

        props = ["pos", "size"]

        for name in ("radius", "rotate_value_angle", "rotate_value_axis"):
            if self.property(name, quiet=True) is not None:
                props.append(name)

        return tuple(props)

    def _ensure_state_layer_instructions(self) -> None:
        """
        Lazily creates and attaches state layer instructions to canvas.after.
        """

        if not self._is_state_layer_active():
            self._remove_state_layer_instructions()

            return

        if self._state_layer_group is None:
            group = InstructionGroup()
            rotate = Rotate(
                angle=(
                    self.rotate_value_angle
                    if hasattr(self, "rotate_value_angle")
                    else 0
                ),
                axis=(
                    tuple(self.rotate_value_axis)
                    if hasattr(self, "rotate_value_axis")
                    else (0, 0, 1)
                ),
                origin=self.center,
            )
            color = Color(rgba=self.state_layer_color)
            rect = RoundedRectangle(
                group="State_layer_instruction",
                size=self.size,
                pos=self.pos,
                radius=self.radius if hasattr(self, "radius") else [0],
            )
            group.add(PushMatrix())
            group.add(rotate)
            group.add(color)
            group.add(rect)
            group.add(PopMatrix())

            self._state_layer_group = group
            self._state_layer_rotate = rotate
            self._state_layer_color_inst = color
            self._state_layer_rect = rect

        if self._state_layer_group not in self.canvas.after.children:
            self.canvas.after.add(self._state_layer_group)

        if not self._state_layer_bound_props:
            props = self._get_state_layer_bindings()

            for name in props:
                self.fbind(name, self._update_state_layer_canvas)

            self._state_layer_bound_props = props

        self._update_state_layer_canvas()

    def _remove_state_layer_instructions(self) -> None:
        """Detaches state layer instructions and unbinds tracked properties."""

        if self._state_layer_bound_props:
            for name in self._state_layer_bound_props:
                self.funbind(name, self._update_state_layer_canvas)
            self._state_layer_bound_props = ()

        if (
            self._state_layer_group is not None
            and self._state_layer_group in self.canvas.after.children
        ):
            self.canvas.after.remove(self._state_layer_group)

    def _update_state_layer_canvas(self, *args) -> None:
        """Synchronizes state layer canvas instructions with widget state."""

        if self._state_layer_group is None:
            return

        if self._state_layer_rotate is not None:
            self._state_layer_rotate.angle = (
                self.rotate_value_angle
                if hasattr(self, "rotate_value_angle")
                else 0
            )
            self._state_layer_rotate.axis = (
                tuple(self.rotate_value_axis)
                if hasattr(self, "rotate_value_axis")
                else (0, 0, 1)
            )
            self._state_layer_rotate.origin = self.center

        if self._state_layer_color_inst is not None:
            self._state_layer_color_inst.rgba = self.state_layer_color

        if self._state_layer_rect is not None:
            self._state_layer_rect.size = self.size
            self._state_layer_rect.pos = self.pos
            self._state_layer_rect.radius = (
                self.radius if hasattr(self, "radius") else [0]
            )

    def on__state_layer(self, instance, value) -> None:
        """Fired when the `_state_layer` value changes."""

        if value:
            self._ensure_state_layer_instructions()
        else:
            self._remove_state_layer_instructions()

    def on_state_layer_color(self, instance, value) -> None:
        """Fired when the `state_layer_color` value changes."""

        if self._is_state_layer_active():
            self._ensure_state_layer_instructions()
        elif self._state_layer_group is not None:
            self._remove_state_layer_instructions()

    def set_properties_widget(self) -> None:
        """Fired `on_release/on_press/on_enter/on_leave` events."""

        if not self.disabled:
            self._restore_properties()
            self._set_state_layer_color()

    def on_disabled(self, instance, value) -> None:
        """Fired when the `disabled` value changes."""

        if value and not self._is_already_disabled:
            self._is_already_disabled = True
            widget_name = self._match_widget_name(self)
            theme = self.theme_cls
            bg_disabled = getattr(self, "md_bg_color_disabled", None)

            if widget_name == "MDCard":
                if bg_disabled:
                    self.state_layer_color = bg_disabled
                else:
                    style = getattr(self, "style", None)

                    if style == "filled":
                        self.state_layer_color = theme.surfaceColor[:-1] + [
                            self.card_filled_opacity_value_disabled_state_container
                        ]
                    elif style == "outlined":
                        self.state_layer_color = theme.outlineColor[:-1] + [
                            self.card_outlined_opacity_value_disabled_state_container
                        ]
                    elif style == "elevated":
                        self.state_layer_color = theme.surfaceVariantColor[
                            :-1
                        ] + [
                            self.card_opacity_value_disabled_state_elevated_container
                        ]
            elif widget_name == "MDIconButton":
                if bg_disabled:
                    self.state_layer_color = bg_disabled
                else:
                    style = getattr(self, "style", None)

                    if style == "tonal":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.icon_button_tonal_opacity_value_disabled_container
                        ]
                    elif style == "filled":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.icon_button_filled_opacity_value_disabled_container
                        ]
                    elif style == "outlined":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.icon_button_outlined_opacity_value_disabled_container
                        ]
                    elif style == "standard":
                        self.state_layer_color = theme.transparentColor
            elif widget_name == "MDButton":
                if bg_disabled:
                    self.state_layer_color = bg_disabled
                else:
                    style = getattr(self, "style", None)

                    if style == "elevated":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.button_elevated_opacity_value_disabled_container
                        ]
                    elif style == "tonal":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.button_tonal_opacity_value_disabled_container
                        ]
                    elif style == "filled":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.button_filled_opacity_value_disabled_container
                        ]
                    elif style == "outlined":
                        self.state_layer_color = theme.onSurfaceColor[:-1] + [
                            self.button_outlined_opacity_value_disabled_container
                        ]
                    elif style == "text":
                        self.state_layer_color = theme.transparentColor
            elif widget_name in ("MDFabButton", "MDExtendedFabButton"):
                self.state_layer_color = (
                    theme.onSurfaceColor[:-1]
                    + [self.fab_button_opacity_value_disabled_container]
                    if not bg_disabled
                    else bg_disabled
                )
            elif widget_name == "MDTextField":
                if getattr(self, "mode", None) == "filled":
                    self.state_layer_color = theme.onSurfaceColor[:-1] + [
                        self.text_field_filled_opacity_value_disabled_state_container
                    ]
                else:
                    self.state_layer_color = theme.transparentColor
            elif widget_name == "MDSegmentedButton":
                parent_bg_disabled = getattr(
                    self.parent, "md_bg_color_disabled", None
                )
                self.state_layer_color = (
                    theme.onSurfaceColor[:-1]
                    + [self.segmented_button_opacity_value_disabled_container]
                    if not parent_bg_disabled
                    else parent_bg_disabled
                )
            elif widget_name == "MDSwitch":
                base_color = (
                    theme.surfaceContainerHighestColor
                    if not getattr(self, "active", False)
                    else theme.onSurfaceColor
                )
                self.state_layer_color = (
                    base_color[:-1]
                    + [self.switch_opacity_value_disabled_container]
                    if not bg_disabled
                    else bg_disabled
                )
            elif widget_name in ("MDListItem", "BaseListItem"):
                self.state_layer_color = (
                    theme.onSurfaceColor[:-1]
                    + [self.list_opacity_value_disabled_container]
                    if not bg_disabled
                    else bg_disabled
                )
        elif not value and self._is_already_disabled:
            self.state_layer_color = self.theme_cls.transparentColor
            self._is_already_disabled = False

    def on_enter(self) -> None:
        """Fired when mouse enter the bbox of the widget."""

        self._state = self.state_hover
        self.set_properties_widget()

    def on_leave(self) -> None:
        """Fired when the mouse goes outside the widget border."""

        self._state = 0.0
        self.set_properties_widget()

    def _on_release(self, *args):
        """
        Fired when the button is released
        (i.e. the touch/click that pressed the button goes away).
        """

        if platform in ["android", "ios"]:
            self._state = 0.0
            self.set_properties_widget()
        else:
            self.on_enter()

    def _on_press(self, *args):
        """Fired when the button is pressed."""

        self._state = self.state_press
        self.set_properties_widget()

    def _restore_properties(self):
        """
        Saves elevation, shadow softness, and background properties on hover,
        and restores them when returning to the resting state.
        """

        if self._state == self.state_hover and self.focus_behavior:
            if hasattr(self, "elevation_level"):
                self._elevation_level = self.elevation_level
            if hasattr(self, "shadow_softness"):
                self._shadow_softness = self.shadow_softness
            if hasattr(self, "md_bg_color"):
                self._bg_color = self.md_bg_color
        elif not self._state:
            if hasattr(self, "elevation_level"):
                if hasattr(self, "style") and self.style in ["tonal", "filled"]:
                    self.elevation_level = 0
                else:
                    self.elevation_level = self._elevation_level
            if hasattr(self, "shadow_softness"):
                self.shadow_softness = self._shadow_softness
            if hasattr(self, "bg_color"):
                self.bg_color = self._md_bg_color

    # FIXME:  For some widgets, the color of the state of its elements is
    #  ignored. For example, for the `MDSwitch` widget, the color of the status
    #  of the `Thumb` element and the color of the icon are ignored.
    def _get_target_color(self):
        """
        Returns the base RGBA color for the state layer according to the
        widget type, style, or state, or ``None`` if the widget is disabled.
        """

        if self.disabled:
            return None

        widget_name = self._match_widget_name(self)
        theme = self.theme_cls

        if widget_name == "MDTextField":
            if getattr(self, "mode", None) == "filled":
                return theme.onSurfaceColor

            return theme.transparentColor

        if widget_name == "MDNavigationDrawerItem":
            return theme.onSecondaryContainerColor

        if widget_name in ("MDCard", "MDListItem", "BaseListItem"):
            return theme.onSurfaceColor

        if widget_name == "MDSegmentedButton":
            return (
                theme.onSurfaceColor
                if not getattr(self, "active", False)
                else theme.onSecondaryContainerColor
            )

        if widget_name == "MDChip":
            chip_type = getattr(self, "type", None)

            if chip_type == "assist":
                return theme.onSurfaceColor
            if chip_type in ("filter", "input", "suggestion"):
                return theme.onSurfaceVariantColor

            return theme.onSurfaceColor

        if widget_name == "MDIconButton":
            style = getattr(self, "style", None)

            if style == "filled":
                return theme.onPrimaryColor
            if style == "tonal":
                return theme.onSecondaryContainerColor
            if style in ("outlined", "standard"):
                return theme.onSurfaceVariantColor

            return theme.onSurfaceColor

        if widget_name == "MDButton":
            return (
                theme.onPrimaryColor
                if getattr(self, "style", None) == "filled"
                else theme.primaryColor
            )

        if widget_name == "MDCheckbox":
            return (
                theme.primaryColor
                if getattr(self, "active", False)
                else theme.onSurfaceColor
            )

        if widget_name in ("MDFabButton", "MDExtendedFabButton"):
            return theme.onPrimaryContainerColor

        if widget_name == "MDSwitch":
            return (
                theme.primaryColor
                if getattr(self, "active", False)
                else theme.onSurfaceVariantColor
            )

        return theme.onSurfaceColor

    def _set_state_layer_color(self):
        """
        Updates :attr:`state_layer_color` based on the current interaction
        state (hover, press, or rest) and focus settings.
        """

        widget_name = self._match_widget_name(self)
        target_color = self._get_target_color()

        if widget_name in _STATE_LAYER_WIDGET_NAMES and target_color:
            if self._state == self.state_hover and self.focus_behavior:
                if (
                    not self.focus_color
                    or self.theme_cls.dynamic_color
                    and self.theme_focus_color == "Primary"
                ):
                    if (
                        widget_name == "MDTextField"
                        and getattr(self, "mode", None) == "outlined"
                    ):
                        self.state_layer_color = target_color
                    else:
                        self.state_layer_color = target_color[:-1] + [
                            self._state
                        ]
                else:
                    self.state_layer_color = self.focus_color
            elif self._state == self.state_press:
                self.state_layer_color = target_color[:-1] + [self._state]
            elif not self._state:
                self.state_layer_color = target_color[:-1] + [self._state]

    def _match_widget_name(self, widget) -> str | None:
        """
        Resolves and caches the first matching widget class name in
        ``type(widget).__mro__`` against :data:`_STATE_LAYER_WIDGET_NAMES`.
        """

        cls = type(widget)
        cached = _WIDGET_NAME_CACHE.get(cls)

        if cached is not None or cls in _WIDGET_NAME_CACHE:
            return cached

        for base in cls.__mro__:
            name = base.__name__

            if name in _STATE_LAYER_WIDGET_NAMES:
                _WIDGET_NAME_CACHE[cls] = name

                return name

        _WIDGET_NAME_CACHE[cls] = None

        return None
