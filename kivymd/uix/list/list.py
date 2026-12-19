"""
Components/List
===============

.. seealso::

    `Material Design spec, Lists <https://m3.material.io/components/lists/overview>`_

.. rubric:: Lists are continuous, vertical indexes of text or images.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/lists.png
    :align: center

- Use lists to help users find a specific item and act on it;
- Order list items in logical ways (like alphabetical or numerical);
- Three sizes: one-line, two-line, and three-line;
- Keep items short and easy to scan;
- Show icons, text, and actions in a consistent format;

Usage
-----

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            MDListItem:

                MDListItemLeadingIcon:  # MDListItemLeadingAvatar

                MDListItemHeadlineText:

                MDListItemSupportingText:

                MDListItemTertiaryText:

                MDListItemTrailingIcon:  # MDListItemTrailingCheckbox

    .. tab:: Declarative Python style

        .. code-block:: python

            MDListItem(

                MDListItemLeadingIcon(
                   ...
                ),  # MDListItemLeadingAvatar

                MDListItemHeadlineText(
                    ...
                ),

                MDListItemSupportingText(
                    ...
                ),

                MDListItemTertiaryText(
                    ...
                ),

                MDListItemTrailingIcon(
                    ...
                ),  # MDListItemTrailingCheckbox
            )

Anatomy
-------

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/lists-anatomy.png
    :align: center

Example:
========

One line list item
------------------

.. tabs::

    .. tab:: Declarative KV styles

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDListItem:
                    pos_hint: {"center_x": .5, "center_y": .5}
                    size_hint_x: .8

                    MDListItemHeadlineText:
                        text: "Headline"
            '''


            class Example(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python styles

        .. code-block:: python

            from kivymd.uix.list import MDListItem, MDListItemHeadlineText
            from kivymd.uix.screen import MDScreen
            from kivymd.app import MDApp


            class Example(MDApp):
                def build(self):
                    return (
                        MDScreen(
                            MDListItem(
                                MDListItemHeadlineText(
                                    text="Headline",
                                ),
                                pos_hint={"center_x": .5, "center_y": .5},
                                size_hint_x=0.8,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/headline-list.gif
    :align: center

Two line list item
------------------

.. tabs::

    .. tab:: Declarative KV styles

        .. code-block:: kv

            MDListItem:

                MDListItemHeadlineText:
                    text: "Headline"

                MDListItemSupportingText:
                    text: "Supporting text"

    .. tab:: Declarative Python styles

        .. code-block:: python

            MDListItem(
                MDListItemHeadlineText(
                    text="Headline",
                ),
                MDListItemSupportingText(
                    text="Supporting text",
                ),
            )

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/headline-supporting-list.png
    :align: center

Three line list item
--------------------

.. tabs::

    .. tab:: Declarative KV styles

        .. code-block:: kv

            MDListItem:

                MDListItemHeadlineText:
                    text: "Headline"

                MDListItemSupportingText:
                    text: "Supporting text"

                MDListItemTertiaryText:
                    text: "Tertiary text"

    .. tab:: Declarative Python styles

        .. code-block:: python

            MDListItem(
                MDListItemHeadlineText(
                    text="Headline",
                ),
                MDListItemSupportingText(
                    text="Supporting text",
                ),
                MDListItemTertiaryText(
                    text="Tertiary text",
                ),
            )

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/headline-supporting-tertiary-list.png
    :align: center

List item with leading icon
---------------------------

.. tabs::

    .. tab:: Declarative KV styles

        .. code-block:: kv

            MDListItem:

                MDListItemLeadingIcon:
                    icon: "account"

                MDListItemHeadlineText:
                    text: "Headline"

                MDListItemSupportingText:
                    text: "Supporting text"

                MDListItemTertiaryText:
                    text: "Tertiary text"

    .. tab:: Declarative Python styles

        .. code-block:: python

            MDListItem(
                MDListItemLeadingIcon(
                    icon="account",
                ),
                MDListItemHeadlineText(
                    text="Headline",
                ),
                MDListItemSupportingText(
                    text="Supporting text",
                ),
                MDListItemTertiaryText(
                    text="Tertiary text",
                ),
            )

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/headline-supporting-tertiary-leading-icon-list.png
    :align: center

List item with trailing icon
----------------------------

.. tabs::

    .. tab:: Declarative KV styles

        .. code-block:: kv

            MDListItem:

                MDListItemLeadingIcon:
                    icon: "account"

                MDListItemHeadlineText:
                    text: "Headline"

                MDListItemSupportingText:
                    text: "Supporting text"

                MDListItemTertiaryText:
                    text: "Tertiary text"

                MDListItemTrailingIcon:
                    icon: "trash-can-outline"

    .. tab:: Declarative Python styles

        .. code-block:: python

            MDListItem(
                MDListItemLeadingIcon(
                    icon="account",
                ),
                MDListItemHeadlineText(
                    text="Headline",
                ),
                MDListItemSupportingText(
                    text="Supporting text",
                ),
                MDListItemTertiaryText(
                    text="Tertiary text",
                ),
                MDListItemTrailingIcon(
                    icon="trash-can-outline",
                ),
            )

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/headline-supporting-tertiary-leading-trailing-icon-list.png
    :align: center

List item with trailing check
-----------------------------

.. tabs::

    .. tab:: Declarative KV styles

        .. code-block:: kv

            MDListItem:

                MDListItemLeadingIcon:
                    icon: "account"

                MDListItemHeadlineText:
                    text: "Headline"

                MDListItemSupportingText:
                    text: "Supporting text"

                MDListItemTertiaryText:
                    text: "Tertiary text"

                MDListItemTrailingCheckbox:

    .. tab:: Declarative Python styles

        .. code-block:: python

            MDListItem(
                MDListItemLeadingIcon(
                    icon="account",
                ),
                MDListItemHeadlineText(
                    text="Headline",
                ),
                MDListItemSupportingText(
                    text="Supporting text",
                ),
                MDListItemTertiaryText(
                    text="Tertiary text",
                ),
                MDListItemTrailingCheckbox(
                ),
            )

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/headline-supporting-tertiary-leading-trailing-check-list.png
    :align: center
"""

