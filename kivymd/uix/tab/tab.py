"""
Components/Tabs
===============

.. seealso::

    `Material Design spec, Tabs <https://m3.material.io/components/tabs/overview>`_

.. rubric:: Tabs organize content across different screens, data sets,
    and other interactions.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-preview.png
    :align: center

- Use tabs to group content into helpful categories
- Two types: primary and secondary
- Tabs can horizontally scroll, so a UI can have as many tabs as needed
- Place tabs next to each other as peers

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-types.png
    :align: center

1. Primary tabs
2. Secondary tabs

Usage primary tabs
------------------

Primary tabs should be used when just one set of tabs are needed.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.tab import (
                MDTabsItem,
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsBadge,
            )

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDTabsPrimary:
                    id: tabs
                    pos_hint: {"center_x": .5, "center_y": .5}

                    MDDivider:
            '''


            class Example(MDApp):
                def on_start(self):
                    for tab_icon, tab_name in {
                        "airplane": "Flights",
                        "treasure-chest": "Trips",
                        "compass-outline": "Explore",
                    }.items():
                        if tab_icon == "treasure-chest":
                            self.root.ids.tabs.add_widget(
                                MDTabsItem(
                                    MDTabsItemIcon(
                                        MDTabsBadge(
                                            text="99",
                                        ),
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                )
                            )
                        else:
                            self.root.ids.tabs.add_widget(
                                MDTabsItem(
                                    MDTabsItemIcon(
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                )
                            )
                        self.root.ids.tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.divider import MDDivider
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                MDTabsItem,
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsBadge,
                MDTabsPrimary,
            )


            class Example(MDApp):
                def on_start(self):
                    for tab_icon, tab_name in {
                        "airplane": "Flights",
                        "treasure-chest": "Trips",
                        "compass-outline": "Explore",
                    }.items():
                        if tab_icon == "treasure-chest":
                            self.root.get_ids().tabs.add_widget(
                                MDTabsItem(
                                    MDTabsItemIcon(
                                        MDTabsBadge(
                                            text="99",
                                        ),
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                )
                            )
                        else:
                            self.root.get_ids().tabs.add_widget(
                                MDTabsItem(
                                    MDTabsItemIcon(
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                )
                            )
                        self.root.get_ids().tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return (
                        MDScreen(
                            MDTabsPrimary(
                                MDDivider(),
                                id="tabs",
                                pos_hint={"center_x": .5, "center_y": .5},
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-usage.png
    :align: center

Anatomy primary tabs
--------------------

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-anatomy.png
    :align: center

Usage secondary tabs
--------------------

Secondary tabs are necessary when a screen requires more than one level of
tabs. These tabs use a simpler style of indicator, but their function is
identical to primary tabs.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.tab import (
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsBadge, MDTabsItemSecondary,
            )

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDTabsSecondary:
                    id: tabs
                    pos_hint: {"center_x": .5, "center_y": .5}

                    MDDivider:
            '''


            class Example(MDApp):
                def on_start(self):
                    for tab_icon, tab_name in {
                        "airplane": "Flights",
                        "treasure-chest": "Trips",
                        "compass-outline": "Explore",
                    }.items():
                        if tab_icon == "treasure-chest":
                            self.root.ids.tabs.add_widget(
                                MDTabsItemSecondary(
                                    MDTabsItemIcon(
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                    MDTabsBadge(
                                        text="5",
                                    ),
                                )
                            )
                        else:
                            self.root.ids.tabs.add_widget(
                                MDTabsItemSecondary(
                                    MDTabsItemIcon(
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                )
                            )
                    self.root.ids.tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.divider import MDDivider
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsBadge,
                MDTabsSecondary,
                MDTabsItemSecondary,
            )


            class Example(MDApp):
                def on_start(self):
                    for tab_icon, tab_name in {
                        "airplane": "Flights",
                        "treasure-chest": "Trips",
                        "compass-outline": "Explore",
                    }.items():
                        if tab_icon == "treasure-chest":
                            self.root.get_ids().tabs.add_widget(
                                MDTabsItemSecondary(
                                    MDTabsItemIcon(
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                    MDTabsBadge(
                                        text="5",
                                    ),
                                )
                            )
                        else:
                            self.root.get_ids().tabs.add_widget(
                                MDTabsItemSecondary(
                                    MDTabsItemIcon(
                                        icon=tab_icon,
                                    ),
                                    MDTabsItemText(
                                        text=tab_name,
                                    ),
                                )
                            )
                    self.root.get_ids().tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return (
                        MDScreen(
                            MDTabsSecondary(
                                MDDivider(),
                                id="tabs",
                                pos_hint={"center_x": .5, "center_y": .5},
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

Anatomy secondary tabs
----------------------

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-secondary-anatomy.png
    :align: center

Related content
---------------

Use tabs to group related content, not sequential content.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.label import MDLabel
            from kivymd.uix.tab import (
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsItem,
            )

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDTabsPrimary:
                    id: tabs
                    pos_hint: {"center_x": .5, "center_y": .5}
                    size_hint_x: .6

                    MDDivider:

                    MDTabsCarousel:
                        id: related_content_container
                        size_hint_y: None
                        height: dp(320)
            '''


            class Example(MDApp):
                def on_start(self):
                    for tab_icon, tab_name in {
                        "airplane": "Flights",
                        "treasure-chest": "Trips",
                        "compass-outline": "Explore",
                    }.items():
                        self.root.ids.tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemIcon(
                                    icon=tab_icon,
                                ),
                                MDTabsItemText(
                                    text=tab_name,
                                ),
                            )
                        )
                        self.root.ids.related_content_container.add_widget(
                            MDLabel(
                                text=tab_name,
                                halign="center",
                            )
                        )
                        self.root.ids.tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.material_resources import dp

            from kivymd.app import MDApp
            from kivymd.uix.divider import MDDivider
            from kivymd.uix.label import MDLabel
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsPrimary,
                MDTabsCarousel,
                MDTabsItem,
            )


            class Example(MDApp):
                def on_start(self):
                    for tab_icon, tab_name in {
                        "airplane": "Flights",
                        "treasure-chest": "Trips",
                        "compass-outline": "Explore",
                    }.items():
                        self.root.get_ids().tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemIcon(
                                    icon=tab_icon,
                                ),
                                MDTabsItemText(
                                    text=tab_name,
                                ),
                            )
                        )
                        self.root.get_ids().related_content_container.add_widget(
                            MDLabel(
                                text=tab_name,
                                halign="center",
                            )
                        )
                        self.root.get_ids().tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return (
                        MDScreen(
                            MDTabsPrimary(
                                MDDivider(),
                                MDTabsCarousel(
                                    id="related_content_container",
                                    size_hint_y=None,
                                    height=dp(320),
                                ),
                                id="tabs",
                                pos_hint={"center_x": .5, "center_y": .5},
                                size_hint_x=0.6,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-related-content.gif
    :align: center

Behaviors
=========

Scrollable tabs
---------------

When a set of tabs cannot fit on screen, use scrollable tabs. Scrollable tabs
can use longer text labels and a larger number of tabs. They are best used for
browsing on touch interfaces.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.tab import MDTabsItemText, MDTabsItem

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDTabsPrimary:
                    id: tabs
                    pos_hint: {"center_x": .5, "center_y": .5}
                    size_hint_x: .6
                    allow_stretch: False
                    label_only: True

                    MDDivider:
            '''


            class Example(MDApp):
                def on_start(self):
                    for tab_name in [
                        "Moscow",
                        "Saint Petersburg",
                        "Novosibirsk",
                        "Yekaterinburg",
                        "Kazan",
                        "Nizhny Novgorod",
                        "Chelyabinsk",
                    ]:
                        self.root.ids.tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemText(
                                    text=tab_name,
                                ),
                            )
                        )
                    self.root.ids.tabs.switch_tab(text="Moscow")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.divider import MDDivider
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                MDTabsItemText,
                MDTabsPrimary,
                MDTabsItem,
            )


            class Example(MDApp):
                def on_start(self):
                    for tab_name in [
                        "Moscow",
                        "Saint Petersburg",
                        "Novosibirsk",
                        "Yekaterinburg",
                        "Kazan",
                        "Nizhny Novgorod",
                        "Chelyabinsk",
                    ]:
                        self.root.get_ids().tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemText(
                                    text=tab_name,
                                ),
                            )
                        )
                    self.root.get_ids().tabs.switch_tab(text="Moscow")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return (
                        MDScreen(
                            MDTabsPrimary(
                                MDDivider(),
                                id="tabs",
                                pos_hint={"center_x": .5, "center_y": .5},
                                size_hint_x=0.6,
                                allow_stretch=False,
                                label_only=True,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-scrollable-behavior.gif
    :align: center

Fixed tabs
==========

Fixed tabs display all tabs in a set simultaneously. They are best for
switching between related content quickly, such as between transportation
methods in a map. To navigate between fixed tabs, tap an individual tab, or
swipe left or right in the content area.

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.tab import MDTabsItemText, MDTabsItem

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDTabsPrimary:
                    id: tabs
                    pos_hint: {"center_x": .5, "center_y": .5}
                    size_hint_x: .6
                    allow_stretch: True
                    label_only: True

                    MDDivider:
            '''


            class Example(MDApp):
                def on_start(self):
                    for tab_name in [
                        "Moscow", "Saint Petersburg", "Novosibirsk"
                    ]:
                        self.root.ids.tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemText(
                                    text=tab_name,
                                ),
                            )
                        )
                    self.root.ids.tabs.switch_tab(text="Moscow")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.divider import MDDivider
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                MDTabsItemText,
                MDTabsPrimary,
                MDTabsItem,
            )


            class Example(MDApp):
                def on_start(self):
                    for tab_name in [
                        "Moscow", "Saint Petersburg", "Novosibirsk"
                    ]:
                        self.root.get_ids().tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemText(
                                    text=tab_name,
                                ),
                            )
                        )
                    self.root.get_ids().tabs.switch_tab(text="Moscow")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return (
                        MDScreen(
                            MDTabsPrimary(
                                MDDivider(),
                                id="tabs",
                                pos_hint={"center_x": .5, "center_y": .5},
                                size_hint_x=0.6,
                                allow_stretch=True,
                                label_only=True,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-fixed-behavior.png
    :align: center

Tap a tab
---------

Navigate to a tab by tapping on it.


.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-tap-a-tab-behavior.gif
    :align: center

Swipe within the content area
-----------------------------

To navigate between tabs, users can swipe left or right within the content
area.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/tab-primary-swipe-within-content-area-behavior.gif
    :align: center

Switching tab
=============

You can switch tabs by icon name, by tab name, and by tab objects:

.. code-block:: python

    instance_tabs.switch_tab(icon="airplane")

.. code-block:: python

    instance_tabs.switch_tab(text="Airplane")

.. code-block:: python

    instance_tabs.switch_tab(
        instance=instance_tabs_item  # MDTabsItem
    )

iOS liquid glass tab bar
========================

.. seealso::

    `Human Interface, Tab bars <https://developer.apple.com/design/human-interface-guidelines/tab-bars>`_

.. rubric:: A tab bar lets people navigate between top-level sections of your
    app.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-components-tab-bar-intro.png
    :align: center

KivyMD for iOS provides horizontal and vertical tab bars:

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-components-tab-bar-provides.png
    :align: center

Anatomy horizontal tab bar
==========================

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-tab-bars-anatomy.png
    :align: center

Example vertical tab bar
--------------------------

.. tabs::

    .. tab:: Imperative Python Style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp


            KV = '''
            <TabBarItem@IOSTabBarItem>
                inactive_color: app.theme_cls.primaryColor
                active_color: "#CD853F"


            <TabBarVertical@IOSTabBarVertical>

                TabBarItem:

                    IOSTabBarItemIcon:
                        icon: "home"

                TabBarItem:

                    IOSTabBarItemIcon:
                        icon: "compass"

                TabBarItem:

                    IOSTabBarItemIcon:
                        icon: "bell"

                TabBarItem:

                    IOSTabBarItemIcon:
                        icon: "account"


            MDScreen:

                FitImage:
                    id: bg
                    source: "bg.png"
                    opacity: 0.3

                IOSTabBarLayout:
                    id: tab_layout
                    orientation: "vertical"
                    pos_hint: {"center_x": 0.5, "center_y": 0.5}
                    size_hint: (None, None)

                    TabBarVertical:
                        id: tab_bar
                        target_background: bg
                        blur_amount: 20

                    IOSTabBarButton:
                        size: (tab_bar.width, tab_bar.width)
                        border_radius: [tab_bar.width / 2] * 4
                        target_background: bg
                        on_release: print("Search pressed")

                        IOSIconButton:
                            icon: "magnify"
            '''


            class MainApp(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            if __name__ == "__main__":
                MainApp().run()

    .. tab:: Declarative Python Style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.button import IOSIconButton
            from kivymd.uix.fitimage import FitImage
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                IOSTabBarButton,
                IOSTabBarItem,
                IOSTabBarItemIcon,
                IOSTabBarItemText,
                IOSTabBarLayout,
                IOSTabBarVertical,
            )


            class TabBarVertical(IOSTabBarVertical):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    items_data = [
                        "home",
                        "compass",
                        "bell",
                        "account",
                    ]

                    self.widgets = [
                        IOSTabBarItem(
                            IOSTabBarItemIcon(
                                icon=icon
                            ),
                            inactive_color=self.theme_cls.primaryColor,
                            active_color="#CD853F",
                        ) for icon in items_data
                    ]


            class HomeScreen(MDScreen):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    image = FitImage(
                        source="bg.png",
                        opacity=0.3,
                    )

                    self.tab_bar = TabBarVertical(
                        target_background=image,
                        blur_amount=20,
                    )
                    search_btn = IOSTabBarButton(
                        IOSIconButton(
                            icon="magnify"
                        ),
                        size=(self.tab_bar.width, self.tab_bar.width),
                        border_radius=[self.tab_bar.width / 2] * 4,
                        on_release=lambda btn: print("Search pressed!"),
                    )

                    self.widgets = [
                        image,
                        IOSTabBarLayout(
                            self.tab_bar,
                            search_btn,
                            orientation="vertical",
                            pos_hint={"center_x": 0.5, "center_y": 0.5},
                        )
                    ]


            class MainApp(MDApp):
                def build(self):
                    self.theme_cls.theme_style = "Dark"
                    self.theme_cls.primary_palette = "Olive"

                    return HomeScreen()


            if __name__ == "__main__":
                MainApp().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-components-tab-example-vertical.png
    :align: center

.. note::
    In vertical mode, the text for Tab Bar elements is ignored.

    .. python::

        items_data = [
            ("home", "Home"),
            ("compass", "View"),
            ("bell", "Message"),
            ("account", "Account"),
        ]

        self.widgets = [
            IOSTabBarItem(
                IOSTabBarItemIcon(
                    icon=icon
                ),
                IOSTabBarItemText(
                    text=text
                ),
                inactive_color=self.theme_cls.primaryColor,
                active_color="#CD853F",
            ) for icon, text in items_data
        ]

    Only the element icon will be added.

Example horizontal tab bar
--------------------------

.. tabs::

    .. tab:: Imperative Python Style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.button import IOSIconButton
            from kivymd.uix.fitimage import FitImage
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                IOSTabBarButton,
                IOSTabBarHorizontal,
                IOSTabBarItem,
                IOSTabBarItemIcon,
                IOSTabBarItemText,
                IOSTabBarLayout,
            )


            class TabBarHorizontal(IOSTabBarHorizontal):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    items_data = [
                        ("home", "Home"),
                        ("compass", "View"),
                        ("bell", "Message"),
                        ("account", "Account"),
                    ]

                    for icon, text in items_data:
                        item = IOSTabBarItem(
                            IOSTabBarItemIcon(
                                icon=icon
                            ),
                            IOSTabBarItemText(
                                text=text
                            ),
                            inactive_color=self.theme_cls.primaryColor,
                            active_color="#CD853F",
                        )
                        self.add_widget(item)


            class HomeScreen(MDScreen):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    image = FitImage(
                        source="bg.png",
                        opacity=0.3,
                    )
                    self.add_widget(image)

                    self.tab_bar = TabBarHorizontal(
                        target_background=image,
                        blur_amount=20,
                    )

                    search_btn = IOSTabBarButton(
                        IOSIconButton(
                            icon="magnify"
                        ),
                        size=(self.tab_bar.height, self.tab_bar.height),
                        border_radius=[self.tab_bar.height / 2] * 4,
                        target_background=image,
                        on_release=lambda btn: print("Search pressed!"),
                    )

                    self.tab_layout = IOSTabBarLayout(
                        orientation="horizontal",
                        pos_hint={"center_x": 0.5, "center_y": 0.5},
                        size_hint=(None, None),
                    )

                    self.tab_layout.add_widget(self.tab_bar)
                    self.tab_layout.add_widget(search_btn)
                    self.add_widget(self.tab_layout)


            class MainApp(MDApp):
                def build(self):
                    self.theme_cls.theme_style = "Dark"
                    self.theme_cls.primary_palette = "Olive"
                    return HomeScreen()


            if __name__ == "__main__":
                MainApp().run()

    .. tab:: Declarative Python Style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.button import IOSIconButton
            from kivymd.uix.fitimage import FitImage
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                IOSTabBarButton,
                IOSTabBarItem,
                IOSTabBarItemIcon,
                IOSTabBarItemText,
                IOSTabBarLayout,
                IOSTabBarHorizontal,
            )


            class TabBarHorizontal(IOSTabBarHorizontal):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    items_data = [
                        ("home", "Home"),
                        ("compass", "View"),
                        ("bell", "Message"),
                        ("account", "Account"),
                    ]

                    self.widgets = [
                        IOSTabBarItem(
                            IOSTabBarItemIcon(
                                icon=icon
                            ),
                            IOSTabBarItemText(
                                text=text
                            ),
                            inactive_color=self.theme_cls.primaryColor,
                            active_color="#CD853F",
                        ) for icon, text in items_data
                    ]


            class HomeScreen(MDScreen):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    image = FitImage(
                        source="bg.png",
                        opacity=0.3,
                    )

                    self.tab_bar = TabBarHorizontal(
                        target_background=image,
                        blur_amount=20,
                    )
                    search_btn = IOSTabBarButton(
                        IOSIconButton(
                            icon="magnify"
                        ),
                        size=(self.tab_bar.height, self.tab_bar.height),
                        border_radius=[self.tab_bar.height / 2] * 4,
                        on_release=lambda btn: print("Search pressed!"),
                    )

                    self.widgets = [
                        image,
                        IOSTabBarLayout(
                            self.tab_bar,
                            search_btn,
                            orientation="horizontal",
                            pos_hint={"center_x": 0.5, "center_y": 0.5},
                        )
                    ]


            class MainApp(MDApp):
                def build(self):
                    self.theme_cls.theme_style = "Dark"
                    self.theme_cls.primary_palette = "Olive"
                    return HomeScreen()


            if __name__ == "__main__":
                MainApp().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/ios-components-tab-example-horizontal.png
    :align: center

Example of a shared tab bar with multiple screens
-------------------------------------------------

.. tabs::

    .. tab:: Imperative Python Style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp

            KV = '''
            <TabBarItem@IOSTabBarItem>
                inactive_color: app.theme_cls.primaryColor
                active_color: "#CD853F"


            <TabBarHorizontal@IOSTabBarHorizontal>

                TabBarItem:
                    padding: [dp(12), dp(6), 0, dp(8)]
                    pos_hint: {"center_x": .5}

                    IOSTabBarItemText:
                        text: "Screen 1"

                TabBarItem:
                    padding: [dp(12), dp(6), 0, dp(8)]

                    IOSTabBarItemText:
                        text: "Screen 2"


            MDScreen:

                MDScreenManager:
                    id: manager

                    MDScreen:
                        name: "screen_2"

                        FitImage:
                            id: bg_2
                            source: "https://picsum.photos/800/600?random=2"
                            opacity: 0.3

                        Label:
                            text: "SCREEN 2"

                    MDScreen:
                        name: "screen_1"

                        FitImage:
                            id: bg_1
                            source: "https://picsum.photos/800/600?random=1"
                            opacity: 0.3

                        Label:
                            text: "SCREEN 1"

                IOSTabBarLayout:
                    id: tab_layout
                    orientation: "horizontal"
                    pos_hint: {"center_x": 0.5, "center_y": 0.1}
                    size_hint: (None, None)

                    TabBarHorizontal:
                        id: tab_bar
                        target_background: bg_2 if manager.current == "screen_2" else bg_1
                        height: dp(40)
                        blur_amount: 20
                        on_tab_switch:
                            manager.current = ( \
                                "screen_2" \
                                if manager.current == "screen_1" \
                                else "screen_1" \
                            )
            '''


            class MainApp(MDApp):
                def build(self):
                    return Builder.load_string(KV)


            if __name__ == "__main__":
                MainApp().run()

    .. tab:: Declarative Python Style

        .. code-block:: python

            from kivy.metrics import dp

            from kivymd.app import MDApp
            from kivymd.theming import ThemableBehavior
            from kivymd.uix.fitimage import FitImage
            from kivymd.uix.label import MDLabel
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.screenmanager import MDScreenManager
            from kivymd.uix.tab import (
                IOSTabBarItem,
                IOSTabBarItemText,
                IOSTabBarLayout,
                IOSTabBarHorizontal,
            )


            class TabBarItem(IOSTabBarItem, ThemableBehavior):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)
                    self.inactive_color = self.theme_cls.primaryColor
                    self.active_color = "#CD853F"


            class TabBarHorizontal(IOSTabBarHorizontal):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    item_1 = TabBarItem(
                        IOSTabBarItemText(text="Screen 1"),
                        padding=[dp(12), dp(6), 0, dp(8)],
                        pos_hint={"center_x": .5},
                    )
                    item_1.padding = [dp(12), dp(6), 0, dp(8)]

                    item_2 = TabBarItem(
                        IOSTabBarItemText(text="Screen 2"),
                        padding=[dp(12), dp(6), 0, dp(8)],
                    )
                    item_2.padding = [dp(12), dp(6), 0, dp(8)]

                    self.widgets = [
                        item_1, item_2
                    ]


            class Screen2(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.bg_image = FitImage(
                        source="https://picsum.photos/800/600?random=2",
                        opacity=0.3,
                    )

                    self.widgets = [
                        self.bg_image,
                        MDLabel(text="SCREEN 2", halign="center"),
                    ]


            class Screen1(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.bg_image = FitImage(
                        source="https://picsum.photos/800/600?random=1",
                        opacity=0.3,
                    )

                    self.widgets = [
                        self.bg_image,
                        MDLabel(text="SCREEN 1", halign="center"),
                    ]


            class MainScreen(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.screen_2 = Screen2(name="screen_2")
                    self.screen_1 = Screen1(name="screen_1")

                    self.manager = MDScreenManager()
                    self.manager.widgets = [
                        self.screen_2,
                        self.screen_1,
                    ]
                    self.manager.current = "screen_2"

                    self.tab_bar = TabBarHorizontal(
                        target_background=self.screen_2.bg_image,
                        blur_amount=20,
                        height=dp(40),
                    )

                    self.tab_bar.bind(
                        on_tab_switch=self._on_tab_switch,
                    )

                    self.tab_layout = IOSTabBarLayout(
                        self.tab_bar,
                        orientation="horizontal",
                        pos_hint={
                            "center_x": 0.5,
                            "center_y": 0.1,
                        },
                        size_hint=(None, None),
                        size=(dp(260), dp(40)),
                    )

                    self.manager.bind(
                        current=self._update_tab_background,
                    )

                    self.widgets = [
                        self.manager,
                        self.tab_layout,
                    ]

                def _on_tab_switch(self, *args):
                    self.manager.current = (
                        "screen_2"
                        if self.manager.current == "screen_1"
                        else "screen_1"
                    )

                def _update_tab_background(self, manager, current):
                    self.tab_bar.target_background = (
                        self.screen_2.bg_image
                        if current == "screen_2"
                        else self.screen_1.bg_image
                    )


            class MainApp(MDApp):
                def build(self):
                    return MainScreen()


            if __name__ == "__main__":
                MainApp().run()

Example tab bar event
---------------------

.. code-block:: python

    def on_ios_tab_switch(
        self,
        tab_bar: Union[IOSTabBarVertical, IOSTabBarHorizontal],
        tab_item: IOSTabBarItem,
        item_index: int,
    ):
        ...

    IOSTabBarVertical(
        on_tab_switch=lambda *args: self.on_ios_tab_switch(*args)
    )

API break
=========

1.2.0 version
-------------

.. code-block:: python

    from kivy.lang import Builder

    from kivymd.app import MDApp
    from kivymd.uix.floatlayout import MDFloatLayout
    from kivymd.uix.tab import MDTabsBase
    from kivymd.icon_definitions import md_icons

    KV = '''
    MDBoxLayout:

        MDTabs:
            id: tabs
            on_ref_press: app.on_ref_press(*args)


    <Tab>

        MDIconButton:
            id: icon
            icon: app.icons[0]
            icon_size: "48sp"
            pos_hint: {"center_x": .5, "center_y": .5}
    '''


    class Tab(MDFloatLayout, MDTabsBase):
        '''Class implementing content for a tab.'''


    class Example(MDApp):
        icons = list(md_icons.keys())[15:30]

        def build(self):
            return Builder.load_string(KV)

        def on_start(self):
            for name_tab in self.icons:
                self.root.ids.tabs.add_widget(
                    Tab(title=name_tab, icon=name_tab)
                )


    Example().run()

2.0.0 version
-------------

.. tabs::

    .. tab:: Declarative KV style

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.icon_definitions import md_icons
            from kivymd.uix.label import MDIcon
            from kivymd.uix.tab import MDTabsItem, MDTabsItemIcon
            from kivymd.uix.tab.tab import MDTabsItemText

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDTabsPrimary:
                    id: tabs
                    allow_stretch: False
                    pos_hint: {"center_x": .5, "center_y": .5}

                    MDDivider:

                    MDTabsCarousel:
                        id: related_content
                        size_hint_y: None
                        height: root.height - tabs.ids.tab_scroll.height
            '''


            class Example(MDApp):
                def on_start(self):
                    for name_tab in list(md_icons.keys())[15:30]:
                        self.root.ids.tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemIcon(
                                    icon=name_tab,
                                ),
                                MDTabsItemText(
                                    text=name_tab,
                                ),
                            )
                        )
                        self.root.ids.related_content.add_widget(
                            MDIcon(
                                icon=name_tab,
                                pos_hint={"center_x": 0.5, "center_y": 0.5},
                            )
                        )
                        self.root.ids.tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative Python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.icon_definitions import md_icons
            from kivymd.uix.divider import MDDivider
            from kivymd.uix.label import MDIcon
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.tab import (
                MDTabsItemIcon,
                MDTabsItemText,
                MDTabsPrimary,
                MDTabsCarousel,
                MDTabsItem,
            )


            class Example(MDApp):
                def on_start(self):
                    tabs = self.root.get_ids().tabs
                    related_content = self.root.get_ids().related_content
                    related_content.height = (
                        self.root.height - tabs.ids.tab_scroll.height
                    )

                    for name_tab in list(md_icons.keys())[15:30]:
                        tabs.add_widget(
                            MDTabsItem(
                                MDTabsItemIcon(
                                    icon=name_tab,
                                ),
                                MDTabsItemText(
                                    text=name_tab,
                                ),
                            )
                        )
                        related_content.add_widget(
                            MDIcon(
                                icon=name_tab,
                                pos_hint={"center_x": 0.5, "center_y": 0.5},
                            )
                        )
                        tabs.switch_tab(icon="airplane")

                def build(self):
                    self.theme_cls.primary_palette = "Olive"
                    return MDScreen(
                        MDTabsPrimary(
                            MDDivider(),
                            MDTabsCarousel(
                                id="related_content",
                                size_hint_y=None,
                            ),
                            id="tabs",
                            pos_hint={"center_x": 0.5, "center_y": 0.5},
                            allow_stretch=False,
                        ),
                        md_bg_color=self.theme_cls.backgroundColor,
                    )


            Example().run()
"""

