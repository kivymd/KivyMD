"""
Components/Transition
=====================

.. rubric::
    A set of classes for implementing transitions between application screens.

.. versionadded:: 1.0.0

Changing transitions
--------------------

You have multiple transitions available by default, such as:

- :class:`MDFadeSlideTransition`
    state one: the new screen closes the previous screen by lifting from the
    bottom of the screen and changing from transparent to non-transparent;

    state two: the current screen goes down to the bottom of the screen,
    passing from a non-transparent state to a transparent one, thus opening the
    previous screen;

.. note::
    You cannot control the direction of a slide using the direction attribute.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/transition-md-fade-slide-transition.gif
    :align: center

"""

__all__ = (
    "MDFadeSlideTransition",
    "MDSlideTransition",
    "MDSwapTransition",
    "MDTransitionBase",
    "MDSharedAxisTransition",
)

from kivy import Logger
from kivy.animation import Animation, AnimationTransition
from kivy.clock import Clock
from kivy.graphics import (
    ClearBuffers,
    ClearColor,
    Color,
    Fbo,
    PopMatrix,
    PushMatrix,
    Rectangle,
    Scale,
    Translate,
)
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    DictProperty,
    NumericProperty,
    OptionProperty,
)
from kivy.uix.screenmanager import (
    ScreenManagerException,
    SlideTransition,
    SwapTransition,
    TransitionBase,
)

from kivymd.animation import MDAnimationTransition
from kivymd.uix.hero import MDHeroFrom, MDHeroTo
from kivymd.uix.screenmanager import MDScreenManager


class MDTransitionBase(TransitionBase):
    """
    TransitionBase is used to animate 2 screens within the
    :class:`~kivymd.uix.screenmanager.MDScreenManager`.

    For more
    information, see in the :class:`~kivy.uix.screenmanager.TransitionBase`
    class documentation.
    """

    _direction = "in"
    # Collection of child widgets of all 'MDHeroFrom' widgets that are
    # on the screen, for example:
    #
    #     MDScreen:
    #
    #         MDHeroFrom:
    #             tag: "kivymd"
    #
    #             FitImage:
    #
    #         MDHeroFrom:
    #             tag: "kivy"
    #
    #             FitImage:
    #
    # {
    #     'kivy':   <kivymd.uix.fitimage.fitimage.FitImage object>,
    #     'kivymd': <kivymd.uix.fitimage.fitimage.FitImage object>,
    # }
    _hero_from_widget_children = DictProperty()

    def start(self, instance_screen_manager: MDScreenManager) -> None:
        super().start(instance_screen_manager)

        {"in": self.animated_hero_in, "out": self.animated_hero_out}[
            self._direction
        ]()

    def animated_hero_in(self) -> None:
        """Animates the flight of heroes from screen **A** to screen **B**."""

        if self.manager._heroes_data and self.manager.current_heroes:
            for hero_from_widget in self.manager.get_hero_from_widget():
                for heroes_tag in self.manager.current_heroes:
                    if heroes_tag == hero_from_widget.tag:
                        self._check_widget_properties(hero_from_widget)

                        # Get child widget of the 'MDHeroFrom' container.
                        hero_widget = hero_from_widget.children[0]
                        self._hero_from_widget_children[
                            hero_from_widget.tag
                        ] = hero_widget

                        # Removing the child widget from the 'MDHeroFrom'
                        # container.
                        hero_from_widget.remove_widget(hero_widget)

                        # We set the size, position of the child widget of the
                        # 'MDHeroFrom' container and add this widget to the
                        # root window.
                        hero_widget.pos = self.screen_out.to_widget(
                            *hero_from_widget.to_window(*hero_from_widget.pos)
                        )
                        hero_widget.size = hero_from_widget.size
                        self.manager.get_root_window().add_widget(hero_widget)

                        # Animating widgets added to the root window.
                        if self.screen_in.heroes_to:
                            for hero_to_widget in self.screen_in.heroes_to:
                                self._check_hero_to_widget_tag(
                                    hero_to_widget, hero_from_widget
                                )
                                if hero_to_widget.tag == heroes_tag:
                                    Animation(
                                        size=hero_to_widget.size,
                                        d=self.duration,
                                        pos=hero_to_widget.pos,
                                    ).start(hero_widget)
                                    hero_from_widget.dispatch(
                                        "on_transform_in",
                                        hero_widget,
                                        self.duration,
                                    )

    def animated_hero_out(self) -> None:
        """Animates the flight of heroes from screen **B** to screen **A**."""

        if (
            self.manager._heroes_data
            and self.manager.current_heroes
            and self.screen_out.heroes_to
        ):
            for heroes_tag in self.manager.current_heroes:
                for hero_to_widget in self.screen_out.heroes_to:
                    if hero_to_widget.tag == heroes_tag:
                        hero_from_children = self._hero_from_widget_children[
                            heroes_tag
                        ]
                        hero_to_widget.remove_widget(hero_from_children)
                        self.manager.get_root_window().add_widget(
                            hero_from_children
                        )

                        for (
                            hero_from_widget
                        ) in self.manager.get_hero_from_widget():
                            hero_from_widget.dispatch(
                                "on_transform_out",
                                self._hero_from_widget_children[
                                    hero_from_widget.tag
                                ],
                                self.duration,
                            )
                            Animation(
                                pos=self.screen_in.to_widget(
                                    *hero_from_widget.to_window(
                                        *hero_from_widget.pos
                                    )
                                ),
                                size=hero_from_widget.size,
                                d=self.duration,
                            ).start(
                                self._hero_from_widget_children[
                                    hero_from_widget.tag
                                ]
                            )

    def on_complete(self) -> None:
        """
        Override method.
        See :attr:`kivy.uix.screenmanager.TransitionBase.on_complete'.
        """

        super().on_complete()

        if self.manager._heroes_data and self.manager.current_heroes:
            for hero_from_widget in self.manager.get_hero_from_widget():
                for heroes_tag in self.manager.current_heroes:
                    if heroes_tag == hero_from_widget.tag:
                        hero_from_children = self._hero_from_widget_children[
                            heroes_tag
                        ]
                        self.manager.get_root_window().remove_widget(
                            hero_from_children
                        )

                        # Adding a child widget from the 'MDHeraFrom' container
                        # to the 'MDHeroTo' container.
                        if self._direction == "in":
                            for hero_to_widget in self.screen_in.heroes_to:
                                if hero_to_widget.tag == heroes_tag:
                                    hero_to_widget.add_widget(
                                        hero_from_children
                                    )
                        # Restores the child widget for the 'MDHeraFrom'
                        # container.
                        elif self._direction == "out":
                            hero_from_widget.add_widget(hero_from_children)

        if self._direction == "out":
            self._direction = "in"
        else:
            self._direction = "out"

    # Checks the attributes for the 'self.screen_in' screen.
    # Called from the animated_hero_in method.
    def _check_widget_properties(self, hero_from_widget: MDHeroFrom):
        if not self.screen_in.heroes_to:
            raise Exception(
                f"The `heroes_to` attribute is not specified for screen "
                f"{self.screen_in}"
            )

        # The 'MDHeroFrom' widget allows you to place only one widget in
        # itself.
        if len(hero_from_widget.children) > 1:
            raise Exception(
                f"{hero_from_widget.__class__} accept only one widget"
            )

    # For new API support.
    def _check_hero_to_widget_tag(
        self, hero_to_widget: MDHeroTo, hero_from_widget: MDHeroFrom
    ) -> None:
        if not hero_to_widget.tag:
            Logger.warning(
                "KivyMD: "
                f"Set the tag '{hero_from_widget.tag}' "
                f"for the {hero_to_widget} widget to the same "
                f"as for the {hero_from_widget} widget"
            )
            hero_to_widget.tag = hero_from_widget.tag