from __future__ import annotations

__all__ = (
    "BaseListItemText",
    "BaseListItem",
    "BaseListItemIcon",
    "MDList",
    "MDListItem",
    "MDListItemHeadlineText",
    "MDListItemSupportingText",
    "MDListItemTrailingSupportingText",
    "MDListItemLeadingIcon",
    "MDListItemTrailingIcon",
    "MDListItemTrailingCheckbox",
    "MDListItemLeadingAvatar",
    "MDListItemTertiaryText",
)

import os

from kivy import Logger
from kivy.clock import Clock
from kivy.graphics import Color, Line
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    ColorProperty,
    NumericProperty,
    ObjectProperty,
)
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout

from kivymd import uix_path
from kivymd.theming import ThemableBehavior
from kivymd.uix.behaviors import (
    BackgroundColorBehavior,
    DeclarativeBehavior,
    RippleBehavior,
)
from kivymd.uix.behaviors.state_layer_behavior import StateLayerBehavior
from kivymd.uix.fitimage import FitImage
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.label import MDIcon, MDLabel
from kivymd.uix.selectioncontrol import MDCheckbox

with open(
    os.path.join(uix_path, "list", "list.kv"), encoding="utf-8"
) as kv_file:
    Builder.load_string(kv_file.read())


class MDList(MDGridLayout):
    """
    ListItem container.
    Best used in conjunction with a :class:`kivy.uix.ScrollView`.

    When adding (or removing) a widget, it will resize itself to fit its
    children, plus top and bottom paddings as described by the `MD` spec.

    For more information, see in the
    :class:`~kivymd.uix.gridlayout.MDGridLayout` class documentation.
    """

    _list_vertical_padding = NumericProperty("8dp")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.adaptive_height = True


class BaseListItem(
    DeclarativeBehavior,
    BackgroundColorBehavior,
    RippleBehavior,
    ButtonBehavior,
    ThemableBehavior,
    StateLayerBehavior,
):
    """
    Base class for list items.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~kivymd.uix.behaviors.ripple_behavior.RippleBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.behaviors.state_layer_behavior.StateLayerBehavior`
    classes documentation.
    """

    divider = BooleanProperty(False)
    """
    Should I use divider for a list item.

    :attr:`divider` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    divider_color = ColorProperty(None)
    """
    The divider color in (r, g, b, a) or string format.

    :attr:`divider_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    md_bg_color_disabled = ColorProperty(None)
    """
    The background color in (r, g, b, a) or string format of the list item when
    the list item is disabled.

    :attr:`md_bg_color_disabled` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """


class BaseListItemText(MDLabel):
    """
    Base class for text labels of a list item.

    For more information, see in the :class:`~kivymd.uix.label.label.MDLabel`
    class documentation.
    """


class BaseListItemIcon(MDIcon):
    """
    Base class for leading/trailing icon of list item.

    For more information, see in the :class:`~kivymd.uix.label.label.MDIcon`
    class documentation.
    """

    icon_color = ColorProperty(None)
    """
    Icon color in (r, g, b, a) or string format.

    :attr:`icon_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    icon_color_disabled = ColorProperty(None)
    """
    The icon color in (r, g, b, a) or string format of the list item when
    the list item is disabled.

    :attr:`icon_color_disabled` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """


class MDListItemHeadlineText(BaseListItemText):
    """
    Implements a class for headline text of list item.

    For more information, see in the :class:`~BaseListItemText`
    class documentation.
    """


