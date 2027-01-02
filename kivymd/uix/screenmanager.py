"""
Components/ScreenManager
========================

.. versionadded:: 1.0.0

:class:`~kivy.uix.screenmanager.ScreenManager` class equivalent.
If you want to use Hero animations you need to use
:class:`~kivymd.uix.screenmanager.MDScreenManager` not
:class:`~kivy.uix.screenmanager.ScreenManager` class.

Transition
----------

:class:`~kivymd.uix.screenmanager.MDScreenManager` class supports the following
transitions:

- :class:`~kivymd.uix.transition.MDFadeSlideTransition`
- :class:`~kivymd.uix.transition.MDSlideTransition`
- :class:`~kivymd.uix.transition.MDSwapTransition`

You need to use the :class:`~kivymd.uix.screenmanager.MDScreenManager` class
when you want to use hero animations on your screens. If you don't need hero
animation use the :class:`~kivy.uix.screenmanager.ScreenManager` class.

:class:`~kivy.uix.screenmanager.ScreenManager` class equivalent. Simplifies
working with some widget properties. For example:

ScreenManager
-------------

.. tabs::

    .. tab:: KV

        .. code-block:: kv

            ScreenManager:
                canvas:
                    Color:
                        rgba: app.theme_cls.primaryColor
                    Rectangle:
                        pos: self.pos
                        size: self.size

    .. tab:: Python

        .. code-block:: python

            from kivy.uix.screenmanager import ScreenManager
            from kivy.graphics import Color, Rectangle
            from kivymd.app import MDApp

            class MyApp(MDApp):
                def build(self):
                    layout = ScreenManager()

                    with layout.canvas:
                        Color(*self.theme_cls.primaryColor)
                        self.rect = Rectangle(pos=layout.pos, size=layout.size)

                    layout.bind(pos=self.update_rect, size=self.update_rect)

                    return layout

                def update_rect(self, layout, value):
                    self.rect.pos = layout.pos
                    self.rect.size = layout.size

            MyApp().run()

MDScreenManager
---------------

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: kv

            MDScreenManager:
                md_bg_color: app.theme_cls.primaryColor

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.uix.screenmanager import MDScreenManager
            from kivymd.app import MDApp

            class MyApp(MDApp):
                def build(self):
                    return MDScreenManager(
                        md_bg_color=self.theme_cls.primaryColor
                    )

            MyApp().run()

IOSScreenManager
----------------

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: kv

            IOSScreenManager:
                bg_color: app.theme_cls.primaryColor

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.uix.screenmanager import IOSScreenManager
            from kivymd.app import MDApp

            class MyApp(MDApp):
                def build(self):
                    return IOSScreenManager(
                        bg_color=self.theme_cls.primaryColor
                    )

            MyApp().run()

Available options are:
----------------------

- adaptive_height_
- adaptive_width_
- adaptive_size_

.. adaptive_height:

adaptive_height
---------------

.. code-block:: kv

    adaptive_height: True

Equivalent

.. code-block:: kv

    size_hint_y: None
    height: self.minimum_height

.. adaptive_width:

adaptive_width
--------------

.. code-block:: kv

    adaptive_width: True

Equivalent

.. code-block:: kv

    size_hint_x: None
    height: self.minimum_width

.. adaptive_size:

adaptive_size
-------------

.. code-block:: kv

    adaptive_size: True

Equivalent

.. code-block:: kv

    size_hint: None, None
    size: self.minimum_size
"""

__all__ = (
    "MDBaseScreenManager",
    "MDScreenManager",
    "IOSScreenManager",
)

from kivy import Logger
from kivy.clock import Clock
from kivy.properties import ListProperty, StringProperty
from kivy.uix.screenmanager import ScreenManager

from kivymd.theming import ThemableBehavior
from kivymd.uix import MDAdaptiveWidget
from kivymd.uix.behaviors import BackgroundColorBehavior, DeclarativeBehavior
from kivymd.uix.behaviors.ios.backgroundcolor_behavior import (
    IOSBackgroundColorBehavior,
)
from kivymd.uix.hero import MDHeroFrom


class MDBaseScreenManager(ScreenManager):
    """
    Base Screen for :class:`~MDScreenManager` and :class:`~IOSScreenManager`
    classes.

    For more information see in the
    :class:`~kivy.uix.screenmanager.ScreenManager
    class documentation.
    """

    current_hero = StringProperty(None, deprecated=True)
    """
    The name of the current tag for the :class:`~kivymd.uix.hero.MDHeroFrom`
    and :class:`~kivymd.uix.hero.MDHeroTo` objects that will be animated when
    animating the transition between screens.

    .. deprecated:: 1.1.0
        Use :attr:`current_heroes` attribute instead.

    See the `Hero <https://kivymd.readthedocs.io/en/latest/components/hero/>`_
    module documentation for more information about creating and using Hero
    animations.

    :attr:`current_hero` is an :class:`~kivy.properties.StringProperty`
    and defaults to `None`.
    """

    current_heroes = ListProperty()
    """
    A list of names (tags) of heroes that need to be animated when moving
    to the next screen.

    .. versionadded:: 1.1.0

    :attr:`current_heroes` is an :class:`~kivy.properties.ListProperty`
    and defaults to `[]`.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        Clock.schedule_once(self.check_transition)

    def check_transition(self, *args) -> None:
        """Sets the default type transition."""

        from kivymd.uix.transition.transition import MDTransitionBase

        if not issubclass(self.transition.__class__, MDTransitionBase):
            from kivymd.uix.transition import MDSharedAxisTransition

            self.transition = MDSharedAxisTransition()

    def get_hero_from_widget(self) -> list:
        """
        Get a list of :class:`~kivymd.uix.hero.MDHeroFrom` objects according
        to the tag names specified in the :attr:`~current_heroes` list.
        """

        heroes = [
            widget
            for screen in self.screens
            for widget in screen.walk(restrict=True)
            if isinstance(widget, MDHeroFrom)
        ]

        return [
            hero
            for name_hero in self.current_heroes
            for hero in heroes
            if hero.tag == name_hero
        ]

    def on_current_hero(self, instance, value: str) -> None:
        """
        Fired when the value of the :attr:`current_hero` attribute changes.
        """

        Logger.warning(
            "KivyMD: "
            "`kivymd/uix/screenmanager.MDScreenManager.current_hero` "
            "attribute is deprecated. "
            "Use `kivymd/uix/screenmanager.MDScreenManager.current_heroes` "
            "attribute instead."
        )
        if value:
            self.current_heroes = [value]
        else:
            self.current_heroes = []


class MDScreenManager(
    DeclarativeBehavior,
    ThemableBehavior,
    BackgroundColorBehavior,
    MDBaseScreenManager,
    MDAdaptiveWidget,
):
    """
    Screen manager. This is the main class that will control your
    :class:`~kivymd.uix.screen.MDScreen` stack and memory.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~MDBaseScreenManager` and
    :class:`~kivymd.uix.MDAdaptiveWidget`
    classes documentation.
    """


class IOSScreenManager(
    DeclarativeBehavior,
    ThemableBehavior,
    IOSBackgroundColorBehavior,
    MDBaseScreenManager,
    MDAdaptiveWidget,
):
    """
    Screen manager. This is the main class that will control your
    :class:`~kivymd.uix.screen.IOSScreen` stack and memory.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.ios.backgroundcolor_behavior.IOSBackgroundColorBehavior` and
    :class:`~MDBaseScreenManager` and
    :class:`~kivymd.uix.MDAdaptiveWidget`
    classes documentation.
    """
