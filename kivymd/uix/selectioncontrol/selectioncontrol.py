"""
Components/SelectionControls
============================

.. seealso::

    `Material Design spec, Checkbox <https://m3.material.io/components/checkbox/overview>`_

    `Material Design spec, Switch <https://m3.material.io/components/switch/overview>`_

.. rubric:: Selection controls allow the user to select options.

`KivyMD` provides the following selection controls classes for use:

- MDCheckbox_
- MDSwitch_
- IOSSwitch_

.. MDCheckbox:

MDCheckbox
----------

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox.png
    :align: center

Usage
-----

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp


            KV = '''
            MDFloatLayout:

                MDCheckbox:
                    size_hint: None, None
                    size: "48dp", "48dp"
                    pos_hint: {'center_x': .5, 'center_y': .5}
            '''


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    self.theme_cls.theme_style = "Dark"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.floatlayout import MDFloatLayout
            from kivymd.uix.selectioncontrol import MDCheckbox


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    self.theme_cls.theme_style = "Dark"
                    return (
                        MDFloatLayout(
                            MDCheckbox(
                                size_hint=(None, None),
                                size=("48dp", "48dp"),
                                pos_hint={'center_x': .5, 'center_y': .5},
                            )
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox.gif
    :align: center

.. Note:: Be sure to specify the size of the checkbox. By default, it is
    `(dp(48), dp(48))`, but the ripple effect takes up all the available
    space.

Control state
-------------

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: kv

            MDCheckbox:
                on_active: app.on_checkbox_active(*args)

    .. tab:: Declarative Python style

        .. code-block:: python

            MDCheckbox(
                on_active=self.on_checkbox_active,
            )

.. code-block:: python

    def on_checkbox_active(self, checkbox, value):
        if value:
            print('The checkbox', checkbox, 'is active', 'and', checkbox.state, 'state')
        else:
            print('The checkbox', checkbox, 'is inactive', 'and', checkbox.state, 'state')

MDCheckbox with group
---------------------

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp

            KV = '''
            <Check@MDCheckbox>:
                group: 'group'
                size_hint: None, None
                size: dp(48), dp(48)


            MDFloatLayout:

                Check:
                    active: True
                    pos_hint: {'center_x': .4, 'center_y': .5}

                Check:
                    pos_hint: {'center_x': .6, 'center_y': .5}
            '''


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    self.theme_cls.theme_style = "Dark"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.material_resources import dp

            from kivymd.app import MDApp
            from kivymd.uix.floatlayout import MDFloatLayout
            from kivymd.uix.selectioncontrol import MDCheckbox


            class Check(MDCheckbox):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.group = 'group'
                    self.size_hint = (None, None)
                    self.size = (dp(48), dp(48))


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    self.theme_cls.theme_style = "Dark"
                    return (
                        MDFloatLayout(
                            Check(
                                pos_hint={'center_x': 0.4, 'center_y': 0.5},
                            ),
                            Check(
                                pos_hint={'center_x': 0.6, 'center_y': 0.5},
                            )
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox-group.gif
    :align: center

Parent and child checkboxes
---------------------------

Checkboxes can have a parent-child relationship with other checkboxes. When
the parent checkbox is checked, all child checkboxes are checked. If a parent
checkbox is unchecked, all child checkboxes are unchecked. If some, but not all,
child checkboxes are checked, the parent checkbox becomes an indeterminate
checkbox.

Usage
-----

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: kv

            MDCheckbox:
                group: "root"  # this is a required name for the parent checkbox group

            MDCheckbox:
                group: "child"  # this is a required name for a group of child checkboxes

            MDCheckbox:
                group: "child"  # this is a required name for a group of child checkboxes

    .. tab:: Declarative Python style

        .. code-block:: python

            MDCheckbox(
                # This is a required name for the parent checkbox group.
                group="root",
            )

            MDCheckbox(
                # This is a required name for a group of child checkboxes.
                group="child",
            )

            MDCheckbox(
                # This is a required name for a group of child checkboxes.
                group="child",
            )

Example
-------

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.properties import StringProperty

            from kivymd.app import MDApp
            from kivymd.uix.boxlayout import MDBoxLayout

            KV = '''
            <CheckItem>
                adaptive_height: True

                MDCheckbox:
                    group: root.group

                MDLabel:
                    text: root.text
                    adaptive_height: True
                    padding_x: "12dp"
                    pos_hint: {"center_y": .5}


            MDBoxLayout:
                orientation: "vertical"
                md_bg_color: self.theme_cls.backgroundColor

                MDBoxLayout:
                    orientation: "vertical"
                    adaptive_height: True
                    padding: "12dp", "36dp", 0, 0
                    spacing: "12dp"

                    CheckItem:
                        text: "Recieve emails"
                        group: "root"

                    MDBoxLayout:
                        orientation: "vertical"
                        adaptive_height: True
                        padding: "24dp", 0, 0, 0
                        spacing: "12dp"

                        CheckItem:
                            text: "Daily"
                            group: "child"

                        CheckItem:
                            text: "Weekly"
                            group: "child"

                        CheckItem:
                            text: "Monthly"
                            group: "child"

                MDWidget:
            '''


            class CheckItem(MDBoxLayout):
                text = StringProperty()
                group = StringProperty()


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Teal"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivy.properties import StringProperty

            from kivymd.app import MDApp
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.label import MDLabel
            from kivymd.uix.selectioncontrol import MDCheckbox
            from kivymd.uix.widget import MDWidget


            class CheckItem(MDBoxLayout):
                text = StringProperty()
                group = StringProperty()

                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)
                    self.adaptive_height = True
                    self.widgets = [
                        MDCheckbox(
                            group=self.group,
                        ),
                        MDLabel(
                            text=self.text,
                            adaptive_height=True,
                            padding_x="12dp",
                            pos_hint={"center_y": .5},
                        ),
                    ]


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Teal"
                    return (
                        MDBoxLayout(
                            MDBoxLayout(
                                CheckItem(
                                    text="Recieve emails",
                                    group="root",
                                ),
                                MDBoxLayout(
                                    CheckItem(
                                        text="Daily",
                                        group="child",
                                    ),
                                    CheckItem(
                                        text="Weekly",
                                        group="child",
                                    ),
                                    CheckItem(
                                        text="Monthly",
                                        group="child",
                                    ),
                                    orientation="vertical",
                                    adaptive_height=True,
                                    padding=("24dp", 0, 0, 0),
                                    spacing="12dp",
                                ),
                                orientation="vertical",
                                adaptive_height=True,
                                padding=("12dp", "36dp", 0, 0),
                                spacing="12dp",
                            ),
                            MDWidget(),
                            orientation="vertical",
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox-parent-child.gif
    :align: center

.. MDSwitch:

MDSwitch
--------

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch.png
    :align: center

Usage
-----

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp

            KV = '''
            MDFloatLayout:

                MDSwitch:
                    pos_hint: {'center_x': .5, 'center_y': .5}
            '''


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    self.theme_cls.theme_style = "Dark"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.floatlayout import MDFloatLayout
            from kivymd.uix.selectioncontrol import MDSwitch


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    self.theme_cls.theme_style = "Dark"
                    return (
                        MDFloatLayout(
                            MDSwitch(
                                pos_hint={'center_x': .5, 'center_y': .5},
                            )
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/md-switch.gif
    :align: center

.. Note:: Control state of :class:`~MDSwitch` same way as in
    :class:`~MDCheckbox`.

.. IOSSwitch:

IOSSwitch
---------

.. seealso::

    `Human Interface Guidelines, Toggles <https://developer.apple.com/design/human-interface-guidelines/toggles>`_

.. rubric:: A toggle lets people choose between a pair of opposing states, like
    on and off, using a different appearance to indicate each state.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-components-toggles-intro.png
    :align: center

Usage
-----

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.screen import MDScreen

            KV = '''
            <MyScreen>

                FitImage:
                    source: "bg.png"

                IOSSwitch:
                    active: True
                    target_background: root
                    pos_hint: {'center_x': .5, 'center_y': .5}
            '''


            class MyScreen(MDScreen):
                pass


            class Example(MDApp):
                def build(self):
                    Builder.load_string(KV)
                    return MyScreen()


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.fitimage import FitImage
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.selectioncontrol import IOSSwitch


            class MyScreen(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.widgets = [
                        FitImage(
                            source="bg.png",
                        ),
                        IOSSwitch(
                            active=True,
                            target_background=self,
                            pos_hint={'center_x': .5, 'center_y': .5},
                        ),
                    ]


            class Example(MDApp):
                def build(self):
                    return MyScreen()


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-components-switch-usage.gif
    :align: center
"""

