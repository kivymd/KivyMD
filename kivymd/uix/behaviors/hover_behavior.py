"""
Behaviors/Hover
===============

.. rubric:: Changing when the mouse is on the widget and the widget is visible.

To apply hover behavior, you must create a new class that is inherited from the
widget to which you apply the behavior and from the :attr:`HoverBehavior` class.

In `KV file`:

.. code-block:: kv

    <HoverItem@MDBoxLayout+HoverBehavior>

In `python file`:

.. code-block:: python

    class HoverItem(MDBoxLayout, HoverBehavior):
        '''Custom item implementing hover behavior.'''

After creating a class, you must define two methods for it:
:attr:`HoverBehavior.on_enter` and :attr:`HoverBehavior.on_leave`, which will be automatically called
when the mouse cursor is over the widget and when the mouse cursor goes beyond
the widget.

.. note::

    :class:`~HoverBehavior` will by default check to see if the current Widget
    is visible (i.e. not covered by a modal or popup and not a part of a
    RelativeLayout, MDTab or Carousel that is not currently visible etc)
    and will only issue events if the widget is visible.

    To get the legacy behavior that the events are always triggered, you can
    set `detect_visible` on the Widget to `False`.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import HoverBehavior
            from kivymd.uix.boxlayout import MDBoxLayout

            KV = '''
            MDScreen
                md_bg_color: self.theme_cls.backgroundColor

                MDBoxLayout:
                    id: box
                    pos_hint: {'center_x': .5, 'center_y': .5}
                    size_hint: .8, .8
                    md_bg_color: self.theme_cls.secondaryContainerColor
            '''


            class HoverItem(MDBoxLayout, HoverBehavior):
                '''Custom item implementing hover behavior.'''

                def on_enter(self, *args):
                    '''
                    The method will be called when the mouse cursor
                    is within the borders of the current widget.
                    '''

                    self.md_bg_color = "white"

                def on_leave(self, *args):
                    '''
                    The method will be called when the mouse cursor goes beyond
                    the borders of the current widget.
                    '''

                    self.md_bg_color = self.theme_cls.secondaryContainerColor


            class Example(MDApp):
                def build(self):
                    self.screen = Builder.load_string(KV)
                    for i in range(5):
                        self.screen.ids.box.add_widget(HoverItem())
                    return self.screen


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import HoverBehavior
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.screen import MDScreen


            class HoverItem(MDBoxLayout, HoverBehavior):
                '''Custom item implementing hover behavior.'''

                def on_enter(self, *args):
                    '''
                    The method will be called when the mouse cursor
                    is within the borders of the current widget.
                    '''

                    self.md_bg_color = "white"

                def on_leave(self, *args):
                    '''
                    The method will be called when the mouse cursor goes beyond
                    the borders of the current widget.
                    '''

                    self.md_bg_color = self.theme_cls.secondaryContainerColor


            class Example(MDApp):
                def build(self):
                    self.screen = (
                        MDScreen(
                            MDBoxLayout(
                                id="box",
                                pos_hint={'center_x': .5, 'center_y': .5},
                                size_hint=(.8, .8),
                                md_bg_color=self.theme_cls.secondaryContainerColor,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )
                    for i in range(5):
                        self.screen.get_ids().box.add_widget(HoverItem())
                    return self.screen


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/hover-behavior.gif
   :align: center
"""

__all__ = ("HoverBehavior",)

from weakref import WeakKeyDictionary

from kivy.core.window import Window
from kivy.logger import Logger
from kivy.properties import BooleanProperty, ObjectProperty
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget

# All widgets with the hover behavior, in the order they were created.
_hover_widgets = WeakKeyDictionary()


class _MousePositions(dict):
    """
    The mouse position in the coordinates of the children of a widget.

    `None` means that the widget isn't in the window. An empty tuple means that
    the position isn't known, for example, in a `Scatter`.
    """

    def __missing__(self, widget):
        pos = self[widget.parent]
        to_local = type(widget).to_local

        if pos and to_local is not Widget.to_local:
            if to_local in (RelativeLayout.to_local, ScrollView.to_local):
                pos = widget.to_local(*pos)
            else:
                pos = ()

        self[widget] = pos

        return pos


