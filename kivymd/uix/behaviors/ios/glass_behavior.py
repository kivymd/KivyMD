"""
Behaviors/iOS Glass
===================

.. versionadded:: 2.0.1

.. rubric:: Classes implements an iOS-style liquid glass effect.

To create a widget with glass effect, you must create a new class
that inherits from the :class:`~IOSGlassBehavior` class.

Example
-------

.. tabs::

    .. tab:: Imperative Python style

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.uix.boxlayout import BoxLayout

            from kivymd.uix.behaviors import IOSGlassBehavior
            from kivymd.app import MDApp

            KV = '''
            MDScreen:

                FitImage:
                    id: bg_image
                    source: "https://picsum.photos/800/600?random=2"

                GlassContainer:
                    target_background: bg_image
                    border_radius: [dp(26), dp(26), dp(26), dp(26)]
                    glass_color: [1.0, 1.0, 1.0, 0.18]
                    blur_amount: 10.0
                    size_hint: None, None
                    size: "400dp", "200dp"
                    pos_hint: {"center_x": .5, "center_y": .5}
            '''


            class GlassContainer(IOSGlassBehavior, BoxLayout):
                pass


            class Example(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivy.metrics import dp
            from kivy.uix.boxlayout import BoxLayout

            from kivymd.app import MDApp
            from kivymd.uix.behaviors import IOSGlassBehavior
            from kivymd.uix.fitimage import FitImage
            from kivymd.uix.screen import MDScreen


            class MyScreen(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    bg_image = FitImage(source="https://picsum.photos/800/600?random=2")
                    self.widgets = [
                        bg_image,
                        GlassContainer(
                            target_background=bg_image,
                            border_radius=[dp(26), dp(26), dp(26), dp(26)],
                            glass_color=[1.0, 1.0, 1.0, 0.18],
                            blur_amount=10.0,
                            size_hint=(None, None),
                            size=("400dp", "200dp"),
                            pos_hint={"center_x": .5, "center_y": .5},
                        ),
                    ]


            class GlassContainer(IOSGlassBehavior, BoxLayout):
                pass


            class Example(MDApp):
                def build(self):
                    return MyScreen()


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/example-glass-container.png
    :align: center
"""

__all__ = (
    "IOSBaseGlassBehavior",
    "IOSGlassBehavior",
)

import os

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Fbo, RenderContext, SmoothRectangle
from kivy.metrics import dp
from kivy.properties import (
    ColorProperty,
    ListProperty,
    NumericProperty,
    ObjectProperty,
    VariableListProperty,
)
from kivy.uix.video import Video

from kivymd import glsl_path

GLSL_IOS_BUTTON_PATH = os.path.join(glsl_path, "ios", "glass")
GLSL_IOS_BUTTON_VS_PATH = os.path.join(
    GLSL_IOS_BUTTON_PATH, "liquid_glass_vs.glsl"
)
GLSL_IOS_BUTTON_FS_PATH = os.path.join(
    GLSL_IOS_BUTTON_PATH, "liquid_glass_fs.glsl"
)

_SHARED_FBOS = {}

with open(
    GLSL_IOS_BUTTON_VS_PATH,
    encoding="utf-8",
) as shader_file:
    IOS_BUTTON_VS = "$HEADER$\n" + shader_file.read()

with open(GLSL_IOS_BUTTON_FS_PATH, encoding="utf-8") as shader_file:
    IOS_BUTTON_FS = shader_file.read()