from __future__ import annotations

__all__ = (
    # MD.
    "MDTabsPrimary",
    "MDTabsSecondary",
    "MDTabsItem",
    "MDTabsItemSecondary",
    "MDTabsItemIcon",
    "MDTabsItemText",
    "MDTabsCarousel",
    "MDTabsBadge",
    # IOS.
    "IOSTabBarButton",
    "IOSTabBarLayout",
    "IOSTabBarItem",
    "IOSTabBarItemIcon",
    "IOSTabBarItemText",
    "IOSTabBarIndicator",
    "IOSTabBarHorizontal",
    "IOSTabBarVertical",
)

import os

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.graphics import PopMatrix, PushMatrix
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (
    AliasProperty,
    BooleanProperty,
    ColorProperty,
    NumericProperty,
    ObjectProperty,
    StringProperty,
    VariableListProperty,
)
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.carousel import Carousel
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.utils import boundary

from kivymd import uix_path
from kivymd.theming import ThemableBehavior
from kivymd.uix.badge import MDBadge
from kivymd.uix.behaviors import (
    BackgroundColorBehavior,
    DeclarativeBehavior,
    IOSButtonBehavior,
    IOSGlassBehavior,
    RectangularRippleBehavior,
)
from kivymd.uix.behaviors.state_layer_behavior import StateLayerBehavior
from kivymd.uix.button import IOSButton, IOSButtonText, IOSIconButton
from kivymd.uix.label import MDIcon, MDLabel