class MDSwapTransition(SwapTransition, MDTransitionBase):
    pass


class MDSlideTransition(SlideTransition, MDTransitionBase):
    pass


class MDFadeSlideTransition(MDSlideTransition):
    def start(self, instance_screen_manager: MDScreenManager) -> None:
        if self.is_active:
            raise ScreenManagerException("start() is called twice!")

        self.manager = instance_screen_manager
        self._anim = Animation(d=self.duration, s=0)
        self._anim.bind(
            on_progress=self._on_progress, on_complete=self._on_complete
        )

        if self._direction == "in":
            self.add_screen(self.screen_in)
            self.animated_hero_in()
        else:
            self.animated_hero_out()
            self.add_screen(self.screen_in)
            self.add_screen(self.screen_out)

        self.screen_in.transition_progress = 0.0
        self.screen_in.transition_state = "in"
        self.screen_out.transition_progress = 0.0
        self.screen_out.transition_state = "out"
        self.screen_in.dispatch("on_pre_enter")
        self.screen_out.dispatch("on_pre_leave")

        self.is_active = True
        self._anim.start(self)
        self.dispatch("on_progress", 0)

        if self._direction == "in":
            self.screen_in.y = 0
            self.screen_in.opacity = 0

    def on_progress(self, progression: float) -> None:
        progression = AnimationTransition.out_quad(progression)

        if self._direction == "in":
            self.screen_in.y = (
                self.manager.y + self.manager.height * progression
            ) - self.screen_in.height
            self.screen_in.opacity = progression
        if self._direction == "out":
            self.screen_out.y = (
                self.manager.y - self.manager.height * progression
            )
            self.screen_out.opacity = 1 - progression