__all__ = [
    "MDCheckbox",
    "MDSwitch",
    "IOSSwitch",
    "BaseSwitch",
    "ActiveBehavior",
]

import os

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    BoundedNumericProperty,
    ColorProperty,
    ListProperty,
    NumericProperty,
    ObjectProperty,
    StringProperty,
)
from kivy.uix.behaviors import ButtonBehavior, ToggleButtonBehavior
from kivy.uix.floatlayout import FloatLayout

from kivymd import uix_path
from kivymd.theming import ThemableBehavior
from kivymd.uix.behaviors import (
    RippleBehavior,
    IOSGlassBehavior,
    ScaleBehavior,
)
from kivymd.uix.behaviors.state_layer_behavior import StateLayerBehavior
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.label import MDIcon

with open(
    os.path.join(uix_path, "selectioncontrol", "selectioncontrol.kv"),
    encoding="utf-8",
) as kv_file:
    Builder.load_string(kv_file.read())


class BaseSwitch:
    """Base class for MD and iOS switches."""

    thumb_color_active = ColorProperty(None)
    """
    The color in (r, g, b, a) or string format of the thumb when the switch is active.

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            active: True
            thumb_color_active: "brown"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-thumb-color-active.png
        :align: center

    :attr:`thumb_color_active` is an :class:`~kivy.properties.ColorProperty`
    and default to `None`.
    """

    thumb_color_inactive = ColorProperty(None)
    """
    The color in (r, g, b, a) or string format of the thumb when the switch is inactive.

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            thumb_color_inactive: "brown"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-thumb-color-inactive.png
        :align: center

    :attr:`thumb_color_inactive` is an :class:`~kivy.properties.ColorProperty`
    and default to `None`.
    """

    thumb_color_disabled = ColorProperty(None)
    """
    The color in (r, g, b, a) or string format of the thumb when the switch is
    in the disabled state.

    .. code-block:: kv

        MDSwitch:
            active: True
            thumb_color_disabled: "brown"
            disabled: True

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-thumb-color-disabled.png
        :align: center

    :attr:`thumb_color_disabled` is an :class:`~kivy.properties.ColorProperty`
    and default to `None`.
    """

    track_color_active = ColorProperty(None)
    """
    The color in (r, g, b, a) or string format of the track when the switch is active.

    .. code-block:: kv

        MDSwitch:
            active: True
            track_color_active: "red"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-track-color-active.png
        :align: center

    :attr:`track_color_active` is an :class:`~kivy.properties.ColorProperty`
    and default to `None`.
    """

    track_color_inactive = ColorProperty(None)
    """
    The color in (r, g, b, a) or string format of the track when the switch is inactive.

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            track_color_inactive: "red"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-track-color-inactive.png
        :align: center

    :attr:`track_color_inactive` is an :class:`~kivy.properties.ColorProperty`
    and default to `None`.
    """

    track_color_disabled = ColorProperty(None)
    """
    The color in (r, g, b, a) or string format of the track when the switch is
    in the disabled state.

    .. code-block:: kv

        MDSwitch:
            track_color_disabled: "lightgrey"
            disabled: True

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-track-color-disabled.png
        :align: center

    :attr:`track_color_disabled` is an :class:`~kivy.properties.ColorProperty`
    and default to `None`.
    """

    disable_animation = BooleanProperty(False)
    """
    Disable the switch animation.

    .. versionadded:: 2.0.0

    .. code-block:: kv

        MDSwitch:
            focus_behavior: False
            ripple_effect: False
            disable_animation: True

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-disable-animation.gif
        :align: center

    :attr:`disable_animation` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """


class ActiveBehavior:
    """
    Trigger the 'on_active' event when the 'active' property changes.

    This method is automatically called whenever the 'active' property
    changes its value. It dispatches the 'on_active' event with the new
    value of 'active'.

    Args:
        instance: The instance of the property that triggered this callback
                  (usually self).
        value (bool): The new value of the 'active' property.

    Implements:

        .. code-block:: python

            MDCheckbox(
                on_active=self.callback,
            )
            MDSwitch(
                on_active=self.callback,
            )

    .. versionadded:: 2.0.1
    """

    active = BooleanProperty(False)
    """
    Indicates if the switch/checkbox is active or inactive.

    :attr:`active` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    __events__ = ("on_active",)

    def __init__(self, **kwargs):
        callback = kwargs.pop("on_active", None)

        super().__init__(**kwargs)

        if callback:
            self.bind(on_active=callback)

        self.bind(active=self._trigger_on_active)

    def _trigger_on_active(self, instance, value):
        self.dispatch("on_active", value)


class MDCheckbox(
    ActiveBehavior,
    RippleBehavior,
    ScaleBehavior,
    ToggleButtonBehavior,
    MDIcon,
):
    """
    Checkbox class.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.state_layer_behavior.StateLayerBehavior` and
    :class:`~kivymd.uix.behaviors.ripple_behavior.RippleBehavior` and
    :class:`~kivymd.uix.behaviors.scale_behavior.ScaleBehavior` and
    :class:`~kivy.uix.behaviors.ToggleButtonBehavior` and
    :class:`~kivymd.uix.label.label.MDIcon`
    classes documentation.
    """

    __allow_child_checkboxes_active = True
    __allow_root_checkbox_active = True

    checkbox_icon_normal = StringProperty("checkbox-blank-outline")
    """
    Background icon of the checkbox used for the default graphical
    representation when the checkbox is not pressed.

    :attr:`checkbox_icon_normal` is a :class:`~kivy.properties.StringProperty`
    and defaults to `'checkbox-blank-outline'`.
    """

    checkbox_icon_down = StringProperty("checkbox-marked")
    """
    Background icon of the checkbox used for the default graphical
    representation when the checkbox is pressed.

    :attr:`checkbox_icon_down` is a :class:`~kivy.properties.StringProperty`
    and defaults to `'checkbox-marked'`.
    """

    radio_icon_normal = StringProperty("checkbox-blank-circle-outline")
    """
    Background icon (when using the `group` option) of the checkbox used for
    the default graphical representation when the checkbox is not pressed.

    :attr:`radio_icon_normal` is a :class:`~kivy.properties.StringProperty`
    and defaults to `'checkbox-blank-circle-outline'`.
    """

    radio_icon_down = StringProperty("checkbox-marked-circle")
    """
    Background icon (when using the `group` option) of the checkbox used for
    the default graphical representation when the checkbox is pressed.

    :attr:`radio_icon_down` is a :class:`~kivy.properties.StringProperty`
    and defaults to `'checkbox-marked-circle'`.
    """

    color_active = ColorProperty(None)
    """
    Color in (r, g, b, a) or string format when the checkbox is in the active state.

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDCheckbox:
            color_active: "red"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox-color-active.png
        :align: center

    :attr:`color_active` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    color_inactive = ColorProperty(None)
    """
    Color in (r, g, b, a) or string format when the checkbox is in the inactive state.

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDCheckbox:
            color_inactive: "blue"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox-color-inactive.png
        :align: center

    :attr:`color_inactive` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    color_disabled = ColorProperty(None)
    """
    Color in (r, g, b, a) or string format when the checkbox is in the disabled state.

    .. versionadded:: 2.0.0
        Use :attr:`color_disabled` instead.

    :attr:`color_disabled` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    # Deprecated property.

    disabled_color = ColorProperty(None)
    """
    Color in (r, g, b, a) or string format when the checkbox is in the disabled state.

    .. deprecated:: 2.0.0
        Use :attr:`color_disabled` instead.

    :attr:`disabled_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    selected_color = ColorProperty(None, deprecated=True)
    """
    Color in (r, g, b, a) or string format when the checkbox is in the active state.

    .. deprecated:: 1.0.0
        Use :attr:`color_active` instead.

    :attr:`selected_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    unselected_color = ColorProperty(None, deprecated=True)
    """
    Color in (r, g, b, a) or string format when the checkbox is in the inactive state.

    .. deprecated:: 1.0.0
        Use :attr:`color_inactive` instead.

    :attr:`unselected_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    disable_animation = BooleanProperty(False)
    """
    Disable the checkbox animation.

    .. versionadded:: 2.0.0

    .. code-block:: kv

        MDCheckbox:
            focus_behavior: False
            ripple_effect: False
            disable_animation: True

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/checkbox-disable-animation.gif
        :align: center

    :attr:`disable_animation` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    _current_color = ColorProperty([0.0, 0.0, 0.0, 0.0])

    def __init__(self, **kwargs):
        self.check_anim_out = Animation(
            scale_value_x=0, scale_value_y=0, duration=0.1, t="out_quad"
        )
        self.check_anim_in = Animation(
            scale_value_x=1, scale_value_y=1, duration=0.1, t="out_quad"
        )

        super().__init__(**kwargs)

        self.check_anim_out.bind(
            on_complete=lambda *x: self.check_anim_in.start(self)
        )
        self.bind(
            checkbox_icon_normal=self.update_icon,
            checkbox_icon_down=self.update_icon,
            radio_icon_normal=self.update_icon,
            radio_icon_down=self.update_icon,
            group=self.update_icon,
            active=self.update_icon,
        )
        self.update_icon()

    def update_icon(self, *args) -> None:
        """
        Fired when the values of
        :attr:`checkbox_icon_normal` and
        :attr:`checkbox_icon_down` and
        :attr:`radio_icon_normal` and
        :attr:`group`
        change.
        """

        if self.active:
            self.icon = (
                self.radio_icon_down
                if self.group and self.group not in ["root", "child"]
                else (
                    self.checkbox_icon_down
                    if self.group != "root"
                    else "minus-box"
                )
            )
        else:
            self.icon = (
                self.radio_icon_normal
                if self.group and self.group not in ["root", "child"]
                else self.checkbox_icon_normal
            )

    def set_root_active(self) -> None:
        root_checkbox = ToggleButtonBehavior.get_group("root")

        if root_checkbox:
            MDCheckbox.__allow_root_checkbox_active = False
            root_checkbox[0].active = True in [
                child.active for child in ToggleButtonBehavior.get_group("child")
            ]
            MDCheckbox.__allow_root_checkbox_active = True

    def set_child_active(self, active: bool):
        for child in ToggleButtonBehavior.get_group("child"):
            child.active = active

        MDCheckbox.__allow_child_checkboxes_active = True

    def on_pressed(self, *args) -> None:
        """Fired when the values of :attr:`state` change."""

        is_down = self.pressed

        # Without animation.
        if self.disable_animation:
            self.scale_value_x = 1
            self.scale_value_y = 1
        # With animation.
        else:
            self.check_anim_in.cancel(self)

            if is_down or not self.group:
                self.check_anim_out.start(self)

        if is_down:
            if self.group:
                self._release_group(self)

            self.active = not self.active

    def on_active(self, *args) -> None:
        """Fired when the values of :attr:`active` change."""

        if (
            self.group
            and self.group == "root"
            and MDCheckbox.__allow_root_checkbox_active
        ):
            self.set_child_active(self.active)
        elif self.group and self.group == "child":
            if MDCheckbox.__allow_child_checkboxes_active:
                self.set_root_active()

    def on_touch_down(self, touch):
        if self.collide_point(touch.x, touch.y):
            if self.group and self.group == "root":
                MDCheckbox.__allow_child_checkboxes_active = False

        return super().on_touch_down(touch)

    def _release_group(self, current):
        if not self.group or self.group in ["root", "child"]:
            return

        for widget in ToggleButtonBehavior.get_group(self.group):
            if widget is not current:
                widget.active = False


class ThumbIcon(MDIcon):
    """
    Implements icon for the :class:`~Thumb` widget.

    .. versionadded:: 1.0.0

    For more information, see in the :class:`~kivymd.uix.label.MDIcon`
    class documentation.
    """


class Thumb(RippleBehavior, ButtonBehavior, MDFloatLayout):
    """
    Implements a thumb for the :class:`~MDSwitch` widget.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.state_layer_behavior.RippleBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivymd.uix.floatlayout.MDFloatLayout`
    classes documentation.
    """

    def _set_ellipse(self, instance, value):
        self.ellipse.size = (self._ripple_rad, self._ripple_rad)

        if self.ellipse.size[0] > self.width * 1.5 and not self._fading_out:
            self.fade_out()

        self.ellipse.pos = (
            self.center_x - self._ripple_rad / 2.0,
            self.center_y - self._ripple_rad / 2.0,
        )
        self.stencil.pos = (
            self.center_x - (self.width * self.ripple_scale) / 2,
            self.center_y - (self.height * self.ripple_scale) / 2,
        )


class MDSwitch(
    BaseSwitch,
    ActiveBehavior,
    StateLayerBehavior,
    ButtonBehavior,
    MDFloatLayout,
):
    """
    Switch class.

    For more information, see in the
    :class:`~BaseSwitch` and
    :class:`~ActiveBehavior` and
    :class:`~kivymd.uix.behaviors.state_layer_behavior.StateLayerBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivymd.uix.floatlayout.MDFloatLayout` and
    classes documentation.
    """

    width = BoundedNumericProperty(dp(52), min=dp(52), max=dp(52))

    height = BoundedNumericProperty(dp(32), min=dp(32), max=dp(32))

    md_bg_color_disabled = ColorProperty(None)
    """
    The background color in (r, g, b, a) or string format of the switch when
    the switch is disabled.

    :attr:`md_bg_color_disabled` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    ripple_effect = BooleanProperty(True)
    """
    Allows or does not allow the ripple effect when activating/deactivating
    the switch.

    .. versionadded:: 2.0.0

    :attr:`ripple_effect` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `True`.
    """

    icon_active = StringProperty()
    """
    Thumb icon when the switch is in the active state (only M3 style).

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            active: True
            icon_active: "check"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-icon-active.png
        :align: center

    :attr:`icon_active` is a :class:`~kivy.properties.StringProperty`
    and defaults to `''`.
    """

    icon_inactive = StringProperty()
    """
    Thumb icon when the switch is in an inactive state (only M3 style).

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            icon_inactive: "close"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-icon-inactive.png
        :align: center

    :attr:`icon_inactive` is a :class:`~kivy.properties.StringProperty`
    and defaults to `''`.
    """

    icon_active_color = ColorProperty(None)
    """
    Thumb icon color in (r, g, b, a) or string format when the switch is in the
    active state (only M3 style).

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            active: True
            icon_active: "check"
            icon_active_color: "white"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-icon-active-color.png
        :align: center

    :attr:`icon_active_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    icon_inactive_color = ColorProperty(None)
    """
    Thumb icon color in (r, g, b, a) or string format when the switch is in an
    inactive state (only M3 style).

    .. versionadded:: 1.0.0

    .. code-block:: kv

        MDSwitch:
            icon_inactive: "close"
            icon_inactive_color: "grey"

    .. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/switch-icon-inactive-color.png
        :align: center

    :attr:`icon_inactive_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    line_color_disabled = ColorProperty(None)
    """
    The color of the outline in the disabled state

    .. versionadded:: 2.0.0

    :attr:`line_color_disabled` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    _thumb_pos = ListProperty([0, 0])
    _line_color = ColorProperty(None)

    __events__ = ("on_press", "on_release", "on_active")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.bind(icon_active=self.set_icon, icon_inactive=self.set_icon)
        Clock.schedule_once(lambda x: self.on_active(self, self.active))

    def set_icon(self, instance_switch, icon_value: str) -> None:
        """
        Fired when the values of
        :attr:`icon_active` and :attr:`icon_inactive` change.
        """

        def set_icon(*args):
            icon = icon_value if icon_value else "blank"
            self.ids.thumb.ids.icon.icon = icon

        Clock.schedule_once(set_icon, 0.2)

    def on_line_color(self, instance, value) -> None:
        """Fired when the values of :attr:`line_color` change."""

        if not self.disabled:
            self._line_color = value

    def on_ripple_effect(self, instance, value) -> None:
        """Fired when the values of :attr:`ripple_effect` change."""

        self.ids.thumb.ripple_effect = value

    def on_active(self, *args) -> None:
        """Fired when the values of :attr:`active` change."""

        thumb = self.ids.get("thumb")

        if not thumb:
            return

        if len(args) == 2:
            active_value = args[1]
        else:
            active_value = args[0]

        size = (
            ((dp(16), dp(16)) if not self.icon_inactive else (dp(24), dp(24)))
            if not active_value
            else (dp(24), dp(24))
        )
        icon = "blank"

        if self.icon_active and active_value:
            icon = self.icon_active
        elif self.icon_inactive and not active_value:
            icon = self.icon_inactive

        # Without animation.
        if self.disable_animation:
            self.ids.thumb.size = size
        # With animation.
        else:
            Animation(size=size, t="out_quad", d=0.2).start(self.ids.thumb)

        self.set_icon(self, icon)
        self._update_thumb_pos()

    # FIXME: If you move the cursor from the switch during the
    #  `on_touch_down` event, the animation of returning the thumb to
    #  the previous size does not work. The following code fixes this.
    def on_thumb_down(self) -> None:
        """
        Fired at the on_touch_down event of the :class:`~Thumb` object.
        Indicates the state of the switch "on/off" by an animation of
        increasing the size of the thumb.
        """

        if self.active:
            size = (dp(28), dp(28))
        else:
            size = (dp(24), dp(24))

        # Without animation.
        if self.disable_animation:
            self.ids.thumb.size = size
        # With animation.
        else:
            Animation(size=size, t="out_quad", d=0.2).start(self.ids.thumb)

    def _update_thumb_pos(self, *args, animation=True):
        if self.active:
            _thumb_pos = (
                self.width - dp(46 if self.icon_inactive else 40),
                self.height / 2 - dp(16),
            )
        else:
            _thumb_pos = (
                0 if not self.icon_inactive else dp(-14),
                self.height / 2 - dp(16),
            )

        Animation.cancel_all(self, "_thumb_pos")

        # Without animation.
        if self.disable_animation:
            self._thumb_pos = _thumb_pos
        # With animation.
        else:
            if animation:
                Animation(
                    _thumb_pos=_thumb_pos, duration=0.2, t="out_quad"
                ).start(self)
            else:
                self._thumb_pos = _thumb_pos


# ------------------------------------ IOS ------------------------------------


class IOSThumb(IOSGlassBehavior, ThemableBehavior, FloatLayout):
    """
    Implements a iOS-style thumb for the :class:`~IOSSwitch` widget.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.ios.glass_behavior.IOSGlassBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivy.uix.floatlayout.FloatLayout`
    classes documentation.
    """

    _color = ColorProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.lens_power = 0.05
        self.bevel_power = 0.15
        self.blur_amount = 2

    def on_pos(self, *args) -> None:
        """Fired when the value :attr:`pos` change."""

        self._on_bg_update()

    def on_size(self, *args) -> None:
        """Fired when the value :attr:`size` change."""

        self.border_radius = [self.height / 2.0] * 4
        self._on_bg_update()


class IOSSwitch(
    BaseSwitch,
    ThemableBehavior,
    ActiveBehavior,
    ButtonBehavior,
    FloatLayout,
):
    """
    IOSSwitch – iOS-style toggle switch with animated thumb.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~BaseSwitch` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~ActiveBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivy.uix.floatlayout.FloatLayout`
    classes documentation.
    """

    target_background = ObjectProperty(None)
    """
    Reference to a background widget to which the switch applies.

    :attr:`target_background` is a :class:`~kivy.properties.ObjectProperty`
    and defaults to `None`.
    """

    track_width = NumericProperty(dp(60))
    """
    Width of the switch track.

    :attr:`track_width` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(60)`.
    """

    track_height = NumericProperty(dp(24))
    """
    Height of the switch track.

    :attr:`track_height` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(24)`.
    """

    padding = NumericProperty(dp(2))
    """
    Thumb padding from the track edges in the resting state.

    :attr:`padding` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(2)`.
    """

    thumb_width = NumericProperty(dp(30))
    """
    Width of the thumb in the resting (unpressed) state.

    :attr:`thumb_width` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(30)`.
    """

    pressed_expansion = NumericProperty(dp(24))
    """
    Additional width expansion of the thumb when pressed or dragged.

    :attr:`pressed_expansion` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(24)`.
    """

    pressed_expansion_height = NumericProperty(dp(18))
    """
    Additional height expansion of the thumb when pressed or dragged.

    :attr:`pressed_expansion_height` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(18)`.
    """

    __events__ = ("on_active",)

    _thumb_w = NumericProperty(0)
    _thumb_h = NumericProperty(0)
    _thumb_x = NumericProperty(0)
    _thumb_y = NumericProperty(0)

    def __init__(self, **kwargs):
        # List of properties for IOSThumb (IOSGlassBehavior).
        thumb_keys = ("lens_power", "bevel_power", "blur_amount", "glass_color")
        self._thumb_custom_kwargs = {
            key: kwargs.pop(key) for key in thumb_keys if key in kwargs
        }

        self._touch_dragging = False
        self._start_touch_x = 0
        self._initial_thumb_x = 0
        self._has_moved = False

        super().__init__(**kwargs)

        Clock.schedule_once(lambda dt: self._apply_thumb_properties())

        self.size = (self.track_width, self.track_height)

        self.bind(
            track_width=self._update_geometry,
            track_height=self._update_geometry,
        )
        self.bind(
            padding=lambda *args: self._sync_thumb(),
            thumb_width=lambda *args: self._sync_thumb(),
            pressed_expansion=lambda *args: self._sync_thumb(),
            pressed_expansion_height=lambda *args: self._sync_thumb(),
        )

        Clock.schedule_once(lambda dt: self._sync_thumb())

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos) and not self.disabled:
            touch.grab(self)
            self._touch_dragging = True
            self._start_touch_x = touch.x
            self._initial_thumb_x = self._thumb_x
            self._has_moved = False

            if not self.disable_animation:
                self._animate_press()

            return True

        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if touch.grab_current is self:
            if not self._has_moved:
                if abs(touch.x - self._start_touch_x) > dp(3):
                    self._has_moved = True

                    Animation.stop_all(
                        self, "_thumb_w", "_thumb_h", "_thumb_x", "_thumb_y"
                    )
                    Animation.stop_all(
                        self.ids.ios_thumb, "_press_factor", "_scale_factor"
                    )

                    self._initial_thumb_x = self._thumb_x
                    self._start_touch_x = touch.x

            if self._has_moved:
                exp_w, exp_h = self._get_expanded_size()
                dx = touch.x - self._start_touch_x

                min_limit = -self.pressed_expansion
                max_limit = self.track_width + self.pressed_expansion - exp_w

                new_x = max(
                    min_limit, min(self._initial_thumb_x + dx, max_limit)
                )
                self._thumb_x = new_x

                min_x = self.padding
                max_x = self.track_width - self.padding - exp_w
                mid_point = min_x + (max_x - min_x) / 2

                new_active = self._thumb_x > mid_point

                if self.active != new_active:
                    self.active = new_active

            return True

        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch.grab_current is self:
            touch.ungrab(self)
            self._touch_dragging = False

            if not self._has_moved:
                self.active = not self.active
            else:
                exp_w, _ = self._get_expanded_size()
                min_x = self.padding
                max_x = self.track_width - self.padding - exp_w
                mid_point = min_x + (max_x - min_x) / 2

                self.active = self._thumb_x > mid_point
                self._animate_toggle()

            return True

        return super().on_touch_up(touch)

    def on_active(self, *args):
        """Fired when the values of :attr:`active` change."""

        if not self._touch_dragging:
            self._animate_toggle()

    def _update_geometry(self, *args):
        self.size = (self.track_width, self.track_height)
        self._sync_thumb()

    def _get_normal_size(self):
        h = max(dp(10), self.track_height - self.padding * 2)
        w = max(h, self.thumb_width)

        return w, h

    def _get_expanded_size(self):
        norm_w, norm_h = self._get_normal_size()
        w = norm_w + self.pressed_expansion
        h = norm_h + self.pressed_expansion_height

        return w, h

    def _animate_press(self):
        thumb = self.ids.get("ios_thumb")

        if not thumb:
            return

        Animation.stop_all(self, "_thumb_w", "_thumb_h", "_thumb_x", "_thumb_y")
        Animation.stop_all(thumb, "_press_factor", "_scale_factor")

        exp_w, exp_h = self._get_expanded_size()

        if self.active:
            target_x = self.track_width + self.pressed_expansion - exp_w
        else:
            target_x = -self.pressed_expansion

        target_y = (self.track_height - exp_h) / 2

        # If animations are disabled, set the final state immediately.
        if self.disable_animation:
            self._thumb_w = exp_w
            self._thumb_h = exp_h
            self._thumb_x = target_x
            self._thumb_y = target_y
            thumb._press_factor = 1.0
            thumb._scale_factor = 1.0

            return

        anim_switch = Animation(
            _thumb_w=exp_w,
            _thumb_h=exp_h,
            _thumb_x=target_x,
            _thumb_y=target_y,
            d=0.14,
            t="out_quad",
        )
        anim_glass = Animation(
            _press_factor=1.0, _scale_factor=1.0, d=0.14, t="out_quad"
        )

        anim_switch.start(self)
        anim_glass.start(thumb)

    def _animate_toggle(self):
        thumb = self.ids.get("ios_thumb")

        if not thumb:
            return

        Animation.stop_all(self, "_thumb_w", "_thumb_h", "_thumb_x", "_thumb_y")
        Animation.stop_all(thumb, "_press_factor", "_scale_factor")

        norm_w, norm_h = self._get_normal_size()
        exp_w, exp_h = self._get_expanded_size()

        norm_y = (self.track_height - norm_h) / 2
        exp_y = (self.track_height - exp_h) / 2

        if self.active:
            overreach_x = self.track_width + self.pressed_expansion - exp_w
            final_x = self.track_width - self.padding - norm_w
        else:
            overreach_x = -self.pressed_expansion
            final_x = self.padding

        # If animations are disabled, set the final state immediately.
        if self.disable_animation:
            self._thumb_w = norm_w
            self._thumb_h = norm_h
            self._thumb_x = final_x
            self._thumb_y = norm_y
            thumb._press_factor = 0.0
            thumb._scale_factor = 1.0

            return

        anim_move = Animation(
            _thumb_x=overreach_x,
            _thumb_w=exp_w,
            _thumb_h=exp_h,
            _thumb_y=exp_y,
            d=0.25,
            t="easing_decelerated",
        )

        anim_shrink = Animation(
            _thumb_w=norm_w,
            _thumb_h=norm_h,
            _thumb_x=final_x,
            _thumb_y=norm_y,
            d=0.3,
            t="easing_accelerated",
        )

        anim_glass_on = Animation(_press_factor=1.0, d=0.1, t="out_quad")
        anim_glass_off = Animation(
            _press_factor=0.0, _scale_factor=1.0, d=0.12, t="out_quad"
        )

        (anim_move + anim_shrink).start(self)
        (anim_glass_on + anim_glass_off).start(thumb)

    def _sync_thumb(self):
        thumb = self.ids.get("ios_thumb")

        if not thumb:
            return

        Animation.stop_all(self, "_thumb_w", "_thumb_h", "_thumb_x", "_thumb_y")
        Animation.stop_all(thumb, "_press_factor", "_scale_factor")

        norm_w, norm_h = self._get_normal_size()

        self._thumb_w = norm_w
        self._thumb_h = norm_h
        self._thumb_x = (
            (self.track_width - self.padding - norm_w)
            if self.active
            else self.padding
        )
        self._thumb_y = (self.track_height - norm_h) / 2

        thumb._press_factor = 0.0
        thumb._scale_factor = 1.0

    def _apply_thumb_properties(self):
        thumb = self.ids.get("ios_thumb")

        if thumb:
            for key, val in self._thumb_custom_kwargs.items():
                if hasattr(thumb, key):
                    setattr(thumb, key, val)