with open(os.path.join(uix_path, "tab", "tab.kv"), encoding="utf-8") as kv_file:
    Builder.load_string(kv_file.read())


###############################################################################
#
#                               COMMON CLASSES
#
###############################################################################


class MDTabsBadge(MDBadge):
    """
    Implements an badge for secondary tabs.

    .. versionadded:: 2.0.0

    For more information, see in the
    :class:`~kivymd.uix.badge.badge.MDBadge` class documentation.
    """


class MDTabsCarousel(DeclarativeBehavior, Carousel):
    """
    Implements a carousel for user-generated content.

    For more information, see in the
    :class:`~kivy.uix.carousel.Carousel` class documentation.
    """

    lock_swiping = BooleanProperty(False)
    """
    If True - disable switching tabs by swipe.

    :attr:`lock_swiping` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    _tabs = ObjectProperty()  # MDTabsPrimary/MDTabsSecondary object

    def on_touch_move(self, touch) -> str | bool | None:
        if self.lock_swiping:  # lock a swiping
            return
        if not self.touch_mode_change:
            if self.ignore_perpendicular_swipes and self.direction in (
                "top",
                "bottom",
            ):
                if abs(touch.oy - touch.y) < self.scroll_distance:
                    if abs(touch.ox - touch.x) > self.scroll_distance:
                        self._change_touch_mode()
                        self.touch_mode_change = True
            elif self.ignore_perpendicular_swipes and self.direction in (
                "right",
                "left",
            ):
                if abs(touch.ox - touch.x) < self.scroll_distance:
                    if abs(touch.oy - touch.y) > self.scroll_distance:
                        self._change_touch_mode()
                        self.touch_mode_change = True

        if self._get_uid("cavoid") in touch.ud:
            return
        if self._touch is not touch:
            super().on_touch_move(touch)

            return self._get_uid() in touch.ud
        if touch.grab_current is not self:
            return True

        ud = touch.ud[self._get_uid()]
        direction = self.direction[0]

        if ud["mode"] == "unknown":
            if direction in "rl":
                distance = abs(touch.ox - touch.x)
            else:
                distance = abs(touch.oy - touch.y)
            if distance > self.scroll_distance:
                ev = self._change_touch_mode_ev

                if ev is not None:
                    ev.cancel()

                ud["mode"] = "scroll"
        else:
            if direction in "rl":
                self._offset += touch.dx
            if direction in "tb":
                self._offset += touch.dy

        return True

    def add_widget(self, widget, *args, **kwargs):
        super().add_widget(widget, *args, **kwargs)

        if hasattr(self, "_tabs") and self._tabs:
            index = len(self.slides) - 1
            tabs_items = self._tabs.ids.container.children[::-1]

            if index < len(tabs_items):
                tab_item = tabs_items[index]
                tab_item._tab_content = widget
                widget.tab_item = tab_item


class MDTabsScrollView(BackgroundColorBehavior, ScrollView):
    """
    Implements a scrollable list of tabs.
    This class hacked version to fix scroll_x manual setting.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~kivy.uix.scrollview.ScrollView`
    classes documentation.
    """

    def goto(self, scroll_x: float | None, scroll_y: float | None) -> None:
        """Update event value along with scroll_*."""

        def _update(e, x):
            if e:
                e.value = (e.max + e.min) * x

        if not (scroll_x is None):
            self.scroll_x = scroll_x
            _update(self.effect_x, scroll_x)

        if not (scroll_y is None):
            self.scroll_y = scroll_y
            _update(self.effect_y, scroll_y)


class MDTabsItemText(MDLabel):
    """
    Implements an label for the :class:`~MDTabsItem` class.

    For more information, see in the
    :class:`~kivymd.uix.label.label.MDLabel` class documentation.

    .. versionadded:: 2.0.0
    """

    _active = BooleanProperty(False)


class MDTabsItemIcon(MDIcon):
    """
    Implements an icon for the :class:`~MDTabsItem` class.

    For more information, see in the
    :class:`~kivymd.uix.label.label.MDIcon` class documentation.

    .. versionadded:: 2.0.0
    """


class MDTabsItemBase(
    DeclarativeBehavior,
    BackgroundColorBehavior,
    RectangularRippleBehavior,
    ButtonBehavior,
    ThemableBehavior,
    StateLayerBehavior,
):
    """
    Implements a base item with an icon and text.

    .. versionadded:: 2.0.0

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~kivymd.uix.behaviors.behaviors.ripple_behavior.RectangularRippleBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivymd.theming.ThemableBehavior`
    classes documentation.
    """

    active = BooleanProperty(False)
    """
    Is the tab active.

    :attr:`active` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    _tabs = ObjectProperty()  # MDTabsPrimary/MDTabsSecondary object
    _tab_content = ObjectProperty()  # Carousel slide (related content) object

    def on_release(self, *args) -> None:
        """
        Fired when the button is released
        (i.e. the touch/click that pressed the button goes away).
        """

        if self._tab_content:
            self._tabs._tabs_carousel.load_slide(self._tab_content)

        self._tabs.update_indicator(instance=self)
        self._tabs.dispatch("on_tab_switch", self, self._tab_content)
        self._tabs._current_tab = self
        self._tabs._current_related_content = self._tab_content