class IOSBaseGlassBehavior:
    """
    Base behavior class that defines common visual and physical properties
    for iOS-style glassmorphic UI components, including refraction, beveling,
    blur, and border radius properties.
    """

    lens_power = NumericProperty(0.08)
    """
    Magnification power at the center of the lens.

    .. code-block:: python

        IOSButton(
            lens_power=0.45,
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-lens-power-045.png
        :align: center

    .. code-block:: python

        IOSButton(
            lens_power=0.15,
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-lens-power-015.png
        :align: center

    :attr:`lens_power` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.08`.
    """

    bevel_power = NumericProperty(0.15)
    """
    Light refraction power at the bevel/edges.

    .. code-block:: python

        IOSButton(
            bevel_power=0.55,
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-bevel-power-055.png
        :align: center

    .. code-block:: python

        IOSButton(
            bevel_power=0.15,
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-bevel-power-015.png
        :align: center

    :attr:`bevel_power` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.15`.
    """

    border_radius = VariableListProperty([dp(12)] * 4)
    """
    Border radius for the glass corners in the order (Top-Left, Top-Right,
    Bottom-Right, Bottom-Left).

    .. code-block:: python

        GlassContainer(
            border_radius=[dp(46), dp(46), dp(26), dp(26)],
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-border-radius.png
        :align: center

    :attr:`border_radius` is an :class:`~kivy.properties.VariableListProperty`
    and defaults to `[dp(12), dp(12), dp(12), dp(12)]`.
    """

    glass_color = ColorProperty([1.0, 1.0, 1.0, 0.15])
    """
    Tint color of the glass in (r, g, b, a) format.

    .. code-block:: python

        GlassContainer(
            glass_color=[1.0, 0.0, 0.0, 0.48],
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-glass-color.png
        :align: center

    :attr:`glass_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `[1.0, 1.0, 1.0, 0.15]`.
    """

    blur_amount = NumericProperty(10.0)
    """
    Amount of background blur applied inside the glass widget.

    .. code-block:: python

        GlassContainer(
            blur_amount=20.0,
        )

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-blur-amount.png
        :align: center

    :attr:`blur_amount` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `14.0`.
    """

    border_opacity = NumericProperty(0.6)
    """
    Opacity of the border outline.

    :attr:`border_opacity` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.6`.
    """