class MDListItemSupportingText(BaseListItemText):
    """
    Implements a class for secondary text of list item.

    For more information, see in the :class:`~BaseListItemText`
    class documentation.
    """


class MDListItemTertiaryText(BaseListItemText):
    """
    Implements a class for tertiary text of list item.

    For more information, see in the :class:`~BaseListItemText`
    class documentation.
    """


class MDListItemTrailingSupportingText(BaseListItemText):
    """
    Implements a class for trailing text of list item.

    For more information, see in the :class:`~BaseListItemText`
    class documentation.
    """


class MDListItemLeadingIcon(BaseListItemIcon):
    """
    Implements a class for leading icon class.

    For more information, see in the :class:`~BaseListItemIcon`
    class documentation.
    """


class MDListItemLeadingAvatar(
    ThemableBehavior, RippleBehavior, ButtonBehavior, FitImage
):
    """
    Implements a class for leading avatar class.

    For more information, see in the
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.ripple_behavior.RippleBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivymd.uix.fitimage.fitimage.FitImage`
    classes documentation.
    """

    _list_item = ObjectProperty()


class MDListItemTrailingIcon(BaseListItemIcon):
    """
    Implements a class for trailing icon class.

    For more information, see in the :class:`~BaseListItemIcon`
    class documentation.
    """


class MDListItemTrailingCheckbox(MDCheckbox):
    """
    Implements a class for trailing checkbox class.

    For more information, see in the
    :class:`~kivymd.uix.selectioncontrol.selectioncontrol.MDCheckbox`
    class documentation.
    """


def _set_height(instance, value):
    instance.height = value