class MDTabsItem(MDTabsItemBase, BoxLayout):
    """
    Implements a item with an icon and text for :class:`~MDTabsPrimary` class.

    .. versionadded:: 2.0.0

    For more information, see in the
    :class:`~MDTabsItemBase` and
    :class:`~kivy.uix.boxlayout.BoxLayout`
    classes documentation.
    """

    def add_widget(self, widget, *args, **kwargs):
        if isinstance(widget, (MDTabsItemText, MDTabsItemIcon)):
            if len(self.children) <= 1:
                Clock.schedule_once(lambda x: self._set_width(widget))

    def _set_width(self, widget):
        def set_width(*args):
            self.width = widget.texture_size[0] + widget.padding[0] + 2

        if not self._tabs.allow_stretch and isinstance(widget, MDTabsItemText):
            Clock.schedule_once(set_width)

        super().add_widget(widget)


###############################################################################
#
#                               PRIMARY CLASSES
#
###############################################################################


class MDTabsPrimary(DeclarativeBehavior, ThemableBehavior, BoxLayout):
    """
    Tabs primary class.

    .. versionchanged:: 2.0.0

        Rename from `MDTabs` to `MDTabsPrimary` class.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivy.uix.boxlayout.BoxLayout`
    classes documentation.

    :Events:
        `on_tab_switch`
            Fired when switching tabs.
    """

    md_bg_color = ColorProperty(None)
    """
    The background color of the widget.

    :attr:`md_bg_color` is an :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    label_only = BooleanProperty(False)
    """
    Tabs with a label only or with an icon and a label.

    .. versionadded:: 2.0.0

    :attr:`label_only` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    allow_stretch = BooleanProperty(True)
    """
    Whether to stretch tabs to the width of the panel.

    :attr:`allow_stretch` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `True`.
    """

    lock_swiping = BooleanProperty(False)
    """
    If True - disable switching tabs by swipe.

    :attr:`lock_swiping` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    anim_duration = NumericProperty(0.2)
    """
    Duration of the slide animation.

    :attr:`anim_duration` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.2`.
    """

    indicator_anim = BooleanProperty(True)
    """
    Tab indicator animation. If you want use animation set it to ``True``.

    .. versionchanged:: 2.0.0

        Rename from `tab_indicator_anim` to `indicator_anim` attribute.

    :attr:`indicator_anim` is an :class:`~kivy.properties.BooleanProperty`
    and defaults to `True`.
    """

    indicator_radius = VariableListProperty([dp(2), dp(2), 0, 0], lenght=4)
    """
    Radius of the tab indicator.

    .. versionadded:: 2.0.0

    :attr:`indicator_radius` is an :class:`~kivy.properties.VariableListProperty`
    and defaults to `[dp(2), dp(2), 0, 0]`.
    """

    indicator_height = NumericProperty("4dp")
    """
    Height of the tab indicator.

    .. versionchanged:: 2.0.0

        Rename from `tab_indicator_height` to `indicator_height` attribute.

    :attr:`indicator_height` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `'4dp'`.
    """

    indicator_duration = NumericProperty(0.5)
    """
    The duration of the animation of the indicator movement when switching
    tabs.

    .. versionadded:: 2.0.0

    :attr:`indicator_duration` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.5`.
    """

    indicator_transition = StringProperty("out_expo")
    """
    The transition name of animation of the indicator movement when switching
    tabs.

    .. versionadded:: 2.0.0

    :attr:`indicator_transition` is an :class:`~kivy.properties.StringProperty`
    and defaults to `'out_expo'.
    """

    def get_last_scroll_x(self):
        return self.ids.tab_scroll.scroll_x

    last_scroll_x = AliasProperty(
        get_last_scroll_x, bind=("target",), cache=True
    )
    """
    Is the carousel reference of the next tab/slide.
    When you go from `'Tab A'` to `'Tab B'`, `'Tab B'` will be the
    target tab/slide of the carousel.

    :attr:`last_scroll_x` is an :class:`~kivy.properties.AliasProperty`.
    """

    target = ObjectProperty(None, allownone=True)
    """
    It is the carousel reference of the next tab / slide.
    When you go from `'Tab A'` to `'Tab B'`, `'Tab B'` will be the
    target tab / slide of the carousel.

    :attr:`target` is an :class:`~kivy.properties.ObjectProperty`
    and default to `None`.
    """

    def get_rect_instruction(self):
        canvas_instructions = self.ids.container.canvas.before.get_group(
            "md-tabs-rounded-rectangle"
        )
        return canvas_instructions[0]

    indicator = AliasProperty(get_rect_instruction, cache=True)
    """
    It is the :class:`~kivy.graphics.vertex_instructions.SmoothRoundedRectangle`
    instruction reference of the tab indicator.

    :attr:`indicator` is an :class:`~kivy.properties.AliasProperty`.
    """

    _tabs_carousel = ObjectProperty()  # MDTabsCarousel object
    _current_tab = None  # MDTabsItem object
    _current_related_content = None  # Carousel slide (related content) object
    _do_releasing = True

    __events__ = ("on_tab_switch", "on_slide_progress")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        Clock.schedule_once(self._check_panel_height)

    def add_widget(self, widget, *args, **kwargs):
        if isinstance(widget, MDTabsCarousel):
            self._tabs_carousel = widget
            widget._tabs = self
            widget.bind(
                _offset=self.android_animation, index=self.on_carousel_index
            )

            return super().add_widget(widget)
        elif isinstance(widget, MDTabsItem) or (
            isinstance(self, MDTabsSecondary)
            and isinstance(widget, MDTabsItemSecondary)
        ):
            widget._tabs = self
            widget.bind(on_release=self.set_active_item)
            self.ids.container.add_widget(widget)
            Clock.schedule_once(lambda x: self.recalculate_tab_widths(), 0)
        else:
            return super().add_widget(widget)

    def do_autoscroll_tabs(self, instance: MDTabsItem, value: float) -> None:
        """
        Automatically scrolls the list of tabs when swiping the carousel
        slide (related content).

        .. versionchanged:: 2.0.0

            Rename from `tab_bar_autoscroll` to `do_autoscroll_tabs` method.
        """

        bound_left = self.center_x - self.x
        bound_right = self.ids.container.width - bound_left
        dt = instance.center_x - bound_left
        sx, sy = self.ids.tab_scroll.convert_distance_to_scroll(dt, 0)
        lsx = self.last_scroll_x  # ast scroll x of the tab bar
        scroll_is_late = lsx < sx  # determine scroll direction
        dst = abs(lsx - sx) * value  # distance to run)

        if not dst:
            return
        if scroll_is_late and instance.center_x > bound_left:
            x = lsx + dst
        elif not scroll_is_late and instance.center_x < bound_right:
            x = lsx - dst
        else:
            return

        x = boundary(x, 0.0, 1.0)
        self.ids.tab_scroll.goto(x, None)

    def android_animation(
        self, instance: MDTabsCarousel, offset: float
    ) -> None:
        """Fired when swiping a carousel slide (related content)."""

        self.dispatch("on_slide_progress", instance, offset)

        # Try to reproduce the android animation effect.
        if offset != 0 and abs(offset) < instance.width:
            forward = offset < 0
            offset = abs(offset)
            step = offset / float(instance.width)

            skip_slide = (
                instance.slides[instance._skip_slide]
                if instance._skip_slide is not None
                else None
            )
            next_slide = (
                instance.next_slide if forward else instance.previous_slide
            )
            self.target = skip_slide if skip_slide else next_slide

            if not self.target:
                return

            a = instance.current_slide.tab_item
            b = self.target.tab_item
            self.do_autoscroll_tabs(b, step)
            item_text_object = self._get_tab_item_text_icon_object()

            if item_text_object:
                if self.__class__.__name__ == "MDTabsSecondary":
                    tab_text_width = a.width
                else:
                    tab_text_width = item_text_object.texture_size[0]

                if self.indicator_anim is False:
                    return

                gap_x = abs(a.x - b.x)

                if forward:
                    x_step = (
                        a.x
                        + (a.width / 2 - tab_text_width / 2)
                        + dp(4)
                        + (gap_x * step)
                    )
                else:
                    x_step = (
                        a.x
                        + (a.width / 2 - tab_text_width / 2)
                        + dp(4)
                        - gap_x * step
                    )

                w_step = tab_text_width - (
                    dp(8) if self.__class__.__name__ == "MDTabsPrimary" else 0
                )
                self.update_indicator(x_step, w_step)

    def update_indicator(
        self, x: float = 0.0, w: float = 0.0, instance: MDTabsItem = None
    ) -> None:
        """Update position and size of the indicator."""

        def update_indicator(*args):
            indicator_pos = (0, 0)
            indicator_size = (0, 0)

            if self.__class__.__name__ == "MDTabsPrimary":
                item_text_object = self._get_tab_item_text_icon_object()

                if item_text_object:
                    tab_text_width = item_text_object.texture_size[0]
                    indicator_pos = (
                        instance.x
                        + (instance.width / 2 - tab_text_width / 2)
                        + dp(4),
                        (
                            self.indicator.pos[1]
                            if not self._tabs_carousel
                            else self._tabs_carousel.height
                        ),
                    )
                    indicator_size = (
                        tab_text_width - dp(8),
                        self.indicator_height,
                    )
            elif self.__class__.__name__ == "MDTabsSecondary":
                indicator_pos = (instance.x, self.indicator.pos[1])
                indicator_size = (instance.width, self.indicator_height)

            Animation(
                pos=indicator_pos,
                size=indicator_size,
                d=0 if not self.indicator_anim else self.indicator_duration,
                t=self.indicator_transition,
            ).start(self.indicator)

        if not instance:
            self.indicator.pos = (x, self.indicator.pos[1])
            self.indicator.size = (w, self.indicator_height)
        else:
            Clock.schedule_once(update_indicator)

    def switch_tab(
        self, instance: MDTabsItem = None, text: str = "", icon: str = ""
    ) -> None:
        """Switches tabs by tab object/tab text/tab icon name."""

        Clock.schedule_once(
            lambda x: self._switch_tab(instance, text, icon), 0.8
        )

    def set_active_item(self, item: MDTabsItem) -> None:
        """Sets the active tab item."""

        for widget in self.ids.container.children:
            if item is widget:
                # Trying to switch an already active tab.
                if widget.active and item.active:
                    break

                widget.active = not widget.active

                for widget_item in item.children:
                    if isinstance(widget_item, MDTabsItemText):
                        widget_item._active = widget.active
                        Animation(
                            text_color=(
                                self.theme_cls.primaryColor
                                if widget.active
                                else self.theme_cls.onSurfaceVariantColor
                            ),
                            d=0.2,
                        ).start(widget_item)
                    if isinstance(widget_item, MDTabsItemIcon):
                        widget_item._active = widget.active
                        Animation(
                            icon_color=(
                                self.theme_cls.primaryColor
                                if widget.active
                                else self.theme_cls.onSurfaceVariantColor
                            ),
                            d=0.2,
                        ).start(widget_item)
            else:
                widget.active = False
                for widget_item in widget.children:
                    widget_item._active = widget.active
                    if isinstance(widget_item, MDTabsItemText):
                        Animation(
                            text_color=self.theme_cls.onSurfaceVariantColor,
                            d=0.2,
                        ).start(widget_item)
                    if isinstance(widget_item, MDTabsItemIcon):
                        Animation(
                            icon_color=self.theme_cls.onSurfaceVariantColor,
                            d=0.2,
                        ).start(widget_item)

    def get_tabs_list(self) -> list:
        """
        Returns a list of :class:`~MDTabsItem` objects.

        .. versionchanged:: 2.0.0

            Rename from `get_tab_list` to `get_tabs_list` method.
        """

        return self.ids.container.children

    def get_slides_list(self) -> list:
        """
        Returns a list of user tab objects.

        .. versionchanged:: 2.0.0

            Rename from `get_slides` to `get_slides_list` method.
        """

        if self._tabs_carousel:
            return self._tabs_carousel.slides

    def get_current_tab(self) -> MDTabsItem:
        """
        Returns current tab object.

        .. versionadded:: 1.0.0
        """

        return self._current_tab

    def get_current_related_content(self) -> Widget:
        """
        Returns the carousel slide object (related content).

        .. versionadded:: 2.0.0
        """

        return self._current_related_content

    def on_tab_switch(self, *args) -> None:
        """This event is launched every time the current tab is changed."""

    def on_slide_progress(self, *args) -> None:
        """
        This event is deployed every available frame while the tab is
        scrolling.
        """

    def on_carousel_index(self, instance: MDTabsCarousel, value: int) -> None:
        """
        Fired when the Tab index have changed.
        This event is deployed by the builtin carousel of the class.
        """

        # When the index of the carousel change, update tab indicator,
        # select the current tab and reset threshold data.
        if instance.current_slide and hasattr(
            instance.current_slide, "tab_item"
        ):
            Clock.schedule_once(
                lambda x: instance.current_slide.tab_item.dispatch("on_release")
            )

    def on_size(self, instance, size) -> None:
        """Fired when the application screen size changes."""

        width, height = size
        number_tabs = len(self.ids.container.children)

        if self.allow_stretch:
            for tab in self.ids.container.children:
                tab.width = width / number_tabs

        if self._tabs_carousel:
            Clock.schedule_once(
                lambda x: self._tabs_carousel.current_slide.tab_item.dispatch(
                    "on_release"
                )
            )

    def recalculate_tab_widths(self) -> None:
        """
        Recalculates and updates the width of each tab in the tab bar.

        This method ensures that all tabs are evenly distributed across the
        available horizontal space when `allow_stretch` is enabled. It is
        automatically called after a new tab is added.

        If no tabs are present, the method exits without making changes.
        """

        number_tabs = len(self.ids.container.children)

        if number_tabs == 0:
            return

        width = self.width

        if self.allow_stretch:
            for tab in self.ids.container.children:
                tab.width = width / number_tabs

    def _switch_tab(
        self, instance: MDTabsItem = None, text: str = "", icon: str = ""
    ):
        def get_match(widget_to_compare, widget_to_compare_with, value, attr):
            if isinstance(widget_to_compare, widget_to_compare_with):
                if getattr(widget_to_compare, attr) == value:
                    return True

        def switch_by(by_attr, attr):
            for tab_item in self.ids.container.children:
                for child in tab_item.children:
                    if isinstance(child, MDTabsItemSecondaryContainer):
                        for w in child.children:
                            if get_match(
                                w,
                                (
                                    MDTabsItemText
                                    if by_attr == "text"
                                    else MDTabsItemIcon
                                ),
                                attr,
                                by_attr,
                            ):
                                tab_item.dispatch("on_release")
                                break
                    else:
                        if get_match(
                            child,
                            (
                                MDTabsItemText
                                if by_attr == "text"
                                else MDTabsItemIcon
                            ),
                            attr,
                            by_attr,
                        ):
                            tab_item.dispatch("on_release")
                            break

        if instance and isinstance(instance, MDTabsItem):
            instance.dispatch("on_release")
        elif text:
            switch_by("text", text)
        elif icon:
            switch_by("icon", icon)

    def _get_tab_item_text_icon_object(
        self, get_type="text"
    ) -> MDTabsItemText | MDTabsItemIcon | None:
        item_text_object = None

        for tab_item in self.ids.container.children:
            if tab_item.active:
                for child in tab_item.children:
                    if isinstance(child, MDTabsItemSecondaryContainer):
                        for w in child.children:
                            if isinstance(
                                w,
                                (
                                    MDTabsItemText
                                    if get_type == "text"
                                    else MDTabsItemIcon
                                ),
                            ):
                                item_text_object = w
                                break
                    else:
                        if isinstance(
                            child,
                            (
                                MDTabsItemText
                                if get_type == "text"
                                else MDTabsItemIcon
                            ),
                        ):
                            item_text_object = child
                            break
        return item_text_object

    def _check_panel_height(self, *args):
        if self.label_only:
            self.ids.tab_scroll.height = dp(48)
        else:
            self.ids.tab_scroll.height = dp(64)


###############################################################################
#
#                              SECONDARY CLASSES
#
###############################################################################


class MDTabsItemSecondaryContainer(BoxLayout):
    """
    Implements a container for placing widgets for the
    :class:`~MDTabsItemSecondary` class.

    For more information, see in the
    :class:`~kivy.uix.boxlayout.BoxLayout` class documentation.
    """


class MDTabsItemSecondary(MDTabsItemBase, AnchorLayout):
    """
    Implements a item with an icon and text for :class:`~MDTabsSecondary`
    class.

    .. versionadded:: 2.0.0

    For more information, see in the
    :class:`~MDTabsItemBase` and
    :class:`~kivy.uix.anchorlayout.AnchorLayout`
    classes documentation.
    """

    def add_widget(self, widget, *args, **kwargs):
        if isinstance(widget, (MDTabsItemText, MDTabsItemIcon, MDTabsBadge)):
            Clock.schedule_once(
                lambda x: self.ids.box_container.add_widget(widget)
            )
        else:
            return super().add_widget(widget)


class MDTabsSecondary(MDTabsPrimary):
    """
    Tabs secondary class.

    .. versionadded:: 2.0.0

    For more information, see in the
    :class:`~MDTabsPrimary` class documentation.
    """

    indicator_radius = VariableListProperty(0, lenght=4)
    """
    Radius of the tab indicator.

    :attr:`indicator_radius` is an :class:`~kivy.properties.VariableListProperty`
    and defaults to `[0, 0, 0, 0]`.
    """

    indicator_height = NumericProperty("2dp")
    """
    Height of the tab indicator.

    :attr:`indicator_height` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `'2dp'`.
    """

    def _check_panel_height(self, *args):
        self.ids.tab_scroll.height = dp(48)


###############################################################################
#
#                                  IOS CLASSES
#
###############################################################################


class IOSTabBarButton(IOSButton):
    """
    Standalone floating Liquid Glass button for use inside
    :class:`~IOSTabBarLayout`.

    Typically used to create additional floating actions
    (e.g., search or action buttons) alongside the main tab bar.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.button.IOSButton` class documentation.
    """

    def __init__(self, *args, **kwargs):
        size_hint = kwargs.pop("size_hint", (None, None))
        size = kwargs.pop("size", (dp(65), dp(65)))
        border_radius = kwargs.pop("border_radius", [dp(32.5)] * 4)
        glass_color = kwargs.pop("glass_color", [1.0, 1.0, 1.0, 0.35])
        blur_amount = kwargs.pop("blur_amount", 6.0)

        super().__init__(*args, **kwargs)

        self.size_hint = size_hint
        self.size = size
        self.border_radius = border_radius
        self.glass_color = glass_color
        self.blur_amount = blur_amount

    def add_widget(self, widget, index=0, canvas=None):
        if isinstance(widget, IOSIconButton):
            widget.pos_hint = {"center_x": 0.5, "center_y": 0.5}

        super().add_widget(widget, index=index, canvas=canvas)


class IOSTabBarLayout(DeclarativeBehavior, BoxLayout):
    """
    Layout container for grouping :class:`~IOSTabBarVertical` or
    :class:`~IOSTabBarVertical` with standalone :class:`~IOSTabBarButton`
    widgets.

    Automatically adapts orientation and passes the :attr:`target_background`
    reference to child buttons.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivy.uix.Bboxlayout.BoxLayout`
    classes documentation.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("size_hint", (None, None))
        kwargs.setdefault("spacing", dp(8))
        kwargs.setdefault("orientation", "horizontal")

        super().__init__(*args, **kwargs)

        self.bind(minimum_size=self.setter("size"))

    def add_widget(self, widget, index=0, canvas=None):
        if isinstance(widget, IOSTabBarVertical):
            self.orientation = "vertical"

        if isinstance(widget, IOSTabBarButton):
            if self.orientation == "vertical":
                widget.pos_hint = {"center_x": 0.5}

            tab_bar = next(
                (
                    children
                    for children in self.children
                    if isinstance(children, IOSBaseTabBar)
                ),
                None,
            )

            if (
                tab_bar
                and tab_bar.target_background
                and not widget.target_background
            ):
                widget.target_background = tab_bar.target_background

        super().add_widget(widget, index=index, canvas=canvas)


class IOSTabBarItemIcon(IOSIconButton):
    """
    Icon widget for a tab bar item :class:`~IOSTabBarItem`.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.button.IOSIconButton` class documentation.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("theme_text_color", "Custom")
        kwargs.setdefault("pos_hint", {"center_x": 0.5})

        super().__init__(*args, **kwargs)