class IOSGlassBehavior(IOSBaseGlassBehavior):
    """
    Behavior that implements an iOS-style liquid glass effect with blur,
    refraction, and touch response.

    For more information see in the :class:`~IOSBaseGlassBehavior`
    class documentation.
    """

    target_background = ObjectProperty(None, allownone=True)
    """
    Reference to the background widget or layout captured by the glass shader.

    .. code-block:: python

        class MyScreen(MDScreen):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.widgets = [
                    FitImage(source="https://picsum.photos/800/600?random=2"),
                    GlassContainer(
                        target_background=self,
                    ),
                ]

    Example
    -------

    .. tabs::

        .. tab:: Imperative Python style

            .. code-block:: python

                from kivy.lang import Builder
                from kivy.properties import StringProperty

                from kivymd.app import MDApp
                from kivymd.uix.button import IOSButton
                from kivymd.uix.list import (
                    MDListItem,
                    MDListItemHeadlineText,
                    MDListItemLeadingAvatar,
                    MDListItemSupportingText, MDListItemTrailingCheckbox,
                )

                from faker import Faker  # pip install Faker

                KV = '''
                <CommonIOSButton>
                    size_hint: None, None
                    width: "56dp"
                    height: "56dp"
                    border_radius: [dp(28), dp(28), dp(28), dp(28)]
                    glass_color: [1.0, 1.0, 1.0, 0.08]
                    blur_amount: 3.0

                    IOSIconButton:
                        icon: root.icon

                MDScreen:

                    MDScrollView:
                        id: scroll

                        MDGridLayout:
                            id: grid
                            size_hint_y: None
                            height: self.minimum_height
                            cols: 1

                    CommonIOSButton:
                        target_background: scroll
                        icon: "view-grid"
                        x: dp(24)
                        y: root.height - (self.height + dp(24))

                    CommonIOSButton:
                        target_background: scroll
                        icon: "check"
                        x: root.width - (self.width + dp(24))
                        y: root.height - (self.height + dp(24))
                '''


                class CommonIOSButton(IOSButton):
                    icon = StringProperty("blank")


                class TestApp(MDApp):
                    def on_start(self):
                        fake = Faker("en_US")

                        for i in range(40):
                            bg_color = (0.2, 0.2, 0.2, 0.4) if i % 2 == 0 else (0, 0, 0, 0)
                            list_item = MDListItem(
                                theme_bg_color="Custom", md_bg_color=bg_color
                            )
                            leading_avatar = MDListItemLeadingAvatar(
                                source=f"https://picsum.photos/800/600?random={i}"
                            )
                            headline_text = MDListItemHeadlineText(text=fake.name())
                            supporting_text = MDListItemSupportingText(text=fake.job())
                            trailing_checkbox = MDListItemTrailingCheckbox()

                            list_item.add_widget(leading_avatar)
                            list_item.add_widget(headline_text)
                            list_item.add_widget(supporting_text)
                            list_item.add_widget(trailing_checkbox)

                            self.root.ids.grid.add_widget(list_item)

                    def build(self):
                        self.theme_cls.theme_style = "Dark"
                        return Builder.load_string(KV)


                if __name__ == "__main__":
                    TestApp().run()

        .. tab:: Declarative Python style

            .. code-block:: python

                from kivy.metrics import dp
                from kivy.properties import StringProperty

                from kivymd.app import MDApp
                from kivymd.uix.button import IOSButton, IOSIconButton
                from kivymd.uix.gridlayout import MDGridLayout
                from kivymd.uix.list import (
                    MDListItem,
                    MDListItemHeadlineText,
                    MDListItemLeadingAvatar,
                    MDListItemSupportingText,
                    MDListItemTrailingCheckbox,
                )
                from kivymd.uix.screen import MDScreen
                from kivymd.uix.scrollview import MDScrollView

                from faker import Faker  # pip install Faker


                class CommonIOSButton(IOSButton):
                    icon = StringProperty("blank")

                    def __init__(self, **kwargs):
                        super().__init__(**kwargs)

                        self.size_hint = (None, None)
                        self.size = (dp(56), dp(56))
                        self.border_radius = [dp(28)] * 4
                        self.glass_color = [1.0, 1.0, 1.0, 0.08]
                        self.blur_amount = 3.0

                        self.widgets = [
                            IOSIconButton(
                                icon=self.icon,
                            )
                        ]


                class MyScreen(MDScreen):
                    def __init__(self, *args, **kwargs):
                        super().__init__(*args, **kwargs)

                        scroll = MDScrollView(
                            MyGridLayout()
                        )

                        self.bind(size=self._update_buttons_pos)

                        self.widgets = [
                            scroll,
                            CommonIOSButton(
                                id="view_grid_button",
                                icon="view-grid",
                                target_background=scroll,
                            ),
                            CommonIOSButton(
                                id="check_button",
                                icon="check",
                                target_background=scroll,
                            ),
                        ]

                    def _update_buttons_pos(self, instance, size):
                        screen_width, screen_height = size
                        view_grid_button = self.get_ids().view_grid_button
                        check_button = self.get_ids().check_button

                        view_grid_button.x = dp(24)
                        view_grid_button.y = screen_height - (view_grid_button.height + dp(24))

                        check_button.x = screen_width - (check_button.width + dp(24))
                        check_button.y = screen_height - (check_button.height + dp(24))


                class MyGridLayout(MDGridLayout):
                    def __init__(self, *args, **kwargs):
                        super().__init__(*args, **kwargs)

                        self.cols = 1
                        self.size_hint_y = None
                        self.bind(minimum_height=self.setter("height"))

                        fake = Faker("en_US")
                        self.widgets = [
                            MDListItem(
                                MDListItemLeadingAvatar(
                                    source=f"https://picsum.photos/800/600?random={i}"
                                ),
                                MDListItemHeadlineText(text=fake.name()),
                                MDListItemSupportingText(text=fake.job()),
                                MDListItemTrailingCheckbox(),
                                theme_bg_color="Custom",
                                md_bg_color=(0.2, 0.2, 0.2, 0.4) if i % 2 == 0 else (0, 0, 0, 0),
                            ) for i in range(40)
                        ]


                class TestApp(MDApp):
                    def build(self):
                        self.theme_cls.theme_style = "Dark"
                        return MyScreen()


                if __name__ == "__main__":
                    TestApp().run()

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/glass-behavior-background.gif
        :align: center

    :attr:`target_background` is an :class:`~kivy.properties.ObjectProperty`
    and defaults to `None`.
    """

    _stretch_factor = ListProperty([1.0, 1.0])
    _scale_factor = NumericProperty(1.0)
    _touch_pos = ListProperty([0, 0])
    _press_factor = NumericProperty(0.0)

    _BG_WATCHED_PROPERTIES = (
        "scroll_x",
        "scroll_y",
        "pos",
        "size",
        "texture",
        "data",
        "opacity",
        "color",
        "md_bg_color",
        "_md_bg_color",
        "bg_color",
        "indicator_color",
        "value",
        "angle",
        "rotate_value_angle",
        "scale_value_x",
        "scale_value_y",
        "scale_value_z",
        "_rotation_angle",
        "_angle_start",
        "_angle_end",
        "_alpha",
        "_x",
        "is_moving",
    )
    _ANCESTOR_WATCHED_PROPERTIES = (
        "pos",
        "size",
        "scroll_x",
        "scroll_y",
        "parent",
    )

    def __init__(self, **kwargs):
        self._attached_bg = None
        self._bound_screen = None
        self._bg_bound_widgets = {}
        self._ancestor_bound_widgets = {}
        self._frame_sync_running = False
        self._window_resize_bound = False

        super().__init__(**kwargs)

        self._fbo = None
        self._glass_rc = RenderContext(
            use_parent_projection=True, use_parent_modelview=True
        )
        self._glass_rc.shader.vs = IOS_BUTTON_VS
        self._glass_rc.shader.fs = IOS_BUTTON_FS

        with self._glass_rc:
            self._glass_rect = SmoothRectangle(size=self.size, pos=self.pos)

        self.canvas.before.add(self._glass_rc)

        self.bind(
            pos=self._update_glass_uniforms,
            size=self._update_glass_uniforms,
            border_radius=self._update_glass_uniforms,
            glass_color=self._update_glass_uniforms,
            blur_amount=self._update_glass_uniforms,
            lens_power=self._update_glass_uniforms,
            bevel_power=self._update_glass_uniforms,
            border_opacity=self._update_glass_uniforms,
            _press_factor=self._update_glass_uniforms,
            _scale_factor=self._update_glass_uniforms,
            _touch_pos=self._update_glass_uniforms,
        )
        self._bind_window_resize()

        self._start_initial_sync()

    def _bind_window_resize(self):
        if not self._window_resize_bound:
            Window.bind(size=self._on_glass_window_resize)
            self._window_resize_bound = True

    def _unbind_window_resize(self):
        if self._window_resize_bound:
            try:
                Window.unbind(size=self._on_glass_window_resize)
            except Exception:
                pass
            self._window_resize_bound = False

    def _is_window_root(self, widget):
        return isinstance(widget, Window.__class__) or type(
            widget
        ).__name__ in (
            "WindowSDL",
            "WindowPygame",
            "WindowX11",
        )

    def _iter_ancestors(self):
        current = self.parent
        visited = set()
        depth = 0

        while current is not None and depth <= 100:
            current_id = id(current)
            if current_id in visited or self._is_window_root(current):
                break
            visited.add(current_id)
            yield current
            current = getattr(current, "parent", None)
            depth += 1

    def _collect_widget_tree(self, root):
        widgets = {}
        stack = [root]
        while stack:
            w = stack.pop()
            w_id = id(w)
            if w_id in widgets:
                continue
            widgets[w_id] = w
            children = getattr(w, "children", None)
            if children:
                stack.extend(children)
        return widgets

    def _toggle_widget_prop_binding(self, widget, prop, callback, unbind=False):
        props = widget.properties() if hasattr(widget, "properties") else ()
        if prop not in props and not hasattr(widget, prop):
            return
        try:
            if unbind:
                widget.unbind(**{prop: callback})
            else:
                widget.bind(**{prop: callback})
        except Exception:
            pass

    def _bind_bg_widget(self, widget):
        if not hasattr(widget, "bind"):
            return
        self._toggle_widget_prop_binding(
            widget, "children", self._on_bg_children_changed
        )
        for prop in self._BG_WATCHED_PROPERTIES:
            self._toggle_widget_prop_binding(
                widget, prop, self._on_bg_update_scheduled
            )
        if hasattr(widget, "is_event_type") and widget.is_event_type("on_load"):
            try:
                widget.bind(on_load=self._on_bg_update_scheduled)
            except Exception:
                pass

    def _unbind_bg_widget(self, widget):
        if not hasattr(widget, "unbind"):
            return
        self._toggle_widget_prop_binding(
            widget, "children", self._on_bg_children_changed, unbind=True
        )
        for prop in self._BG_WATCHED_PROPERTIES:
            self._toggle_widget_prop_binding(
                widget, prop, self._on_bg_update_scheduled, unbind=True
            )
        if hasattr(widget, "is_event_type") and widget.is_event_type("on_load"):
            try:
                widget.unbind(on_load=self._on_bg_update_scheduled)
            except Exception:
                pass

    def _sync_bg_bindings(self):
        if not self._attached_bg:
            for w in list(self._bg_bound_widgets.values()):
                self._unbind_bg_widget(w)
            self._bg_bound_widgets.clear()
            return

        current = self._collect_widget_tree(self._attached_bg)
        for w_id in list(self._bg_bound_widgets.keys()):
            if w_id not in current:
                self._unbind_bg_widget(self._bg_bound_widgets.pop(w_id))

        for w_id, w in current.items():
            if w_id not in self._bg_bound_widgets:
                self._bind_bg_widget(w)
                self._bg_bound_widgets[w_id] = w

    def _on_bg_children_changed(self, instance, children):
        self._sync_bg_bindings()
        self._on_bg_update_scheduled()
        if self.parent is not None:
            self._check_moving_widgets()

    def _sync_ancestor_bindings(self):
        current = {id(w): w for w in self._iter_ancestors()}
        for w_id in list(self._ancestor_bound_widgets.keys()):
            if w_id not in current:
                self._unbind_ancestor_widget(
                    self._ancestor_bound_widgets.pop(w_id)
                )

        for w_id, w in current.items():
            if w_id not in self._ancestor_bound_widgets:
                self._bind_ancestor_widget(w)
                self._ancestor_bound_widgets[w_id] = w

    def _bind_ancestor_widget(self, widget):
        if not hasattr(widget, "bind"):
            return
        for prop in self._ANCESTOR_WATCHED_PROPERTIES:
            cb = (
                self._on_ancestor_parent_changed
                if prop == "parent"
                else self._update_glass_uniforms
            )
            self._toggle_widget_prop_binding(widget, prop, cb)

    def _unbind_ancestor_widget(self, widget):
        if not hasattr(widget, "unbind"):
            return
        for prop in self._ANCESTOR_WATCHED_PROPERTIES:
            cb = (
                self._on_ancestor_parent_changed
                if prop == "parent"
                else self._update_glass_uniforms
            )
            self._toggle_widget_prop_binding(widget, prop, cb, unbind=True)

    def _on_ancestor_parent_changed(self, *args):
        self._sync_ancestor_bindings()
        self._find_and_bind_screen()
        self._update_glass_uniforms()

    def _is_in_view(self, widget):
        if not hasattr(widget, "to_window"):
            return True
        w, h = getattr(widget, "size", (0, 0))
        if w <= 0 or h <= 0:
            return False
        x, y = widget.to_window(*widget.pos)
        return (
            x < Window.width and x + w > 0 and y < Window.height and y + h > 0
        )

    def _has_dynamic_bg_activity(self):
        if not self._attached_bg:
            return False

        for w in self._bg_bound_widgets.values():
            if isinstance(w, Video) and getattr(w, "state", None) == "play":
                if self._is_in_view(w):
                    return True
            elif getattr(w, "is_moving", False) and self._is_in_view(w):
                return True
            elif (
                hasattr(w, "_render_wave")
                and getattr(w, "_init", False)
                and self._is_in_view(w)
            ):
                return True

        if Animation._instances:
            bg_ids = self._bg_bound_widgets
            bg_values = tuple(bg_ids.values())
            for anim in list(Animation._instances):
                for anim_data in anim._widgets.values():
                    target = anim_data.get("widget")
                    if target is None:
                        continue
                    try:
                        matched = id(target) in bg_ids or any(
                            target == w for w in bg_values
                        )
                    except ReferenceError:
                        continue
                    if matched and self._is_in_view(target):
                        return True

        return False

    def _start_frame_sync(self):
        if not self._frame_sync_running:
            Clock.unschedule(self._update_video_frame)
            Clock.schedule_interval(self._update_video_frame, 1 / 60)
            self._frame_sync_running = True

    def _stop_frame_sync(self):
        Clock.unschedule(self._update_video_frame)
        self._frame_sync_running = False

    def _start_bg_watcher(self):
        Clock.unschedule(self._check_moving_widgets)
        Clock.schedule_interval(self._check_moving_widgets, 0.1)
        self._check_moving_widgets()

    def _stop_bg_sync(self):
        Clock.unschedule(self._check_moving_widgets)
        self._stop_frame_sync()

    def _check_moving_widgets(self, *args):
        if not self.parent or not self._attached_bg:
            self._stop_frame_sync()
            return

        if self._has_dynamic_bg_activity():
            self._start_frame_sync()
        else:
            self._stop_frame_sync()

    def _attach_target_background(self, value):
        self._attached_bg = value
        self._sync_bg_bindings()
        if self.parent is not None:
            self._start_bg_watcher()
        Clock.schedule_once(lambda dt: self._setup_glass_fbo(), 0)

    def on_target_background(self, instance, value):
        """
        Fired when the value of the :attr:`target_background` attribute
        changes.
        """

        # 1. Detach the old background when changing or clearing it.
        if hasattr(self, "_attached_bg") and self._attached_bg:
            self._unbind_bg_events(self._attached_bg)
            self._attached_bg = None
            self._stop_bg_sync()

        if not value:
            return

        # 2. Attach the new background.
        self._attach_target_background(value)

    def _update_video_frame(self, dt):
        """Redraws the FBO every frame while dynamic background content updates."""

        if self._fbo and self.target_background:
            self._draw_bg_to_fbo(self._fbo, self.target_background)
            self._update_glass_uniforms()

    def on_parent(self, instance, parent):
        """Cleanup when removing a widget from the layout, or re-attach when added."""

        if parent is None:
            self._unbind_window_resize()

            if self._bound_screen:
                try:
                    self._bound_screen.unbind(on_enter=self._on_screen_enter)
                except Exception:
                    pass
                self._bound_screen = None

            self._sync_ancestor_bindings()

            Clock.unschedule(self._on_bg_update)
            Clock.unschedule(self._on_bg_update_scheduled)

            self._stop_initial_sync()
            self._stop_bg_sync()

            if hasattr(self, "_attached_bg") and self._attached_bg:
                self._unbind_bg_events(self._attached_bg)
                self._attached_bg = None
        else:
            self._bind_window_resize()
            self._sync_ancestor_bindings()
            if self.target_background and self._attached_bg is None:
                self._attach_target_background(self.target_background)
            elif self.target_background:
                self._start_bg_watcher()
            Clock.schedule_once(lambda dt: self._find_and_bind_screen(), 0)

    def _find_and_bind_screen(self):
        for current in self._iter_ancestors():
            # Screen found — bind to it.
            if hasattr(current, "is_event_type") and current.is_event_type(
                "on_enter"
            ):
                if self._bound_screen != current:
                    if self._bound_screen:
                        try:
                            self._bound_screen.unbind(
                                on_enter=self._on_screen_enter
                            )
                        except Exception:
                            pass

                    self._bound_screen = current
                    self._bound_screen.bind(on_enter=self._on_screen_enter)

                return

        # No screen found — clear the binding..
        if self._bound_screen:
            try:
                self._bound_screen.unbind(on_enter=self._on_screen_enter)
            except Exception:
                pass

            self._bound_screen = None

    def _on_screen_enter(self, screen_instance):
        if self.target_background:
            bg_id = id(self.target_background)

            if bg_id in _SHARED_FBOS:
                del _SHARED_FBOS[bg_id]

        self._setup_glass_fbo()

    def _on_bg_update_scheduled(self, *args):
        """
        Defers the FBO redraw by one frame to allow Kivy time to update the
        canvas with the texture.
        """

        Clock.unschedule(self._on_bg_update)
        Clock.schedule_once(self._on_bg_update, 0)

    def _start_initial_sync(self):
        """
        Performs a short initial FBO synchronization.

        The background widget tree may not have completed its first
        layout/render pass when the glass widget is created. A few deferred
        synchronizations allow the FBO to capture the actual background without
        keeping a permanent redraw loop running during glass animations.
        """

        if hasattr(self, "_sync_event") and self._sync_event:
            self._sync_event.cancel()
            self._sync_event = None

        self._sync_frames = 3
        self._sync_event = Clock.schedule_interval(
            self._sync_fbo_on_start, 1 / 60
        )

    def _sync_fbo_on_start(self, dt):
        """
        Synchronizes the background FBO during the initial rendering phase.

        Only a limited number of frames are synchronized. This is required for
        backgrounds such as ScrollView, whose child layout may become valid only
        after the first frame.
        """

        if not self.target_background or not self._fbo:
            self._stop_initial_sync()

            return

        self._draw_bg_to_fbo(
            self._fbo,
            self.target_background,
        )
        self._update_glass_uniforms()
        self._sync_frames -= 1

        if self._sync_frames <= 0:
            self._stop_initial_sync()

    def _stop_initial_sync(self):
        """Stops the temporary initial FBO synchronization."""

        if hasattr(self, "_sync_event") and self._sync_event:
            self._sync_event.cancel()
            self._sync_event = None

        self._sync_frames = 0

    def _update_glass_uniforms(self, *args):
        if not hasattr(self, "_glass_rect"):
            return

        # If the button/container is hidden, collapse the mesh size to 0,
        # so that the FBO and shader do not physically appear when clicked.
        if (
            self.opacity <= 0.001
            or getattr(self.parent, "opacity", 1.0) <= 0.001
        ):
            self._glass_rect.size = (0, 0)

            return

        self._glass_rect.pos = self.pos
        self._glass_rect.size = self.size

        win_x, win_y = self.to_window(*self.pos)
        scaled_w = float(self.size[0] * self._scale_factor)
        scaled_h = float(self.size[1] * self._scale_factor)
        scaled_x = float(win_x + (self.width - scaled_w) / 2.0)
        scaled_y = float(win_y + (self.height - scaled_h) / 2.0)

        r = self.border_radius
        radius_vec = [
            float(r[0]) * self._scale_factor,
            float(r[1]) * self._scale_factor,
            float(r[2]) * self._scale_factor,
            float(r[3]) * self._scale_factor,
        ]

        self._glass_rc["iResolution"] = [
            float(Window.width),
            float(Window.height),
        ]
        self._glass_rc["u_pos"] = [scaled_x, scaled_y]
        self._glass_rc["u_size"] = [scaled_w, scaled_h]
        self._glass_rc["u_radius"] = radius_vec
        g_col = [float(c) for c in self.glass_color]
        self._glass_rc["u_glass_color"] = g_col
        self._glass_rc["u_blur_amount"] = float(self.blur_amount)
        self._glass_rc["u_lens_power"] = float(self.lens_power)
        self._glass_rc["u_bevel_power"] = float(self.bevel_power)
        self._glass_rc["u_border_opacity"] = float(self.border_opacity)
        self._glass_rc["u_pressed"] = float(self._press_factor)
        self._glass_rc["u_touch_pos"] = [
            float(self._touch_pos[0]),
            float(self._touch_pos[1]),
        ]
        self._glass_rc["u_stretch_factor"] = [
            float(self._stretch_factor[0]),
            float(self._stretch_factor[1]),
        ]

    def _draw_bg_to_fbo(self, fbo, bg):
        """
        Renders ``bg`` into ``fbo`` while excluding this glass widget.

        This allows ``target_background`` to be an ancestor of the glass
        widget without capturing the glass itself and feeding it back into
        its own framebuffer texture.
        """

        if fbo is None or bg is None or not hasattr(bg, "canvas"):
            return

        # The current glass widget must not be captured when `bg` is
        # one of its ancestors.
        glass_canvas = self.canvas
        glass_parent = self.parent

        glass_index = -1

        if glass_parent is not None:
            try:
                glass_index = glass_parent.canvas.indexof(glass_canvas)
            except Exception:
                glass_index = -1

            if glass_index >= 0:
                glass_parent.canvas.remove(glass_canvas)

        try:
            # Clear the framebuffer.
            fbo.bind()

            try:
                fbo.clear_color = (0.0, 0.0, 0.0, 0.0)
                fbo.clear_buffer()
            finally:
                fbo.release()

            # Capture the target canvas.
            #
            # This is intentionally the same Canvas -> FBO mechanism
            # used by Kivy's Widget.export_as_image().
            bg_canvas = bg.canvas
            bg_parent = bg.parent

            bg_index = -1

            if bg_parent is not None:
                try:
                    bg_index = bg_parent.canvas.indexof(bg_canvas)
                except Exception:
                    bg_index = -1

                if bg_index >= 0:
                    bg_parent.canvas.remove(bg_canvas)

            try:
                fbo.add(bg_canvas)
                fbo.draw()
            finally:
                fbo.remove(bg_canvas)

                if bg_parent is not None and bg_index >= 0:
                    bg_parent.canvas.insert(
                        bg_index,
                        bg_canvas,
                    )
        finally:
            # Restore the glass canvas exactly where it was.
            if glass_parent is not None and glass_index >= 0:
                if glass_canvas not in glass_parent.canvas.children:
                    glass_parent.canvas.insert(
                        glass_index,
                        glass_canvas,
                    )

    def _on_bg_update(self, *args):
        if self.target_background:
            bg_id = id(self.target_background)

            if bg_id in _SHARED_FBOS:
                fbo = _SHARED_FBOS[bg_id]["fbo"]
                self._draw_bg_to_fbo(fbo, self.target_background)
                self._update_glass_uniforms()

    def _setup_glass_fbo(self):
        if not hasattr(self, "_glass_rect") or not self.target_background:
            return

        if Window.width <= 0 or Window.height <= 0:
            return

        bg_id = id(self.target_background)

        if bg_id not in _SHARED_FBOS or _SHARED_FBOS[bg_id]["size"] != list(
            Window.size
        ):
            _SHARED_FBOS[bg_id] = {
                "fbo": Fbo(size=Window.size, with_stencilbuffer=True),
                "size": list(Window.size),
            }

        self._fbo = _SHARED_FBOS[bg_id]["fbo"]

        # Capture the background using a safe method.
        self._draw_bg_to_fbo(self._fbo, self.target_background)

        self._glass_rect.texture = self._fbo.texture
        self._update_glass_uniforms()
        self._start_initial_sync()

    def _on_glass_window_resize(self, instance, size):
        if size[0] > 0 and size[1] > 0:
            self._setup_glass_fbo()

    def _unbind_bg_events(self, widget):
        """
        Detachment of events from all bound background widgets.
        """

        if not widget and not self._bg_bound_widgets:
            return

        for bound_widget in list(self._bg_bound_widgets.values()):
            self._unbind_bg_widget(bound_widget)
        self._bg_bound_widgets.clear()

        if widget:
            for w in self._collect_widget_tree(widget).values():
                self._unbind_bg_widget(w)