class MDListItem(BaseListItem, BoxLayout):
    """
    Implements a list item.

    For more information, see in the
    :class:`~BaseListItem` and
    :class:`~kivy.uix.boxlayout.BoxLayout`
    classes documentation.
    """

    def __init__(self, *args, **kwargs):
        self._DP_2 = dp(2)
        self._DP_8 = dp(8)
        self._DP_12 = dp(12)
        self._DP_16 = dp(16)
        self._DP_24 = dp(24)

        self._PAD_DEFAULT = (self._DP_16, self._DP_8, self._DP_24, self._DP_8)
        self._PAD_3_LINE = (self._DP_16, self._DP_12, self._DP_24, self._DP_12)
        self._POS_CENTER_Y = {"center_y": 0.5}
        self._POS_TOP = {"top": 1}
        self._LIST_ITEM_HEIGHTS = (dp(100), dp(56), dp(72), dp(88))

        self._TEXT_WIDGETS = (
            MDListItemHeadlineText,
            MDListItemSupportingText,
            MDListItemTertiaryText,
        )
        self._LEADING_WIDGETS = (
            MDListItemLeadingIcon,
            MDListItemLeadingAvatar,
        )
        self._TRAILING_WIDGETS = (
            MDListItemTrailingIcon,
            MDListItemTrailingCheckbox,
            MDListItemTrailingSupportingText,
        )

        self._leading_container = None
        self._text_container = None
        self._trailing_container = None

        self._divider_color_instr: Color | None = None
        self._divider_line_instr: Line | None = None
        self._divider_bound: bool = False

        super().__init__(*args, **kwargs)

        if self.divider:
            self.on_divider(self, True)

        if self._text_container is None:
            self.padding = self._PAD_DEFAULT
            self.height = self._LIST_ITEM_HEIGHTS[0]

    def on_divider(self, instance: MDListItem, value: bool) -> None:
        """
        Lazily create or remove divider canvas instructions when ``divider``
        changes.
        """

        if self.canvas is None:
            return

        if value:
            if self._divider_color_instr is None:
                with self.canvas.after:
                    self._divider_color_instr = Color(
                        rgba=(
                            self.divider_color
                            if self.divider_color
                            else self.theme_cls.outlineVariantColor
                        ),
                        group="md_list_item_divider",
                    )
                    self._divider_line_instr = Line(
                        width=1,
                        points=(self.x, self.y, self.x + self.width, self.y),
                        group="md_list_item_divider",
                    )
            if not self._divider_bound:
                self.fbind("pos", self._update_divider_points)
                self.fbind("size", self._update_divider_points)
                self.theme_cls.fbind(
                    "outlineVariantColor", self._update_divider_color
                )
                self._divider_bound = True
        else:
            if self._divider_bound:
                self.funbind("pos", self._update_divider_points)
                self.funbind("size", self._update_divider_points)
                self.theme_cls.funbind(
                    "outlineVariantColor", self._update_divider_color
                )
                self._divider_bound = False
            if self._divider_color_instr is not None:
                self.canvas.after.remove_group("md_list_item_divider")
                self._divider_color_instr = None
                self._divider_line_instr = None

    def on_divider_color(self, instance: MDListItem, value) -> None:
        """
        Update divider color immediately when the instruction exists.
        """

        if self._divider_color_instr is not None:
            self._update_divider_color()


    def on_disabled(self, instance: MDListItem, value: bool) -> None:
        """
        Propagate the disabled state to parent mixins and the leading widget,
        if present.
        """

        if hasattr(super(), "on_disabled"):
            super().on_disabled(instance, value)
        if (
            self._leading_container is not None
            and self._leading_container.children
        ):
            self._leading_container.children[0].disabled = value

    def add_widget(self, widget, *args, **kwargs):
        if isinstance(widget, self._TEXT_WIDGETS):
            text_container = self._get_or_create_text_container()
            if len(text_container.children) < 3:
                text_container.add_widget(widget)
                self._update_item_layout()
            else:
                self._set_warnings(widget)
        elif isinstance(widget, self._LEADING_WIDGETS):
            if (
                self._leading_container is None
                or not self._leading_container.children
            ):
                container = self._get_or_create_leading_container()
                widget._list_item = self
                widget.disabled = self.disabled
                container.add_widget(widget)
                self._update_item_layout()
                Clock.schedule_once(
                    lambda x: self._set_with_container(container, widget)
                )
            else:
                self._set_warnings(widget)
        elif isinstance(widget, self._TRAILING_WIDGETS):
            if (
                self._trailing_container is None
                or not self._trailing_container.children
            ):
                container = self._get_or_create_trailing_container()
                container.add_widget(widget)
                self._update_item_layout()
                Clock.schedule_once(
                    lambda x: self._set_with_container(container, widget)
                )
            else:
                self._set_warnings(widget)
        else:
            return super().add_widget(widget, *args, **kwargs)

    def _get_or_create_leading_container(self) -> BoxLayout:
        """
        Return the leading container, creating and inserting it leftmost if
        needed.
        """

        if self._leading_container is None:
            container = BoxLayout(size_hint_x=None, width=0)
            self._leading_container = container
            self.ids["leading_container"] = container

            super().add_widget(container, index=len(self.children))

        return self._leading_container

    def _get_or_create_text_container(self) -> BoxLayout:
        """
        Return the vertical text container, creating and placing it between
        the leading and trailing containers if needed.
        """

        if self._text_container is None:
            container = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                spacing=self._DP_2,
                pos_hint=self._POS_CENTER_Y,
            )
            container.fbind("minimum_height", _set_height)
            self._text_container = container
            self.ids["text_container"] = container
            index = 1 if self._trailing_container is not None else 0

            super().add_widget(container, index=index)

        return self._text_container

    def _get_or_create_trailing_container(self) -> BoxLayout:
        """
        Return the trailing container, creating and inserting it rightmost if
        needed.
        """

        if self._trailing_container is None:
            container = BoxLayout(size_hint_x=None, width=0)
            self._trailing_container = container
            self.ids["trailing_container"] = container

            super().add_widget(container, index=0)

        return self._trailing_container

    def _update_item_layout(self) -> None:
        """
        Update padding, height, and leading/trailing vertical alignment based
        on the current number of text widgets.
        """

        text_count = (
            len(self._text_container.children)
            if self._text_container is not None
            else 0
        )
        self.padding = (
            self._PAD_3_LINE if text_count == 3 else self._PAD_DEFAULT
        )
        self.height = self._LIST_ITEM_HEIGHTS[text_count]

        pos_hint = self._POS_TOP if text_count == 3 else self._POS_CENTER_Y

        if (
            self._leading_container is not None
            and self._leading_container.children
        ):
            self._leading_container.children[0].pos_hint = pos_hint
        if (
            self._trailing_container is not None
            and self._trailing_container.children
        ):
            self._trailing_container.children[0].pos_hint = pos_hint

    def _update_divider_points(self, *args) -> None:
        """
        Update divider line coordinates to match the widget bottom edge.
        """
        if self._divider_line_instr is not None:
            self._divider_line_instr.points = (
                self.x,
                self.y,
                self.x + self.width,
                self.y,
            )

    def _update_divider_color(self, *args) -> None:
        """
        Update divider RGBA color from ``divider_color`` or the theme.
        """
        if self._divider_color_instr is not None:
            self._divider_color_instr.rgba = (
                self.divider_color
                if self.divider_color
                else self.theme_cls.outlineVariantColor
            )

    def _set_warnings(self, widget) -> None:
        """
        Log a warning when more than the allowed number of widgets is added to
        a list item slot.
        """

        Logger.warning(
            f"KivyMD: "
            f"Do not use more than one <{widget.__class__.__name__}> "
            f"widget. This is contrary to the material design rules "
            f"of version 3"
        )

    def _set_with_container(self, container: BoxLayout, widget) -> None:
        """
        Sync the width of a leading or trailing container to its child widget.
        """

        container.width = widget.width