class IOSTabBarItemText(IOSButtonText):
    """
    Text label widget for a tab bar item :class:`~IOSTabBarItem`.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.button.IOSButtonText` class documentation.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("theme_text_color", "Custom")
        kwargs.setdefault("font_style", "Label")
        kwargs.setdefault("role", "small")
        kwargs.setdefault("pos_hint", {"center_x": 0.5})

        super().__init__(*args, **kwargs)


class IOSTabBarIndicator(DeclarativeBehavior, IOSGlassBehavior, Widget):
    """
    Animated Liquid Glass indicator highlighting the active tab.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.uix.behaviors.ios.glass_behavior.IOSGlassBehavior` and
    :class:`~kivy.uix.widget.Widget`
    classes documentation.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("size_hint", (None, None))
        kwargs.setdefault("border_radius", [dp(28)] * 4)
        kwargs.setdefault("glass_color", [1.0, 1.0, 1.0, 0.75])
        kwargs.setdefault("blur_amount", 0.0)

        super().__init__(*args, **kwargs)

        self.canvas.before.insert(0, PopMatrix())
        self.canvas.after.add(PushMatrix())


class IOSTabBarItem(DeclarativeBehavior, ButtonBehavior, BoxLayout):
    """
    Tab bar item containing an icon and/or label text.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivy.uix.boxlayout.BoxLayout`
    classes documentation.
    """

    active = BooleanProperty(False)
    """
    Indicates whether this tab item is currently active.

    :attr:`active` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    active_color = ColorProperty([0.0, 0.48, 1.0, 1.0])
    """
    Color of the item's icon and text in the active state.

    :attr:`active_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `[0.0, 0.48, 1.0, 1.0]` (iOS System Blue).
    """

    inactive_color = ColorProperty([0.45, 0.45, 0.47, 1.0])
    """
    Color of the item's icon and text in the inactive state.

    :attr:`inactive_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `[0.45, 0.45, 0.47, 1.0]` (iOS Secondary Label).
    """

    target_background = ObjectProperty(None, allownone=True)
    """
    Background widget used to compute the Liquid Glass blur effect.

    :attr:`target_background` is an :class:`~kivy.properties.ObjectProperty`
    and defaults to `None`.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("orientation", "vertical")
        kwargs.setdefault("size_hint", (None, 1))

        self.icon_widget = None
        self.text_widget = None

        super().__init__(*args, **kwargs)

        self.bind(
            active=self._update_colors,
            active_color=self._update_colors,
            inactive_color=self._update_colors,
            state=self._on_state_change,
        )

    def add_widget(self, widget, index=0, canvas=None):
        if isinstance(widget, IOSTabBarItemIcon):
            self.icon_widget = widget
            widget.theme_icon_color = "Custom"
        elif isinstance(widget, IOSTabBarItemText):
            self.text_widget = widget
            widget.theme_text_color = "Custom"

        super().add_widget(widget, index=index, canvas=canvas)

        self._configure_layout()

        Clock.schedule_once(lambda dt: self._update_colors(self, self.active))

    @property
    def has_text(self):
        """Returns `True` if the item has a non-empty text label."""

        return self.text_widget is not None and bool(
            self.text_widget.text.strip()
        )

    def _configure_layout(self):
        if self.text_widget:
            self.width = dp(80)
            self.padding = [0, dp(6), 0, dp(6)]
            self.spacing = dp(2)
        else:
            self.width = dp(57)
            self.padding = [0, 0, 0, 0]
            self.spacing = 0

            if self.icon_widget and len(self.children) == 1:
                icon = self.icon_widget
                self.clear_widgets()

                super().add_widget(Widget(size_hint_y=1))
                super().add_widget(icon)
                super().add_widget(Widget(size_hint_y=1))

    def _on_state_change(self, instance, value):
        self.opacity = 0.6 if value == "down" else 1.0

    def _update_colors(self, *args):
        color = self.active_color if self.active else self.inactive_color

        if self.icon_widget:
            Animation.stop_all(self.icon_widget)

            if self.icon_widget.icon_color is None:
                self.icon_widget.icon_color = self.inactive_color
            if self.icon_widget.text_color is None:
                self.icon_widget.text_color = self.inactive_color

            Animation(
                icon_color=color, text_color=color, d=0.2, t="linear"
            ).start(self.icon_widget)

        if self.text_widget:
            Animation.stop_all(self.text_widget)

            if self.text_widget.text_color is None:
                self.text_widget.text_color = self.inactive_color

            Animation(text_color=color, d=0.2, t="linear").start(
                self.text_widget
            )


class IOSBaseTabBar(ThemableBehavior, IOSButtonBehavior, FloatLayout):
    """
    Base abstract class for creating iOS-style tab bars.

    .. versionadded:: 2.0.1

    :Events:
        :`on_tab_switch`: (item, index)
            Fired when switching the active tab.

    For more information, see in the
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.ios.button_behavior.IOSButtonBehavior` and
    :class:`~kivy.uix.floatlayout.FloatLayout`
    classes documentation.
    """

    current_index = NumericProperty(0)
    """
    Index of the currently selected tab.

    :attr:`current_index` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0`.
    """

    current_item = ObjectProperty(None, allownone=True)
    """
    The :class:`IOSTabBarItem` instance of the currently selected tab.

    :attr:`current_item` is an :class:`~kivy.properties.ObjectProperty`
    and defaults to `None`.
    """

    target_background = ObjectProperty(None, allownone=True)
    """
    Reference to the background widget (e.g., :class:`~kivymd.uix.scrollview.MDScrollView`)
    used for generating the glass blur effect.

    :attr:`target_background` is an :class:`~kivy.properties.ObjectProperty`
    and defaults to `None`.
    """

    padding = VariableListProperty([dp(4), dp(4), dp(4), dp(4)])
    """
    Internal padding of the tab bar `[padding_left, padding_top, padding_right, padding_bottom]`.

    :attr:`padding` is a :class:`~kivy.properties.VariableListProperty`
    and defaults to `[dp(4), dp(4), dp(4), dp(4)]`.
    """

    spacing = NumericProperty(dp(4))
    """
    Spacing between tab items inside the bar.

    :attr:`spacing` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `dp(4)`.
    """

    stiffness = NumericProperty(180.0)
    """
    If a custom value is specified for the `stiffness` parameter, the spring
    stiffness coefficient (tension) will be used for the liquid tab indicator:

    .. code-block:: kv

        IOSTabBarHorizontal:
            stiffness: 200.0

    :attr:`stiffness` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `180.0`.
    """

    damping = NumericProperty(22.0)
    """
    If a custom value is specified for the `damping` parameter, the damping
    factor of the spring oscillation will be used to stabilize the movement:

    .. code-block:: kv

        IOSTabBarHorizontal:
            damping: 25.0

    :attr:`damping` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `22.0`.
    """

    bleed = NumericProperty(8.0)
    """
    If a custom value is specified for the `bleed` parameter, the allowed
    overshoot distance (in pixels) beyond the first and last tabs will be used:

    .. code-block:: kv

        IOSTabBarHorizontal:
            bleed: 12.0

    :attr:`bleed` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `8.0`.
    """

    indicator_scale = NumericProperty(1.45)
    """
    Magnification scale of the liquid glass indicator relative to the size
    of the active tab item.

    For example, to make the indicator slightly larger when expanded:

    .. code-block:: kv

        IOSTabBarHorizontal:
            indicator_scale: 1.6

    :attr:`indicator_scale` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `1.45`.
    """

    indicator_color = ColorProperty([1.0, 1.0, 1.0, 0.75])
    """
    Indicator color.

    :attr:`indicator_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `[1.0, 1.0, 1.0, 0.75]`.
    """

    indicator_blur = NumericProperty(10.0)
    """
    Indicator blur.

    :attr:`indicator_blur` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `10.0`.
    """

    indicator_lens_power = NumericProperty(0.08)
    """
    Magnification power at the center of the lens.

    :attr:`indicator_lens_power` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.08`.
    """

    indicator_bevel_power = NumericProperty(0.15)
    """
    Light refraction power at the bevel/edges.

    :attr:`indicator_bevel_power` is an :class:`~kivy.properties.NumericProperty`
    and defaults to `0.15`.
    """

    def __init__(self, **kwargs):
        self.register_event_type("on_tab_switch")

        kwargs.setdefault("size_hint", (None, None))
        kwargs.setdefault("border_radius", [dp(32)] * 4)
        kwargs.setdefault("glass_color", [1.0, 1.0, 1.0, 0.35])
        kwargs.setdefault("blur_amount", 6.0)

        self._animating = False
        self._is_dragging = False

        self._spring_pos = [0.0, 0.0]
        self._spring_vel = [0.0, 0.0]
        self._spring_size = [0.0, 0.0]
        self._target_pos = [0.0, 0.0]
        self._target_size = [0.0, 0.0]
        self._target_radius = [0.0] * 4
        self._spring_clock = None

        super().__init__(**kwargs)

        self.indicator = IOSTabBarIndicator(
            target_background=self.target_background,
            glass_color=self.indicator_color,
            blur_amount=self.indicator_blur,
            lens_power=self.indicator_lens_power,
            bevel_power=self.indicator_bevel_power,
            size=(0, 0),
            pos=(0, 0),
        )

        super().add_widget(self.indicator)

        self.bind(
            target_background=self._on_target_background,
            padding=self._on_padding_change,
            spacing=self._on_spacing_change,
        )

    def get_tab_items(self):
        """
        Returns a list of all child tab items of type :class:`~IOSTabBarItem`.
        """

        return [
            w
            for w in reversed(self.items_box.children)
            if isinstance(w, IOSTabBarItem)
        ]

    def on_tab_switch(self, item, index):
        """Event handler fired when a tab is selected."""

    def on_touch_down(self, touch):
        if self.disabled or not self.collide_point(*touch.pos):
            return super().on_touch_down(touch)

        touch.grab(self)
        self._is_dragging = True
        self._update_drag_position(
            touch.x if isinstance(self, IOSTabBarHorizontal) else touch.y
        )

        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if self.disabled:
            return super().on_touch_move(touch)

        if touch.grab_current == self:
            self._update_drag_position(
                touch.x if isinstance(self, IOSTabBarHorizontal) else touch.y
            )

            return True

        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch.grab_current == self:
            touch.ungrab(self)
            self._is_dragging = False

            if self.disabled:
                self._animate_indicator(animated=True, expanded=False)
                return True

            items = self.get_tab_items()

            if items:
                coord = (
                    touch.x
                    if isinstance(self, IOSTabBarHorizontal)
                    else touch.y
                )
                closest_item = min(
                    items,
                    key=lambda item: abs(
                        (
                            item.center_x
                            if isinstance(self, IOSTabBarHorizontal)
                            else item.center_y
                        )
                        - coord
                    ),
                )
                target_index = items.index(closest_item)
                self.select_tab(target_index)
            else:
                self._animate_indicator(animated=True, expanded=False)

            return True

        return super().on_touch_up(touch)

    def _on_padding_change(self, instance, value):
        if hasattr(self, "items_box"):
            self.items_box.padding = value
            Clock.schedule_once(lambda dt: self._snap_if_not_animating(), 0)

    def _on_spacing_change(self, instance, value):
        if hasattr(self, "items_box"):
            self.items_box.spacing = value
            Clock.schedule_once(lambda dt: self._snap_if_not_animating(), 0)

    def _on_target_background(self, instance, value):
        if hasattr(self, "indicator"):
            self.indicator.target_background = value

    def _on_anim_complete(self, anim, instance):
        self._animating = False

    def _on_item_release(self, item, *args):
        if self.disabled or item is self.current_item:
            return

        self.select_tab(item)

    def _update_spring_physics(self, dt):
        """
        Updates the spring physics simulation for the liquid tab indicator on
        each clock tick. Handles target chasing, velocity damping, boundary
        clipping with overshoot (`bleed`), squash-and-stretch deformations,
        and automatic tab switching upon intersection.
        """

        items = self.get_tab_items()

        if items:
            is_horizontal = isinstance(self, IOSTabBarHorizontal)
            ind_center = (
                self.indicator.center_x
                if is_horizontal
                else self.indicator.center_y
            )

            closest_item = min(
                items,
                key=lambda item: abs(
                    (item.center_x if is_horizontal else item.center_y)
                    - ind_center
                ),
            )
            closest_index = items.index(closest_item)

            if closest_index != self.current_index:
                self.current_index = closest_index
                self.current_item = closest_item

                for idx, item in enumerate(items):
                    item.active = idx == closest_index

        if dt > 0.1:
            dt = 0.1

        is_horizontal = isinstance(self, IOSTabBarHorizontal)

        for i in range(2):
            force = (
                self.stiffness * (self._target_pos[i] - self._spring_pos[i])
                - self.damping * self._spring_vel[i]
            )
            self._spring_vel[i] += force * dt
            self._spring_pos[i] += self._spring_vel[i] * dt

        # Controlled indicator extension with account for overlap beyond the
        # edges.
        if items:
            if is_horizontal:
                lo = min(i.center_x for i in items) - self.bleed
                hi = max(i.center_x for i in items) + self.bleed
                self._spring_pos[0] = max(
                    lo - self._spring_size[0] / 2,
                    min(self._spring_pos[0], hi - self._spring_size[0] / 2),
                )
            else:
                lo = min(i.center_y for i in items) - self.bleed
                hi = max(i.center_y for i in items) + self.bleed
                self._spring_pos[1] = max(
                    lo - self._spring_size[1] / 2,
                    min(self._spring_pos[1], hi - self._spring_size[1] / 2),
                )

        main_vel = self._spring_vel[0] if is_horizontal else self._spring_vel[1]
        stretch = min(0.2, abs(main_vel) * 0.001)

        if is_horizontal:
            target_w = self._target_size[0]
            target_h = self._target_size[1] * max(0.9, 1.0 - stretch * 0.2)
        else:
            target_w = self._target_size[0] * max(0.9, 1.0 - stretch * 0.2)
            target_h = self._target_size[1]

        self._spring_size[0] += (target_w - self._spring_size[0]) * min(
            1.0, dt * 14.0
        )
        self._spring_size[1] += (target_h - self._spring_size[1]) * min(
            1.0, dt * 14.0
        )

        self.indicator.pos = tuple(self._spring_pos)
        self.indicator.size = tuple(self._spring_size)
        self.indicator.border_radius = self._target_radius

        sx = self._spring_size[0] / max(self._target_size[0], 1.0)
        sy = self._spring_size[1] / max(self._target_size[1], 1.0)

        try:
            self.indicator.canvas["u_stretch_factor"] = (sx, sy)
            self.indicator.canvas["u_velocity"] = (
                self._spring_vel[0] * 0.0015,
                self._spring_vel[1] * 0.0015,
            )
        except Exception:
            pass

        pos_diff = max(
            abs(self._target_pos[0] - self._spring_pos[0]),
            abs(self._target_pos[1] - self._spring_pos[1]),
        )
        vel_diff = max(abs(self._spring_vel[0]), abs(self._spring_vel[1]))

        if pos_diff < 0.3 and vel_diff < 0.3 and not self._is_dragging:
            self._spring_pos = list(self._target_pos)
            self._spring_size = list(self._target_size)
            self.indicator.pos = tuple(self._spring_pos)
            self.indicator.size = tuple(self._spring_size)

            try:
                self.indicator.canvas["u_stretch_factor"] = (1.0, 1.0)
                self.indicator.canvas["u_velocity"] = (0.0, 0.0)
            except Exception:
                pass

            self._animating = False
            self._spring_clock = None

            return False

    def _snap_indicator_to_current(self):
        """
        Immediately snaps the liquid indicator position, dimensions, and
        physics state to the current active tab geometry without running any
        transition animations.
        """

        if not self._check_first_layout_done():
            return

        tx, ty, tw, th, radius = self._get_indicator_geometry()
        if tw <= 0 or th <= 0:
            return

        if self._spring_clock:
            Clock.unschedule(self._spring_clock)
            self._spring_clock = None

        self._animating = False
        self.indicator.border_radius = radius
        self.indicator.pos = (tx, ty)
        self.indicator.size = (tw, th)
        self._spring_pos = [tx, ty]
        self._spring_size = [tw, th]
        self._spring_vel = [0.0, 0.0]

        try:
            self.indicator.canvas["u_stretch_factor"] = (1.0, 1.0)
        except Exception:
            pass

    def _animate_indicator(self, animated=True, expanded=False, *args):
        """
        Animates or instantly moves the liquid indicator to match the target
        tab geometry. Manages spring physics clock triggering, glass color
        fading, and expansion state.
        """

        if not self._check_first_layout_done():
            return

        tx, ty, tw, th, radius = self._get_indicator_geometry(expanded=expanded)

        if tw <= 0 or th <= 0:
            return

        target_alpha = 0.35 if expanded else 0.75
        current_color = list(self.indicator.glass_color)
        current_color[3] = target_alpha

        Animation.stop_all(self.indicator)

        if not animated:
            if self._spring_clock:
                Clock.unschedule(self._spring_clock)
                self._spring_clock = None

            self._animating = False

            self.indicator.border_radius = radius
            self.indicator.pos = (tx, ty)
            self.indicator.size = (tw, th)
            self.indicator.glass_color = current_color

            self._spring_pos = [tx, ty]
            self._spring_size = [tw, th]
            self._spring_vel = [0.0, 0.0]

            try:
                self.indicator.canvas["u_stretch_factor"] = (1.0, 1.0)
            except Exception:
                pass

        else:
            self._target_pos = [tx, ty]
            self._target_size = [tw, th]
            self._target_radius = radius

            self._animating = True

            if not self._spring_clock:
                if self._spring_pos == [0.0, 0.0] and all(
                    p > 0 for p in self.indicator.pos
                ):
                    self._spring_pos = list(self.indicator.pos)
                    self._spring_size = list(self.indicator.size)

                self._spring_clock = Clock.schedule_interval(
                    self._update_spring_physics, 0
                )

            anim = Animation(glass_color=current_color, d=0.25, t="out_cubic")
            anim.start(self.indicator)

    def _update_drag_position(self, coord):
        """
        Updates the target position of the liquid indicator based on touch
        drag coordinates, forcing the indicator into an expanded state and
        activating the spring physics loop.
        """

        if not self._check_first_layout_done():
            return

        is_horizontal = isinstance(self, IOSTabBarHorizontal)
        kwargs = {"expanded": True}

        if is_horizontal:
            kwargs["custom_x"] = coord
        else:
            kwargs["custom_y"] = coord

        tx, ty, tw, th, radius = self._get_indicator_geometry(**kwargs)

        if tw <= 0 or th <= 0:
            return

        current_color = list(self.indicator.glass_color)
        current_color[3] = 0.35

        self._target_pos = [tx, ty]
        self._target_size = [tw, th]
        self._target_radius = radius

        self.indicator.glass_color = current_color

        if not self._spring_clock:
            if self._spring_pos == [0.0, 0.0]:
                self._spring_pos = list(self.indicator.pos)
                self._spring_size = list(self.indicator.size)

            self._spring_clock = Clock.schedule_interval(
                self._update_spring_physics, 0
            )

    def _select_tab(self, index_or_item):
        """
        Selects a target tab by its index or instance, updates active states
        across all tab items, and sets up internal tracking for the current
        active item and index.
        """

        items = self.get_tab_items()

        if not items:
            return False, False

        target_item = None
        target_index = 0

        if isinstance(index_or_item, int) and 0 <= index_or_item < len(items):
            target_index = index_or_item
            target_item = items[index_or_item]
        elif (
            isinstance(index_or_item, IOSTabBarItem) and index_or_item in items
        ):
            target_item = index_or_item
            target_index = items.index(index_or_item)

        if not target_item:
            return False, False

        for item in items:
            item.active = item == target_item

        self.current_index = target_index
        self.current_item = target_item

        return target_item, target_index


###############################################################################
#
#                               IOS TAB HORIZONTAL
#
###############################################################################


class IOSTabBarHorizontal(DeclarativeBehavior, IOSGlassBehavior, IOSBaseTabBar):
    """
    Horizontal floating Liquid Glass tab bar for bottom navigation.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.uix.behaviors.ios.glass_behavior.IOSGlassBehavior` and
    :class:`~IOSBaseTabBar`
    classes documentation.
    """

    def __init__(self, **kwargs):
        kwargs.setdefault("height", dp(65))

        super().__init__(**kwargs)

        self.items_box = BoxLayout(
            orientation="horizontal",
            spacing=self.spacing,
            padding=self.padding,
            size_hint=(None, 1),
            pos_hint={"x": 0, "y": 0},
        )
        self.items_box.bind(minimum_width=self._update_bar_width)

        super().add_widget(self.items_box)

    def add_widget(self, widget, index=0, canvas=None):
        if isinstance(widget, IOSTabBarItem):
            widget.bind(
                on_release=self._on_item_release,
                pos=lambda *a: Clock.schedule_once(
                    lambda dt: self._snap_if_not_animating(), 0
                ),
                size=lambda *a: Clock.schedule_once(
                    lambda dt: self._snap_if_not_animating(), 0
                ),
            )
            self.items_box.add_widget(widget, index=index, canvas=canvas)

            items = self.get_tab_items()

            if len(items) == 1:
                Clock.schedule_once(lambda dt: self.select_tab(0), 0)
        else:
            super().add_widget(widget, index=index, canvas=canvas)

    def do_layout(self, *largs):
        super().do_layout(*largs)

        if not self._animating and not self._is_dragging:
            self._snap_indicator_to_current()

    def _get_indicator_geometry(self, expanded=False, custom_x=None):
        items = self.get_tab_items()

        if not items:
            return 0, 0, 0, 0, [0] * 4

        if custom_x is not None:
            min_x = items[0].x
            max_x = items[-1].right
            cx = max(min_x, min(custom_x, max_x))
            item = min(items, key=lambda i: abs(i.center_x - cx))
        else:
            if not self.current_item or self.current_item.width <= 0:
                return 0, 0, 0, 0, [0] * 4

            item = self.current_item
            cx = item.center_x

        target_h = item.height
        scale = self.indicator_scale if expanded else 1.0

        if getattr(item, "has_text", False):
            target_w = item.width * scale if expanded else item.width
            target_h = target_h * scale if expanded else target_h
            target_x = cx - target_w / 2
            target_y = item.center_y - target_h / 2 if expanded else item.y
        else:
            target_w = target_h * scale if expanded else target_h
            target_h = target_h * scale if expanded else target_h
            target_x = cx - target_w / 2
            target_y = item.center_y - target_h / 2 if expanded else item.y

        radius = [target_h / 2] * 4

        return target_x, target_y, target_w, target_h, radius

    def _check_first_layout_done(self):
        return True

    def _update_bar_width(self, instance, value):
        self.width = value
        self.items_box.width = value

    def _snap_if_not_animating(self):
        if not self._animating:
            self._snap_indicator_to_current()

    def select_tab(self, index_or_item):
        """
        Programmatically switches active tab by index or
        :class:`~IOSTabBarItem` instance.
        """

        target_item, target_index = self._select_tab(index_or_item)

        if not target_item and target_index:
            return

        if self.indicator.width == 0:
            Clock.schedule_once(
                lambda dt: self._animate_indicator(animated=False), 0
            )
        else:
            self._animate_indicator(animated=True)

        self.dispatch("on_tab_switch", target_item, target_index)


###############################################################################
#
#                                IOS TAB VERTICAL
#
###############################################################################


class IOSTabBarVertical(DeclarativeBehavior, IOSGlassBehavior, IOSBaseTabBar):
    """
    Vertical floating Liquid Glass tab bar for bottom navigation.

    .. versionadded:: 2.0.1

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.uix.behaviors.ios.glass_behavior.IOSGlassBehavior` and
    :class:`~IOSBaseTabBar`
    classes documentation.
    """

    def __init__(self, **kwargs):
        kwargs.setdefault("width", dp(65))
        self._first_layout_done = False

        super().__init__(**kwargs)

        self.indicator.opacity = 0

        self.items_box = BoxLayout(
            orientation="vertical",
            spacing=self.spacing,
            padding=self.padding,
            size_hint=(1, None),
            pos_hint={"x": 0, "y": 0},
        )
        self.items_box.bind(minimum_height=self._update_bar_height)

        super().add_widget(self.items_box)

    def do_layout(self, *largs):
        super().do_layout(*largs)

        if not self._animating and not self._is_dragging:
            tx, ty, tw, th, radius = self._get_indicator_geometry()

            if (
                tw > 0
                and th > 0
                and self.current_item
                and self.current_item.y > 0
            ):
                self.indicator.border_radius = radius
                self.indicator.pos = (tx, ty)
                self.indicator.size = (tw, th)

                if not self._first_layout_done:
                    self._first_layout_done = True
                    Clock.schedule_once(self._show_indicator, 0)

    def _show_indicator(self, dt):
        self.indicator.opacity = 1.0

    def _get_indicator_geometry(self, expanded=False, custom_y=None):
        items = self.get_tab_items()

        if not items:
            return 0, 0, 0, 0, [0] * 4

        if custom_y is not None:
            min_y = items[-1].y
            max_y = items[0].top
            cy = max(min_y, min(custom_y, max_y))
            item = min(items, key=lambda i: abs(i.center_y - cy))
        else:
            if not self.current_item or self.current_item.height <= 0:
                return 0, 0, 0, 0, [0] * 4

            item = self.current_item
            cy = item.center_y

        size = min(item.width, item.height)
        scale = self.indicator_scale if expanded else 1.0

        target_w = size * scale if expanded else size
        target_h = size * scale if expanded else size

        target_x = item.center_x - target_w / 2
        target_y = cy - target_h / 2

        radius = [target_h / 2] * 4

        return target_x, target_y, target_w, target_h, radius

    def _check_first_layout_done(self):
        if not self._first_layout_done:
            return False

        return True

    def _update_bar_height(self, instance, value):
        self.height = value
        self.items_box.height = value

    def add_widget(self, widget, index=0, canvas=None):
        if isinstance(widget, IOSTabBarItem):
            # If an IOSTabBarItemText was passed to the tab, remove it.
            if widget.text_widget:
                widget.remove_widget(widget.text_widget)
                widget.text_widget = None

            # Adjusting the tab layout for the "icon-only" variant.
            widget._configure_layout()

            widget.size_hint = (1, None)
            widget.height = dp(53)

            widget.bind(
                on_release=self._on_item_release,
                pos=lambda *a: Clock.schedule_once(
                    lambda dt: self._snap_if_not_animating(), 0
                ),
                size=lambda *a: Clock.schedule_once(
                    lambda dt: self._snap_if_not_animating(), 0
                ),
            )
            self.items_box.add_widget(widget, index=index, canvas=canvas)

            items = self.get_tab_items()

            if len(items) == 1:
                self.current_index = 0
                self.current_item = items[0]
                items[0].active = True
        else:
            super().add_widget(widget, index=index, canvas=canvas)

    def _snap_if_not_animating(self):
        if not self._animating and self._first_layout_done:
            self._snap_indicator_to_current()

    def select_tab(self, index_or_item):
        """
        Programmatically switches active tab by index or
        :class:`~IOSTabBarItem` instance.
        """

        target_item, target_index = self._select_tab(index_or_item)

        if not target_item and target_index:
            return

        if self._first_layout_done:
            self._animate_indicator(animated=True)

        self.dispatch("on_tab_switch", target_item, target_index)