class MDSharedAxisTransition(MDTransitionBase):
    """
    Android default screen transition.

    .. versionadded:: 2.0.0
    """

    transition_axis = OptionProperty("z", options=["x", "y", "z"])
    """
    Axis of the transition. Available values "x", "y", and "z".

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/transition_axis.gif
        :align: center

    :attr:`transition_axis` is an :class:`~kivy.properties.OptionProperty`
    and defaults to `"x"`.
    """

    duration = NumericProperty(0.2)
    """
    Duration in seconds of the transition. Android recommends these intervals:

    .. list-table:: Android transition values (in seconds)
        :align: left
        :header-rows: 1

        * - Name
          - value
        * - small_1
          - 0.075
        * - small_2
          - 0.15
        * - medium_1
          - 0.2
        * - medium_2
          - 0.25
        * - large_1
          - 0.3
        * - large_2
          - 0.35

    :attr:`duration` is a :class:`~kivy.properties.NumericProperty` and
    defaults to 0.2 (= 200ms).
    """

    switch_animation = OptionProperty(
        "easing_emphasized",
        options=[
            "easing_standard",
            "easing_decelerated",
            "easing_accelerated",
            "easing_linear",
            "easing_emphasized",
        ],
    )
    """
    Custom material design animation transition.

    :attr:`switch_animation` is a :class:`~kivy.properties.OptionProperty` and
    defaults to `"easing_emphasized"`.
    """

    slide_distance = NumericProperty(dp(15))
    """
    Distance to which it slides left, right, bottom or up depending on axis.

    :attr:`slide_distance` is a :class:`~kivy.properties.NumericProperty` and
    defaults to `dp(15)`.
    """

    opposite = BooleanProperty(False)
    """
    Decides Transition direction.

    :attr:`opposite` is a :class:`~kivy.properties.BooleanProperty` and
    defaults to `False`.
    """

    _scale_in = None
    _scale_out = None
    _color_in = None
    _color_out = None
    _z_instructions = ()
    _z_fbos = ()
    _z_snapshot_event = None
    _last_progress = 0
    _slide_diff = 0

    def _force_layout(self, widget) -> None:
        if hasattr(widget, "do_layout"):
            try:
                widget.do_layout()
            except Exception as e:
                pass

        for child in widget.children:
            self._force_layout(child)

    def _snapshot_screen(self, screen):
        width, height = int(screen.width), int(screen.height)

        if width <= 0 or height <= 0:
            return None, None

        canvas_parent_index = -1

        if screen.parent is not None:
            canvas_parent_index = screen.parent.canvas.indexof(screen.canvas)

            if canvas_parent_index > -1:
                screen.parent.canvas.remove(screen.canvas)

        fbo = Fbo(size=(width, height), with_stencilbuffer=True)

        with fbo:
            ClearColor(0, 0, 0, 0)
            ClearBuffers(clear_color=True, clear_stencil=True, clear_depth=True)

        with fbo.before:
            PushMatrix()
            Translate(-screen.x, -screen.y, 0)

        fbo.add(screen.canvas)

        with fbo.after:
            PopMatrix()

        fbo.draw()
        texture = fbo.texture
        fbo.remove(screen.canvas)

        if screen.parent is not None and canvas_parent_index > -1:
            screen.parent.canvas.insert(canvas_parent_index, screen.canvas)

        return fbo, texture

    def _cleanup_z_transition(self) -> None:
        if self._z_snapshot_event is not None:
            self._z_snapshot_event.cancel()
            self._z_snapshot_event = None

        if self.manager is not None:
            for instruction in self._z_instructions:
                if instruction in self.manager.canvas.after.children:
                    self.manager.canvas.after.remove(instruction)

        self._z_instructions = ()
        self._z_fbos = ()
        self._scale_in = None
        self._scale_out = None
        self._color_in = None
        self._color_out = None

    def _begin_z_snapshots(self, dt=0) -> None:
        self._z_snapshot_event = None

        if not self.is_active or self.manager is None:
            return

        manager = self.manager

        self.screen_out.opacity = 1
        self.screen_in.opacity = 1
        self._force_layout(self.screen_out)
        self._force_layout(self.screen_in)

        fbo_out, tex_out = self._snapshot_screen(self.screen_out)
        fbo_in, tex_in = self._snapshot_screen(self.screen_in)

        if tex_out is not None and tex_in is not None:
            self.screen_out.opacity = 0
            self.screen_in.opacity = 0

            origin = [manager.center_x, manager.center_y]
            push_out = PushMatrix()
            self._scale_out = Scale(origin=origin)
            self._color_out = Color(1, 1, 1, 1)
            rect_out = Rectangle(
                texture=tex_out, pos=manager.pos, size=manager.size
            )
            pop_out = PopMatrix()

            push_in = PushMatrix()
            self._scale_in = Scale(origin=origin)
            self._color_in = Color(1, 1, 1, 0)
            rect_in = Rectangle(
                texture=tex_in, pos=manager.pos, size=manager.size
            )
            pop_in = PopMatrix()

            instructions = (
                push_out,
                self._scale_out,
                self._color_out,
                rect_out,
                pop_out,
                push_in,
                self._scale_in,
                self._color_in,
                rect_in,
                pop_in,
            )

            for instruction in instructions:
                manager.canvas.after.add(instruction)

            self._z_instructions = instructions
            self._z_fbos = (fbo_out, fbo_in)
            self.on_progress(self._last_progress)

    def start(self, manager):
        # Transition internal working (for developer only):
        # x:
        #    First half: screen_out opacity 1 ->  0, pos_x: 0 -> - slide distance
        #    Second half: screen_in opacity 0 -> 1, pos_x: slide distance -> 0
        # y:
        #    First half: screen_out opacity 1 ->  0, pos_y: 0 -> - slide distance
        #    Second half: screen_in opacity 0 -> 1, pos_y: slide distance -> 0
        # z:
        #   First half: screen_out snapshot opacity 1 -> 0, scale: 1 -> relative subtracted area
        #   Second half: screen_in snapshot opacity 0 -> 1, scale: relative subtracted area -> 1

        self._cleanup_z_transition()
        self._last_progress = 0

        # Init pos
        self.screen_in.pos = manager.pos
        self.screen_out.pos = manager.pos

        if self.transition_axis == "z":
            self.screen_in.size = manager.size
            self.screen_out.size = manager.size

            super().start(manager)

            # Relative subtracted area.
            if manager.width and manager.height:
                self._slide_diff = (manager.width - self.slide_distance) * (
                    manager.height - self.slide_distance
                ) / (manager.width * manager.height) - 1
            else:
                self._slide_diff = 0

            # Hide screen_in until its scheduled layout/sizing settles on the
            # next Clock tick, then capture both snapshots.
            self.screen_in.opacity = 0
            self._z_snapshot_event = Clock.schedule_once(
                self._begin_z_snapshots, 0
            )
        elif self.transition_axis in ["x", "y"]:
            # Slide distance with opposite logic.
            self._slide_diff = (
                (1 if self.opposite else -1) * self.slide_distance * 2
            )

            super().start(manager)

    def on_progress(self, progress):
        self._last_progress = progress

        # This code could be simplyfied with setattr, but it's slow
        progress = getattr(MDAnimationTransition, self.switch_animation)(
            progress
        )
        progress_i = progress - 1
        progress_d = progress * 2

        # First half.
        if progress <= 0.5:
            # Screen out animation.
            if self.transition_axis == "z":
                if self._scale_out is not None:
                    self._scale_out.xyz = (
                        *[1 + self._slide_diff * progress_d] * 2,
                        1,
                    )
                    self._color_out.a = 1 - progress_d
                    self._color_in.a = 0
            elif self.transition_axis == "x":
                self.screen_out.pos = [
                    self.manager.pos[0] + self._slide_diff * progress,
                    self.manager.pos[1],
                ]
                self.screen_out.opacity = 1 - progress_d
                self.screen_in.opacity = 0
            else:
                self.screen_out.pos = [
                    self.manager.pos[0],
                    self.manager.pos[1] - self._slide_diff * progress,
                ]
                self.screen_out.opacity = 1 - progress_d
                self.screen_in.opacity = 0
        # Second half.
        else:
            if self.transition_axis == "z":
                if self._scale_in is not None:
                    self._scale_in.xyz = (
                        *[1 - self._slide_diff * progress_i * 2] * 2,
                        1,
                    )
                    self._color_in.a = progress_d - 1
                    self._color_out.a = 0
            elif self.transition_axis == "x":
                self.screen_in.pos = [
                    self.manager.pos[0] + self._slide_diff * progress_i,
                    self.manager.pos[1],
                ]
                self.screen_in.opacity = progress_d - 1
                self.screen_out.opacity = 0
            else:
                self.screen_in.pos = [
                    self.manager.pos[0],
                    self.manager.pos[1] - self._slide_diff * progress_i,
                ]
                self.screen_in.opacity = progress_d - 1
                self.screen_out.opacity = 0

    def on_complete(self):
        self.screen_in.pos = self.manager.pos
        self.screen_out.pos = self.manager.pos
        self.screen_out.opacity = 1
        self.screen_in.opacity = 1
        self._cleanup_z_transition()

        super().on_complete()