def _update_hover_widgets(window, pos):
    """
    Calls :meth:`HoverBehavior.on_mouse_update` when the mouse moves.

    An application can have thousands of widgets with the hover behavior, but
    the mouse is only inside a few of them. Calling the method of each widget
    takes too long, so those for which it does nothing are left out.
    """

    on_mouse_update = HoverBehavior.on_mouse_update
    is_mouse_inside_widget = HoverBehavior.is_mouse_inside_widget
    positions = _MousePositions({window: pos, None: None})

    for reference in _hover_widgets.keyrefs():
        widget = reference()

        if widget is None:
            continue

        hovering = widget.hovering
        cls = type(widget)

        if (
            not hovering
            and cls.on_mouse_update is on_mouse_update
            and cls.is_mouse_inside_widget is is_mouse_inside_widget
        ):
            mouse = positions[widget.parent]

            if mouse is None:
                continue

            if mouse:
                # One pixel around the widget is left to the method.
                y = widget.y

                if not y - 1 <= mouse[1] <= y + widget.height + 1:
                    continue

                x = widget.x

                if not x - 1 <= mouse[0] <= x + widget.width + 1:
                    continue

        widget.on_mouse_update(window, pos)

        if not (hovering and widget.hovering):
            # `on_enter` and `on_leave` can move the widgets.
            positions = _MousePositions({window: pos, None: None})


class HoverBehavior:
    """
    :Events:
        :attr:`on_enter`
            Fired when mouse enters the bbox of the widget and the widget is
            visible.
        :attr:`on_leave`
            Fired when the mouse exits the widget and the widget is visible.
    """

    hovering = BooleanProperty(False)
    """
    `True`, if the mouse cursor is within the borders of the widget.

    Note that this is set and cleared even if the widget is not visible.

    :attr:`hover` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    hover_visible = BooleanProperty(False)
    """
    `True` if hovering is `True` and is the current widget is visible.

    :attr:`hover_visible` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    enter_point = ObjectProperty(allownone=True)
    """
    Holds the last position where the mouse pointer crossed into the Widget
    if the Widget is visible and is currently in a hovering state.

    :attr:`enter_point` is a :class:`~kivy.properties.ObjectProperty`
    and defaults to `None`.
    """

    detect_visible = BooleanProperty(True, deprecated=True)
    """
    Should this widget perform the visibility check?

    .. deprecated:: 2.0.0
        Use :attr:`allow_hover` instead.

    :attr:`detect_visible` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to  `True`.
    """

    allow_hover = BooleanProperty(True)
    """
    Whether to use hover behavior.

    .. versionadded:: 2.0.0

    :attr:`allow_hover` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to  `True`.
    """

    __events__ = ("on_enter", "on_leave")

    def __init__(self, *args, **kwargs):
        _hover_widgets[self] = None
        # Bind mouse position updates globally. Only the first widget does it,
        # `bind` skips a function that is already bound.
        Window.bind(mouse_pos=_update_hover_widgets)

        super().__init__(*args, **kwargs)

    def is_mouse_inside_widget(self, pos):
        """
        Check if the mouse is within the widget boundaries in window
        coordinates.
        """

        x, y = self.to_window(*self.pos)

        return x <= pos[0] <= x + self.width and y <= pos[1] <= y + self.height

    def on_detect_visible(self, instance, value):
        Logger.warning(
            "KivyMD: "
            "The `detect_visible` attribute is deprecated. "
            "Use the `allow_hover` attribute instead."
        )
        self.allow_hover = value

    def on_mouse_update(self, *args):
        """
        Main handler for mouse movement — determines whether mouse has entered
        or exited.
        """

        if not self.allow_hover or not self.get_root_window():
            return

        pos = args[1]

        # Check if mouse is within widget.
        if not self.is_mouse_inside_widget(pos):
            # If previously hovering — fire leave event.
            if self.hovering:
                self.hovering = False
                self.enter_point = None

                if self.hover_visible:
                    self.hover_visible = False
                    self.dispatch("on_leave")

            return

        # Already hovering — nothing new to do.
        if self.hovering:
            return

        # Mouse just entered the widget area.
        self.hovering = True
        self.hover_visible = True

        # Optional: check if the widget is actually visible in hierarchy.
        if self.allow_hover:
            widget = self

            while True:
                parent = widget.parent

                if not parent:
                    break

                try:
                    # Convert parent position to window coordinates and check
                    # overlap.
                    parent_x, parent_y = parent.to_window(*parent.pos)

                    if not (
                        parent_x <= pos[0] <= parent_x + parent.width
                        and parent_y <= pos[1] <= parent_y + parent.height
                    ):
                        self.hover_visible = False

                        break
                except Exception:
                    break

                widget = parent

            # Additionally, check if widget is covered by a sibling
            # (e.g., modal).
            parent = widget.parent

            if parent:
                for child in parent.children:
                    if child == widget:
                        break

                    if isinstance(child, Widget):
                        cx, cy = child.to_window(*child.pos)

                        if (
                            cx <= pos[0] <= cx + child.width
                            and cy <= pos[1] <= cy + child.height
                        ):
                            self.hover_visible = False

                            break

        # Fire enter event if visible.
        if self.hover_visible:
            self.enter_point = pos
            self.dispatch("on_enter")

    def on_enter(self):
        """Fired when mouse enter the bbox of the widget."""

    def on_leave(self):
        """Fired when the mouse goes outside the widget border."""
