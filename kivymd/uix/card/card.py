"""
Components/Card
===============

.. seealso::

    `Material Design 3 spec, Cards <https://m3.material.io/components/cards/overview>`_

.. rubric:: Cards contain content and actions about a single subject.

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/cards.png
    :align: center

`KivyMD` provides the following card classes for use:

- MDCard_
- MDCardSwipe_

.. note:: :class:`~MDCard` inherited from
    :class:`~kivy.uix.boxlayout.BoxLayout`. You can use all parameters and
    attributes of the :class:`~kivy.uix.boxlayout.BoxLayout` class in the
    :class:`~MDCard` class.

.. MDCard:

MDCard
------

There are three types of cards: elevated, filled, and outlined:

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/available-cards.png
    :align: center

1. Elevated card
2. Filled card
3. Outlined card

Example
-------

.. tabs::

    .. tab:: Declarative KV and imperative python styles

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.properties import StringProperty

            from kivymd.app import MDApp
            from kivymd.uix.card import MDCard

            KV = '''
            <MyCard>
                padding: "4dp"
                size_hint: None, None
                size: "240dp", "100dp"

                MDRelativeLayout:

                    MDIconButton:
                        icon: "dots-vertical"
                        pos_hint: {"top": 1, "right": 1}

                    MDLabel:
                        text: root.text
                        adaptive_size: True
                        color: "grey"
                        pos: "12dp", "12dp"
                        bold: True


            MDScreen:
                theme_bg_color: "Custom"
                md_bg_color: self.theme_cls.backgroundColor

                MDBoxLayout:
                    id: box
                    adaptive_size: True
                    spacing: "12dp"
                    pos_hint: {"center_x": .5, "center_y": .5}
            '''


            class MyCard(MDCard):
                '''Implements a material card.'''

                text = StringProperty()


            class Example(MDApp):
                def build(self):
                    return Builder.load_string(KV)

                def on_start(self):
                    for style in ("elevated", "filled", "outlined"):
                        self.root.ids.box.add_widget(
                            MyCard(style=style, text=style.capitalize())
                        )


            Example().run()

    .. tab:: Declarative python styles

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import MDCard
            from kivymd.uix.label import MDLabel
            from kivymd.uix.relativelayout import MDRelativeLayout
            from kivymd.uix.screen import MDScreen


            class MyCard(MDCard):
                '''Implements a material card.'''


            class Example(MDApp):
                def build(self):
                    return (
                        MDScreen(
                            MDBoxLayout(
                                id="box",
                                adaptive_size=True,
                                spacing="12dp",
                                pos_hint={"center_x": 0.5, "center_y": 0.5},
                            ),
                            theme_bg_color="Custom",
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )

                def on_start(self):
                    for style in ("elevated", "filled", "outlined"):
                        self.root..get_ids().box.add_widget(
                            MyCard(
                                MDRelativeLayout(
                                    MDIconButton(
                                        icon="dots-vertical",
                                        pos_hint={"top": 1, "right": 1}
                                    ),
                                    MDLabel(
                                        text=style.capitalize(),
                                        adaptive_size=True,
                                        pos=("12dp", "12dp"),
                                    ),
                                ),
                                style=style,
                                padding="4dp",
                                size_hint=(None, None),
                                size=("240dp", "100dp"),
                                ripple_behavior=True,
                            )
                        )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/card-usage.png
    :align: center

Elevated
--------

.. code-block:: kv

    MDCard
        style: "elevated"

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/card-elevated.png
    :align: center

Filled
------

.. code-block:: kv

    MDCard
        style: "filled"

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/card-filled.png
    :align: center

Outlined
--------

.. code-block:: kv

    MDCard
        style: "outlined"

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/card-outlined.png
    :align: center


Customization of card
=====================

.. tabs::

    .. tab:: Imperative python style with KV

        .. code-block:: python

            from kivy.lang import Builder

            from kivymd.app import MDApp

            KV = '''
            MDScreen:
                md_bg_color: self.theme_cls.backgroundColor

                MDCard:
                    style: "elevated"
                    pos_hint: {"center_x": .5, "center_y": .5}
                    padding: "4dp"
                    size_hint: None, None
                    size: "240dp", "100dp"
                    # Sets custom properties.
                    theme_shadow_color: "Custom"
                    shadow_color: "green"
                    theme_bg_color: "Custom"
                    md_bg_color: "white"
                    md_bg_color_disabled: "grey"
                    theme_shadow_offset: "Custom"
                    shadow_offset: (1, -2)
                    theme_shadow_softness: "Custom"
                    shadow_softness: 1
                    theme_elevation_level: "Custom"
                    elevation_level: 2

                    RelativeLayout:

                        MDIconButton:
                            icon: "dots-vertical"
                            pos_hint: {"top": 1, "right": 1}

                        MDLabel:
                            text: "Elevated"
                            adaptive_size: True
                            color: "grey"
                            pos: "12dp", "12dp"
                            bold: True
            '''


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    return Builder.load_string(KV)


            Example().run()

    .. tab:: Declarative python style

        .. code-block:: python

            from kivymd.app import MDApp
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import MDCard
            from kivymd.uix.label import MDLabel
            from kivymd.uix.relativelayout import MDRelativeLayout
            from kivymd.uix.screen import MDScreen


            class Example(MDApp):
                def build(self):
                    self.theme_cls.primary_palette = "Green"
                    return (
                        MDScreen(
                            MDCard(
                                MDRelativeLayout(
                                    MDIconButton(
                                        icon="dots-vertical",
                                        pos_hint={"top": 1, "right": 1},
                                    ),
                                    MDLabel(
                                        text="Elevated",
                                        adaptive_size=True,
                                        color="grey",
                                        pos=("12dp", "12dp"),
                                        bold=True,
                                    ),
                                ),
                                style="elevated",
                                pos_hint={"center_x": .5, "center_y": .5},
                                padding="4dp",
                                size_hint=(None, None),
                                size=("240dp", "100dp"),
                                # Sets custom properties.
                                theme_shadow_color="Custom",
                                shadow_color="green",
                                theme_bg_color="Custom",
                                md_bg_color="white",
                                md_bg_color_disabled="grey",
                                theme_shadow_offset="Custom",
                                shadow_offset=(1, -2),
                                theme_shadow_softness="Custom",
                                shadow_softness=1,
                                theme_elevation_level="Custom",
                                elevation_level=2,
                            ),
                            md_bg_color=self.theme_cls.backgroundColor,
                        )
                    )


            Example().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/card-customization.png
    :align: center

.. MDCardSwipe:

MDCardSwipe
-----------

To create a card with `swipe-to-delete` behavior, you must create a new class
that inherits from the :class:`~MDCardSwipe` class:


.. code-block:: python

    MDCardSwipe(
        MDCardSwipeContainer(
            MDListItem(
                MDListItemHeadlineText(
                    text="Swipe Me",
                ),
                ripple_effect=False,
            ),
        ),
        MDCardSwipeLeftWidgets(
            [
                MDIconButton(
                    icon="heart-outline",
                    theme_icon_color="Custom",
                    icon_color="white",
                ),
            ],
        ),
        MDCardSwipeRightWidgets(
            [
                MDIconButton(
                    icon="plus",
                    theme_icon_color="Custom",
                    icon_color="white",
                ),
            ],
        ),
        bg_back_color=self.theme_cls.errorColor,
    )

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/md-card-swipe-anatomy.png
    :align: center

Example
-------

.. tabs::

    .. tab:: Declarative KV and imperative Python styles

        .. code-block:: python

            from faker import Faker

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import (
                MDCardSwipe,
                MDCardSwipeContainer,
                MDCardSwipeLeftWidgets,
                MDCardSwipeRightWidgets,
            )
            from kivymd.uix.controllers import SwipeController
            from kivymd.uix.list import (
                MDListItem,
                MDListItemHeadlineText,
                MDListItemSupportingText,
            )
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.scrollview import MDScrollView

            KV = '''
            <SwipeCardContainer>:
                orientation: "vertical"
                adaptive_height: True


            <SwipeCardScrollView>

                SwipeCardContainer:
                    id: container


            <SwipeCardScreen>

                SwipeCardScrollView:
                    id: scroll_view
                    do_scroll_x: False
            '''


            class CardSwipe(MDCardSwipe):
                pass


            class SwipeCardContainer(MDBoxLayout):
                pass


            class SwipeCardScrollView(MDScrollView):
                pass


            class SwipeCardScreen(MDScreen):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    fake = Faker()

                    scroll_view = self.ids.scroll_view
                    container = scroll_view.ids.container

                    cards = []

                    for _ in range(20):
                        card = CardSwipe(
                            MDCardSwipeContainer(
                                MDListItem(
                                    MDListItemHeadlineText(
                                        text=fake.first_name(),
                                    ),
                                    MDListItemSupportingText(
                                        text=fake.last_name(),
                                    ),
                                    ripple_effect=False,
                                    divider=True,
                                ),
                            ),
                            MDCardSwipeLeftWidgets(
                                [
                                    MDIconButton(
                                        icon="heart-outline",
                                        theme_icon_color="Custom",
                                        icon_color="white",
                                    )
                                ],
                            ),
                            MDCardSwipeRightWidgets(
                                [
                                    MDIconButton(
                                        icon="plus",
                                        theme_icon_color="Custom",
                                        icon_color="white",
                                    )
                                ],
                            ),
                            bg_back_color=self.theme_cls.errorColor,
                        )
                        container.add_widget(card)
                        cards.append(card)

                    self.swipe_controller = SwipeController(
                        cards,
                        scrollview=scroll_view,
                    )


            class ChatListApp(MDApp):
                def build(self):
                    Builder.load_string(KV)
                    return SwipeCardScreen()


            if __name__ == "__main__":
                ChatListApp().run()

    .. tab:: Declarative Python styles

        .. code-block:: python

            from faker import Faker

            from kivymd.app import MDApp
            from kivymd.theming import ThemableBehavior
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import (
                MDCardSwipe,
                MDCardSwipeContainer,
                MDCardSwipeLeftWidgets,
                MDCardSwipeRightWidgets,
            )
            from kivymd.uix.controllers import SwipeController
            from kivymd.uix.list import (
                MDListItem,
                MDListItemHeadlineText,
                MDListItemSupportingText,
            )
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.scrollview import MDScrollView


            class CardSwipe(MDCardSwipe):
                def __init__(self, front_widget, **kwargs):
                    super().__init__(
                        MDCardSwipeContainer(
                            front_widget,
                        ),
                        MDCardSwipeLeftWidgets(
                            [
                                MDIconButton(
                                    icon="heart-outline",
                                    theme_icon_color="Custom",
                                    icon_color="white",
                                )
                            ],
                        ),
                        MDCardSwipeRightWidgets(
                            [
                                MDIconButton(
                                    icon="plus",
                                    theme_icon_color="Custom",
                                    icon_color="white",
                                )
                            ],
                        ),
                        **kwargs,
                    )


            class SwipeCardContainer(MDBoxLayout):
                def __init__(self, cards=None, **kwargs):
                    kwargs.setdefault("orientation", "vertical")
                    kwargs.setdefault("adaptive_height", True)
                    super().__init__(**kwargs)

                    self.cards: list[CardSwipe] = []

                    for card in cards or []:
                        self.cards.append(card)

                    self.widgets =self.cards


            class SwipeCardScrollView(ThemableBehavior, MDScrollView):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.do_scroll_x = False

                    fake = Faker()

                    self.container = SwipeCardContainer(
                        cards=[
                            CardSwipe(
                                front_widget=MDListItem(
                                    MDListItemHeadlineText(
                                        text=fake.first_name(),
                                    ),
                                    MDListItemSupportingText(
                                        text=fake.last_name(),
                                    ),
                                    ripple_effect=False,
                                    divider=True,
                                ),
                                bg_back_color=self.theme_cls.errorColor,
                            )
                            for _ in range(20)
                        ],
                    )
                    self.widgets = [
                        self.container,
                    ]

                @property
                def cards(self) -> list[CardSwipe]:
                    return self.container.cards


            class SwipeCardScreen(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.scroll_view = SwipeCardScrollView()
                    self.widgets = [
                        self.scroll_view,
                    ]

                    self.swipe_controller = SwipeController(
                        self.scroll_view.cards,
                        scrollview=self.scroll_view,
                    )


            class ChatListApp(MDApp):
                def build(self):
                    return SwipeCardScreen()


            if __name__ == "__main__":
                ChatListApp().run()

.. image:: https://github.com/HeaTTheatR/KivyMD-data/raw/master/gallery/kivymddoc/list-mdcard-swipe-example.gif
    :align: center

Binding a swipe to one of the sides of the screen
-------------------------------------------------

.. note::

    Depending on which widget is added to the card — :class:`~MDCardSwipeLeftWidgets`,
    :class:`~MDCardSwipeRightWidgets`, or both — it determines from which side
    the card can be swiped.

**Left side only**

.. code-block:: python

    MDCardSwipe(
        MDCardSwipeContainer(
            MDListItem(
                MDListItemHeadlineText(
                    text="Swipe Me",
                ),
                ripple_effect=False,
            ),
        ),
        MDCardSwipeLeftWidgets(
            [
                MDIconButton(
                    icon="heart-outline",
                ),
            ],
        ),
    )

**Right side only**

.. code-block:: python

    MDCardSwipe(
        MDCardSwipeContainer(
            MDListItem(
                MDListItemHeadlineText(
                    text="Swipe Me",
                ),
                ripple_effect=False,
            ),
        ),
        MDCardSwipeRightWidgets(
            [
                MDIconButton(
                    icon="heart-outline",
                ),
            ],
        ),
    )

**Both left and right**

.. code-block:: python

    MDCardSwipe(
        MDCardSwipeContainer(
            MDListItem(
                MDListItemHeadlineText(
                    text="Swipe Me",
                ),
                ripple_effect=False,
            ),
        ),
        MDCardSwipeLeftWidgets(
            [
                MDIconButton(
                    icon="heart-outline",
                ),
            ],
        ),
        MDCardSwipeRightWidgets(
            [
                MDIconButton(
                    icon="plus",
                ),
            ],
        ),
    )

Swipe events
------------

The following events are provided:

- on_swipe_right_complete
- on_swipe_left_complete
- on_swipe_right_progress
- on_swipe_left_progress

..code-block:: python

    def on_swipe_right_complete(self, instance: MDCardSwipe):
        print(instance)

    def on_swipe_left_complete(self, instance: MDCardSwipe):
        print(instance)

    def on_swipe_right_progress(self, instance: MDCardSwipe, progress: float):
        print(instance, float)

    def on_swipe_left_progress(self, instance: MDCardSwipe, progress: float):
        print(instance, float)

    MDCardSwipe(
        [...]

        on_swipe_right_complete=self.on_swipe_right_complete,
        on_swipe_left_complete=self.on_swipe_left_complete,
        on_swipe_right_progress=self.on_swipe_right_progress,
        on_swipe_left_progress=self.on_swipe_left_progress,
    )

Using with RecycleView
----------------------

..code-block:: python

    from faker import Faker

    from kivy.metrics import dp
    from kivy.properties import StringProperty
    from kivy.uix.recycleboxlayout import RecycleBoxLayout
    from kivy.uix.recycleview import RecycleView
    from kivy.uix.recycleview.views import RecycleDataViewBehavior

    from kivymd.app import MDApp
    from kivymd.theming import ThemableBehavior
    from kivymd.uix.button import MDIconButton
    from kivymd.uix.card import (
        MDCardSwipe,
        MDCardSwipeContainer,
        MDCardSwipeLeftWidgets,
        MDCardSwipeRightWidgets,
    )
    from kivymd.uix.controllers import SwipeController
    from kivymd.uix.list import MDListItem, MDListItemHeadlineText
    from kivymd.uix.screen import MDScreen


    class SwipeChatRow(RecycleDataViewBehavior, MDCardSwipe, ThemableBehavior):
        chat_name = StringProperty("")

        def __init__(self, **kwargs):
            self._headline = MDListItemHeadlineText(text="")
            front = MDListItem(
                self._headline,
                ripple_effect=False,
                divider=True,
            )

            self._left_icon_btn = MDIconButton(
                icon="heart-outline",
                theme_icon_color="Custom",
                icon_color="white",
            )
            self._right_icon_btn = MDIconButton(
                icon="plus",
                theme_icon_color="Custom",
                icon_color="white",
            )

            self._all_side_widgets = [
                self._left_icon_btn,
                self._right_icon_btn,
            ]

            super().__init__(
                MDCardSwipeContainer(front),
                MDCardSwipeLeftWidgets([self._left_icon_btn]),
                MDCardSwipeRightWidgets([self._right_icon_btn]),
                slot_width=dp(88),
                **kwargs,
            )
            self.bg_back_color = self.theme_cls.errorColor

            for w in self._all_side_widgets:
                w.opacity = 0.2

            self.bind(open_progress=self._on_row_open_progress)
            self.bind(on_swipe_left_complete=self._handle_left_complete)

        def refresh_view_attrs(self, rv, index, data):
            self.index = index
            self.chat_name = data.get("text", "")
            self._headline.text = self.chat_name

            if "bg_back_color" in data:
                self.bg_back_color = data["bg_back_color"]
            elif "bg_color" in data:
                self.bg_back_color = data["bg_color"]

            self._max_swipe_left = self._slot_w * len(self.right_widgets)
            self._max_swipe_right = self._slot_w * len(self.left_widgets)
            self._left_completed = False
            self._right_completed = False

            self.size_hint = (1, None)
            self.height = dp(74)

            self._cancel_timers()
            self.swipe_offset = 0.0
            self.open_progress = 0.0
            self._on_row_open_progress(self, 0.0)
            self.layout()

            return super().refresh_view_attrs(rv, index, data)

        def _handle_left_complete(self, *_):
            print(f"[{self.chat_name}] Swipe left completed ")

        def _on_row_open_progress(self, instance, value):
            p = max(0.0, min(1.0, float(value)))
            opacity_val = 0.2 + 0.8 * p

            for w in self.left_widgets + self.right_widgets:
                w.opacity = opacity_val


    class ChatRecycleView(RecycleView):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)

            layout = RecycleBoxLayout(
                default_size=(None, dp(74)),
                default_size_hint=(1, None),
                size_hint=(1, None),
                orientation="vertical",
            )
            layout.bind(minimum_height=layout.setter("height"))

            self.add_widget(layout)
            self.layout_manager = layout
            self.viewclass = SwipeChatRow


    class ChatListApp(MDApp):
        def build(self):
            screen = MDScreen()
            rv = ChatRecycleView()
            fake = Faker()

            rv.data = [
                {
                    "text": fake.name(),
                    "bg_back_color": self.theme_cls.errorColor,
                    "on_swipe_right_complete": self.on_swipe_right_complete,
                    "on_swipe_right_progress": self.on_swipe_right_progress,
                }
                for _ in range(100)
            ]

            screen.add_widget(rv)

            self.swipe_controller = SwipeController(
                rv.layout_manager.children, scrollview=rv, mode="both"
            )

            return screen

        def on_swipe_right_progress(self, *args):
            print(args)

        def on_swipe_right_complete(self, *args):
            print(args)


    if __name__ == "__main__":
        ChatListApp().run()


API break
=========

2.0.0 version
-------------

.. tabs::

    .. tab:: Declarative KV and imperative Python styles

        .. code-block:: python

            from kivy.lang import Builder
            from kivy.properties import StringProperty

            from kivymd.app import MDApp
            from kivymd.uix.card import MDCardSwipe

            KV = '''
            <SwipeToDeleteItem>:
                size_hint_y: None
                height: content.height

                MDCardSwipeLayerBox:
                    padding: "8dp"

                    MDIconButton:
                        icon: "trash-can"
                        pos_hint: {"center_y": .5}
                        on_release: app.remove_item(root)

                MDCardSwipeFrontBox:

                    MDListItem:
                        id: content
                        ripple_effect: False

                        MDListItemSupportingText
                            text: root.text


            MDScreen:

                MDScrollView:

                    MDList:
                        id: md_list
                        padding: 0
            '''


            class SwipeToDeleteItem(MDCardSwipe):
                text = StringProperty()


            class Example(MDApp):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.theme_cls.theme_style = "Dark"
                    self.theme_cls.primary_palette = "Orange"
                    self.screen = Builder.load_string(KV)

                def build(self):
                    return self.screen

                def remove_item(self, instance):
                    self.screen.ids.md_list.remove_widget(instance)

                def on_start(self):
                    for i in range(20):
                        self.screen.ids.md_list.add_widget(
                            SwipeToDeleteItem(text=f"One-line item {i}")
                        )


            Example().run()

    .. tab:: Declarative python styles

        .. code-block:: python

            from kivy.properties import StringProperty

            from kivymd.app import MDApp
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import (
                MDCardSwipe, MDCardSwipeLayerBox, MDCardSwipeFrontBox
            )
            from kivymd.uix.list import MDList, MDListItem, MDListItemSupportingText
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.scrollview import MDScrollView


            class SwipeToDeleteItem(MDCardSwipe):
                text = StringProperty()


            class Example(MDApp):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.theme_cls.theme_style = "Dark"
                    self.theme_cls.primary_palette = "Orange"

                def build(self):
                    return (
                        MDScreen(
                            MDScrollView(
                                MDList(
                                    id="md_list",
                                    padding=10,
                                )
                            )
                        )
                    )

                def remove_item(self, instance):
                    self.root.get_ids().md_list.remove_widget(instance)

                def on_start(self):
                    for i in range(20):
                        swipe_to_delete_item = SwipeToDeleteItem(
                            MDCardSwipeLayerBox(
                                MDIconButton(
                                    id="trash_can",
                                    icon="trash-can",
                                    pos_hint={"center_y": 0.5},
                                ),
                            ),
                            MDCardSwipeFrontBox(
                                MDListItem(
                                    MDListItemSupportingText(
                                        text=f"One-line item {i}",
                                    ),
                                    id="content",
                                    ripple_effect=False,
                                ),
                            ),
                            size_hint_y=None,
                        )
                        trash_can = swipe_to_delete_item.get_ids().trash_can
                        trash_can.bind(
                            on_release=lambda x, touch, y=swipe_to_delete_item: self.remove_item(y)
                        )
                        self.root.get_ids().md_list.add_widget(swipe_to_delete_item)
                        swipe_to_delete_item.height = swipe_to_delete_item.get_ids().content.height


            Example().run()

3.0.0 version
-------------

.. tabs::

    .. tab:: Declarative KV and imperative Python styles

        .. code-block:: python

            from faker import Faker

            from kivy.lang import Builder

            from kivymd.app import MDApp
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import (
                MDCardSwipe,
                MDCardSwipeContainer,
                MDCardSwipeLeftWidgets,
                MDCardSwipeRightWidgets,
            )
            from kivymd.uix.controllers import SwipeController
            from kivymd.uix.list import (
                MDListItem,
                MDListItemHeadlineText,
                MDListItemSupportingText,
            )
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.scrollview import MDScrollView

            KV = '''
            <SwipeCardContainer>:
                orientation: "vertical"
                adaptive_height: True


            <SwipeCardScrollView>

                SwipeCardContainer:
                    id: container


            <SwipeCardScreen>

                SwipeCardScrollView:
                    id: scroll_view
                    do_scroll_x: False
            '''


            class CardSwipe(MDCardSwipe):
                pass


            class SwipeCardContainer(MDBoxLayout):
                pass


            class SwipeCardScrollView(MDScrollView):
                pass


            class SwipeCardScreen(MDScreen):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

                    fake = Faker()

                    scroll_view = self.ids.scroll_view
                    container = scroll_view.ids.container

                    cards = []

                    for _ in range(20):
                        card = CardSwipe(
                            MDCardSwipeContainer(
                                MDListItem(
                                    MDListItemHeadlineText(
                                        text=fake.first_name(),
                                    ),
                                    MDListItemSupportingText(
                                        text=fake.last_name(),
                                    ),
                                    ripple_effect=False,
                                    divider=True,
                                ),
                            ),
                            MDCardSwipeLeftWidgets(
                                [
                                    MDIconButton(
                                        icon="heart-outline",
                                        theme_icon_color="Custom",
                                        icon_color="white",
                                    )
                                ],
                            ),
                            MDCardSwipeRightWidgets(
                                [
                                    MDIconButton(
                                        icon="plus",
                                        theme_icon_color="Custom",
                                        icon_color="white",
                                    )
                                ],
                            ),
                            bg_back_color=self.theme_cls.errorColor,
                        )
                        container.add_widget(card)
                        cards.append(card)

                    self.swipe_controller = SwipeController(
                        cards,
                        scrollview=scroll_view,
                    )


            class ChatListApp(MDApp):
                def build(self):
                    Builder.load_string(KV)
                    return SwipeCardScreen()


            if __name__ == "__main__":
                ChatListApp().run()

    .. tab:: Declarative Python styles

        .. code-block:: python

            from faker import Faker

            from kivymd.app import MDApp
            from kivymd.theming import ThemableBehavior
            from kivymd.uix.boxlayout import MDBoxLayout
            from kivymd.uix.button import MDIconButton
            from kivymd.uix.card import (
                MDCardSwipe,
                MDCardSwipeContainer,
                MDCardSwipeLeftWidgets,
                MDCardSwipeRightWidgets,
            )
            from kivymd.uix.controllers import SwipeController
            from kivymd.uix.list import (
                MDListItem,
                MDListItemHeadlineText,
                MDListItemSupportingText,
            )
            from kivymd.uix.screen import MDScreen
            from kivymd.uix.scrollview import MDScrollView


            class CardSwipe(MDCardSwipe):
                def __init__(self, front_widget, **kwargs):
                    super().__init__(
                        MDCardSwipeContainer(
                            front_widget,
                        ),
                        MDCardSwipeLeftWidgets(
                            [
                                MDIconButton(
                                    icon="heart-outline",
                                    theme_icon_color="Custom",
                                    icon_color="white",
                                )
                            ],
                        ),
                        MDCardSwipeRightWidgets(
                            [
                                MDIconButton(
                                    icon="plus",
                                    theme_icon_color="Custom",
                                    icon_color="white",
                                )
                            ],
                        ),
                        **kwargs,
                    )


            class SwipeCardContainer(MDBoxLayout):
                def __init__(self, cards=None, **kwargs):
                    kwargs.setdefault("orientation", "vertical")
                    kwargs.setdefault("adaptive_height", True)
                    super().__init__(**kwargs)

                    self.cards: list[CardSwipe] = []

                    for card in cards or []:
                        self.cards.append(card)

                    self.widgets =self.cards


            class SwipeCardScrollView(ThemableBehavior, MDScrollView):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.do_scroll_x = False

                    fake = Faker()

                    self.container = SwipeCardContainer(
                        cards=[
                            CardSwipe(
                                front_widget=MDListItem(
                                    MDListItemHeadlineText(
                                        text=fake.first_name(),
                                    ),
                                    MDListItemSupportingText(
                                        text=fake.last_name(),
                                    ),
                                    ripple_effect=False,
                                    divider=True,
                                ),
                                bg_back_color=self.theme_cls.errorColor,
                            )
                            for _ in range(20)
                        ],
                    )
                    self.widgets = [
                        self.container,
                    ]

                @property
                def cards(self) -> list[CardSwipe]:
                    return self.container.cards


            class SwipeCardScreen(MDScreen):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)

                    self.scroll_view = SwipeCardScrollView()
                    self.widgets = [
                        self.scroll_view,
                    ]

                    self.swipe_controller = SwipeController(
                        self.scroll_view.cards,
                        scrollview=self.scroll_view,
                    )


            class ChatListApp(MDApp):
                def build(self):
                    return SwipeCardScreen()


            if __name__ == "__main__":
                ChatListApp().run()
"""

from __future__ import annotations

__all__ = (
    "MDCard",
    "MDCardSwipe",
    "MDCardSwipeContainer",
    "MDCardSwipeLeftWidgets",
    "MDCardSwipeRightWidgets",
    "MDCardSwipeFrontBox",
    "MDCardSwipeLayerBox",
)

import os

from kivy import Logger
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    ColorProperty,
    NumericProperty,
    OptionProperty,
    StringProperty,
    VariableListProperty,
)
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout

from kivymd import uix_path
from kivymd.theming import ThemableBehavior
from kivymd.uix import MDAdaptiveWidget
from kivymd.uix.behaviors import (
    BackgroundColorBehavior,
    DeclarativeBehavior,
    ElevationBehavior,
    RippleBehavior,
)
from kivymd.uix.behaviors.state_layer_behavior import StateLayerBehavior
from kivymd.uix.boxlayout import MDBoxLayout

with open(
    os.path.join(uix_path, "card", "card.kv"), encoding="utf-8"
) as kv_file:
    Builder.load_string(kv_file.read(), filename="MDCard.kv")


class MDCard(
    DeclarativeBehavior,
    MDAdaptiveWidget,
    ThemableBehavior,
    BackgroundColorBehavior,
    ElevationBehavior,
    RippleBehavior,
    StateLayerBehavior,
    ButtonBehavior,
    BoxLayout,
):
    """
    Card class.

    For more information, see in the
    :class:`~kivymd.uix.behaviors.declarative_behavior.DeclarativeBehavior` and
    :class:`~kivymd.uix.MDAdaptiveWidget` and
    :class:`~kivymd.theming.ThemableBehavior` and
    :class:`~kivymd.uix.behaviors.backgroundcolor_behavior.BackgroundColorBehavior` and
    :class:`~kivymd.uix.behaviors.elevation.ElevationBehavior` and
    :class:`~kivymd.uix.behaviors.ripple_behavior.RippleBehavior` and
    :class:`~kivymd.uix.behaviors.state_layer_behavior.StateLayerBehavior` and
    :class:`~kivy.uix.behaviors.ButtonBehavior` and
    :class:`~kivy.uix.boxlayout.BoxLayout` and
    classes documentation.
    """

    ripple_behavior = BooleanProperty(False)
    """
    Use ripple effect for card.

    :attr:`ripple_behavior` is a :class:`~kivy.properties.BooleanProperty`
    and defaults to `False`.
    """

    radius = VariableListProperty([dp(16), dp(16), dp(16), dp(16)])
    """
    Card radius by default.

    .. versionadded:: 1.0.0

    :attr:`radius` is an :class:`~kivy.properties.VariableListProperty`
    and defaults to `[dp(16), dp(16), dp(16), dp(16)]`.
    """

    style = OptionProperty("filled", options=("filled", "elevated", "outlined"))
    """
    Card type.

    .. versionadded:: 1.0.0

    Available options are: 'filled', 'elevated', 'outlined'.

    :attr:`style` is an :class:`~kivy.properties.OptionProperty`
    and defaults to `None`.
    """

    md_bg_color_disabled = ColorProperty(None)
    """
    The background color in (r, g, b, a) or string format of the card when
    the card is disabled.

    :attr:`md_bg_color_disabled` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `None`.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        Clock.schedule_once(
            lambda x: self.on_ripple_behavior(0, self.ripple_behavior)
        )

    def on_press(self, *args) -> None:
        """Fired when the button is pressed."""

        self._on_press(args)

    def on_release(self, *args) -> None:
        """
        Fired when the button is released
        (i.e. the touch/click that pressed the button goes away).
        """

        self._on_release(args)

    def on_ripple_behavior(self, interval: int | float, value: bool) -> None:
        """Fired when the :attr:`ripple_behavior` value changes."""

        self.ripple_effect = not self.ripple_effect

    def set_properties_widget(self) -> None:
        """Fired `on_release/on_press/on_enter/on_leave` events."""

        super().set_properties_widget()

        if not self.disabled:
            if self._state == self.state_hover and self.focus_behavior:
                self._elevation_level = self.elevation_level
                self._shadow_softness = self.shadow_softness
                self._bg_color = self.md_bg_color

                if self.style in ["filled", "outlined"]:
                    if self.theme_elevation_level == "Primary":
                        self.elevation_level = 0
                    if self.theme_shadow_softness == "Primary":
                        self.shadow_softness = 0
                else:
                    if self.theme_elevation_level == "Primary":
                        self.elevation_level = 2
                    if self.theme_shadow_softness == "Primary":
                        self.shadow_softness = dp(4)
                    if self.theme_shadow_offset == "Primary":
                        self.shadow_offset = [0, -2]
            elif self._state == self.state_press:
                if self.theme_elevation_level == "Primary":
                    self.elevation_level = 1
                if self.theme_shadow_softness == "Primary":
                    self.shadow_softness = 0
            elif not self._state:
                if self.theme_elevation_level == "Primary":
                    self.elevation_level = 1
                if self.theme_shadow_softness == "Primary":
                    self.shadow_softness = 0
                if self.theme_shadow_offset == "Primary":
                    self.shadow_offset = [0, -2]

                self.md_bg_color = self._bg_color


class MDCardSwipeContainer:
    """
    Container for the front widget of :class:`~MDCardSwipe`.

    ..versionadded:: 3.0.0
    """

    def __init__(self, widget):
        self.widget = widget


class MDCardSwipeLeftWidgets:
    """
    Widgets for left action widgets of :class:`~MDCardSwipe`.

    ..versionadded:: 3.0.0
    """

    def __init__(self, widgets=None):
        self.widgets = list(widgets or [])


class MDCardSwipeRightWidgets:
    """
    Widgets for right action widgets of :class:`~MDCardSwipe`.

    ..versionadded:: 3.0.0
    """

    def __init__(self, widgets=None):
        self.widgets = list(widgets or [])


class MDCardSwipe(FloatLayout):
    """
    Card swipe class.

    For more information, see in the
    :class:`~kivy.uix.floatlayout.FloatLayout` class documentation.

    :Events:
        :attr:`on_swipe_complete`

        ..deprecated:: 3.0.0

    :Events:
        :attr:`on_swipe_right_complete`
        :attr:`on_swipe_left_complete`
        :attr:`on_swipe_right_progress`
        :attr:`on_swipe_left_progress`

        ..versionadded:: 3.0.0
    """

    __events__ = (
        "on_swipe_right_complete",
        "on_swipe_left_complete",
        "on_swipe_right_progress",
        "on_swipe_left_progress",
    )

    bg_back_color = ColorProperty([0, 0, 0, 0])
    """
    Background color of the card swipe area.

    ..versionadded:: 3.0.0

    :attr:`bg_color` is a :class:`~kivy.properties.ColorProperty`
    and defaults to `(0.0, 0.16, 0.20, 1)`.
    """

    swipe_offset = NumericProperty(0.0)
    """
    Current horizontal displacement of the front layer in pixels.

    :attr:`swipe_offset` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0.0`.
    """

    open_progress = NumericProperty(0.0)
    """
    Percent of visible part of side panel. The percent is specified as a
    floating point number in the range 0-1. 0.0 if panel is closed and 1.0 if
    panel is opened.

    :attr:`open_progress` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0.0`.
    """

    opening_transition = StringProperty("out_cubic")
    """
    The name of the animation transition type to use when animating to
    the :attr:`state` `'opened'`.

    :attr:`opening_transition` is a :class:`~kivy.properties.StringProperty`
    and defaults to `'out_cubic'`.
    """

    closing_transition = StringProperty("out_sine")
    """
    The name of the animation transition type to use when animating to
    the :attr:`state` 'closed'.

    :attr:`closing_transition` is a :class:`~kivy.properties.StringProperty`
    and defaults to `'out_sine'`.
    """

    closing_interval = NumericProperty(0)
    """
    Interval for closing the front layer.

    .. versionadded:: 1.1.0

    :attr:`closing_interval` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0`.
    """

    opening_interval = NumericProperty(0)
    """
    Interval for opening the front layer.

    ..versionadded:: 3.0.0

    :attr:`opening_interval` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0`.
    """

    opening_time = NumericProperty(0.2)
    """
    The time taken for the card to slide to the :attr:`state` `'open'`.

    :attr:`opening_time` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0.2`.
    """

    closing_time = NumericProperty(0.16)
    """
    The time taken for the card to slide to the :attr:`state` `'closed'`.

    ..versionadded:: 3.0.0

    :attr:`closing_time` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0.16`.
    """

    anchor = OptionProperty("left", options=("left", "right"), deprecated=True)
    """
    Anchoring screen edge for card. Available options are: `'left'`, `'right'`.

    ..deprecated:: 3.0.0

    :attr:`anchor` is a :class:`~kivy.properties.OptionProperty`
    and defaults to `left`.
    """

    swipe_distance = NumericProperty(50, deprecated=True)
    """
    The distance of the swipe with which the movement of navigation drawer
    begins.

    ..deprecated:: 3.0.0

    :attr:`swipe_distance` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `50`.
    """

    max_swipe_x = NumericProperty(0.3, deprecated=True)
    """
    If, after the events of :attr:`~on_touch_up` card position exceeds this
    value - will automatically execute the method :attr:`~open_card`,
    and if not - will automatically be :attr:`~close_card` method.

    ..deprecated:: 3.0.0

    :attr:`max_swipe_x` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `0.3`.
    """

    max_opened_x = NumericProperty("100dp", deprecated=True)
    """
    The value of the position the card shifts to when :attr:`~type_swipe`
    s set to `'hand'`.

    ..deprecated:: 3.0.0

    :attr:`max_opened_x` is a :class:`~kivy.properties.NumericProperty`
    and defaults to `100dp`.
    """

    type_swipe = OptionProperty(
        "hand", options=("auto", "hand"), deprecated=True
    )
    """
    Type of card opening when swipe. Shift the card to the edge or to
    a set position :attr:`~max_opened_x`. Available options are:
    `'auto'`, `'hand'`.

    ..deprecated:: 3.0.0

    :attr:`type_swipe` is a :class:`~kivy.properties.OptionProperty`
    and defaults to `auto`.
    """

    def __init__(self, *children, slot_width=dp(84), **kwargs):
        kwargs.setdefault("size_hint", (1, None))
        kwargs.setdefault("height", dp(74))

        self._slot_w = slot_width
        self._max_swipe_left = 0
        self._max_swipe_right = 0
        self._left_completed = False
        self._right_completed = False
        self._open_clock = None
        self._close_clock = None

        self.left_widgets = []
        self.right_widgets = []
        self.front = None

        super().__init__(**kwargs)

        with self.canvas.before:
            from kivy.graphics import Color, Rectangle

            self._bg_back_color = Color(*self.bg_back_color)
            self._bg_back_rect = Rectangle(pos=self.pos, size=self.size)

        self.bind(bg_back_color=self._update_bg_back_color)

        # Unpack the wrappers: add the left/right action widgets immediately,
        # but only remember the front widget — we'll add it last so that it
        # ends up on top in the FloatLayout.
        front_widget = None

        for child in children:
            if isinstance(child, MDCardSwipeContainer):
                front_widget = child.widget
            elif isinstance(child, MDCardSwipeLeftWidgets):
                for w in child.widgets:
                    self.left_widgets.append(w)
                    super().add_widget(w)
            elif isinstance(child, MDCardSwipeRightWidgets):
                for w in child.widgets:
                    self.right_widgets.append(w)
                    super().add_widget(w)
            else:
                raise TypeError(
                    f"Unsupported child for MDCardSwipe: {type(child)!r}"
                )

        if front_widget is None:
            raise ValueError(
                "MDCardSwipe requires an MDCardSwipeContainer child."
            )

        # Add the front last so that it is on top.
        self.front = front_widget

        super().add_widget(self.front)

        self._max_swipe_left = self._slot_w * len(self.right_widgets)
        self._max_swipe_right = self._slot_w * len(self.left_widgets)

        self.bind(
            pos=self.layout,
            size=self.layout,
            swipe_offset=self._on_swipe_offset_changed,
        )

        self.layout()

    def add_widget(self, widget, *args, **kwargs):
        """
        Route marker containers to the proper slots of the card swipe.

        ``MDCardSwipeContainer`` sets the front layer,
        ``MDCardSwipeLeftWidgets`` / ``MDCardSwipeRightWidgets`` populate
        the left and right action widget lists respectively.
        """

        if isinstance(widget, MDCardSwipeContainer):
            self.front = widget.widget

            return super().add_widget(self.front, *args, **kwargs)

        if isinstance(widget, MDCardSwipeLeftWidgets):
            for w in widget.widgets:
                self.left_widgets.append(w)
                super().add_widget(w, *args, **kwargs)

            return

        if isinstance(widget, MDCardSwipeRightWidgets):
            for w in widget.widgets:
                self.right_widgets.append(w)
                super().add_widget(w, *args, **kwargs)

            return

        return super().add_widget(widget, *args, **kwargs)

    def on_swipe_right_complete(self, *args) -> None:
        """Default handler for the ``on_swipe_right_complete`` event."""

    def on_swipe_left_complete(self, *args) -> None:
        """Default handler for the ``on_swipe_left_complete`` event."""

    def on_swipe_right_progress(self, progress) -> None:
        """Default handler for the ``on_swipe_right_progress`` event."""

    def on_swipe_left_progress(self, progress) -> None:
        """Default handler for the ``on_swipe_left_progress`` event."""

    def layout(self, *args) -> None:
        """Position side action widgets and the shifted front layer."""

        if hasattr(self, "_bg_back_rect"):
            self._bg_back_rect.pos = self.pos
            self._bg_back_rect.size = self.size

        r_start_x = (self.x + self.width) - self._max_swipe_left

        for idx, w in enumerate(self.right_widgets):
            slot_x = r_start_x + idx * self._slot_w
            self._place_widget(w, slot_x, self.y, self._slot_w, self.height)

        for idx, w in enumerate(self.left_widgets):
            slot_x = self.x + idx * self._slot_w
            self._place_widget(w, slot_x, self.y, self._slot_w, self.height)

        if self.front is not None:
            self.front.size_hint = (None, None)
            self.front.size = self.size
            self.front.pos = (self.x - self.swipe_offset, self.y)

    def animate_swipe(
        self,
        target,
        allow_left=True,
        allow_right=True,
        duration=None,
        transition=None,
        interval=None,
    ) -> None:
        """
        Animate :attr:`swipe_offset` toward ``target`` with optional delay.
        """

        self._cancel_timers()

        clamped = self._clamp(
            target, allow_left=allow_left, allow_right=allow_right
        )
        is_closing = abs(clamped) < abs(self.swipe_offset)

        if duration is None:
            duration = self.closing_time if is_closing else self.opening_time

        if transition is None:
            transition = (
                self.closing_transition
                if is_closing
                else self.opening_transition
            )

        if is_closing:
            delay = self.closing_interval if interval is None else interval
        else:
            delay = self.opening_interval if interval is None else interval

        if delay and delay > 0:
            timer = Clock.schedule_once(
                lambda dt: self._run_swipe_anim(clamped, duration, transition),
                delay,
            )
            if is_closing:
                self._close_clock = timer
            else:
                self._open_clock = timer
        else:
            self._run_swipe_anim(clamped, duration, transition)

    def close_swipe(self, duration=None, interval=None) -> None:
        """
        Animate the card back to the closed position (`swipe_offset = 0.0`).
        """

        self._cancel_timers()

        close_dur = self.closing_time if duration is None else duration
        delay = self.closing_interval if interval is None else interval

        if delay and delay > 0:
            self._close_clock = Clock.schedule_once(
                lambda dt: self._run_swipe_anim(
                    0.0, duration=close_dur, transition=self.closing_transition
                ),
                delay,
            )
        else:
            self._run_swipe_anim(
                0.0, duration=close_dur, transition=self.closing_transition
            )

    def get_visible_widgets(self) -> list:
        """Return action widgets currently revealed by the swipe offset."""

        if self.swipe_offset > dp(10):
            return self.right_widgets
        if self.swipe_offset < -dp(10):
            return self.left_widgets

        return []

    def set_swipe(self, value, allow_left=True, allow_right=True) -> None:
        """
        Set :attr:`swipe_offset` immediately after canceling active motion.
        """

        self._cancel_timers()
        Animation.cancel_all(self, "swipe_offset")
        self.swipe_offset = self._clamp(
            value, allow_left=allow_left, allow_right=allow_right
        )

    @staticmethod
    def _place_widget(widget, slot_x, slot_y, slot_w, slot_h) -> None:
        """Center a widget inside its action slot bounds."""

        widget.pos = (
            slot_x + (slot_w - widget.width) / 2,
            slot_y + (slot_h - widget.height) / 2,
        )

    def _clamp(self, value, allow_left=True, allow_right=True) -> float:
        """Clamp a swipe offset within allowed left and right bounds."""

        min_val = -self._max_swipe_right if allow_right else 0.0
        max_val = self._max_swipe_left if allow_left else 0.0

        return max(min_val, min(max_val, value))

    def _update_bg_back_color(self, instance, value) -> None:
        """Synchronize the background canvas color with :attr:`bg_back_color`."""

        if hasattr(self, "_bg_back_color") and value is not None:
            self._bg_back_color.rgba = value

    def _run_swipe_anim(self, clamped, duration, transition) -> None:
        """Run an animation of :attr:`swipe_offset` to ``clamped``."""

        Animation.cancel_all(self, "swipe_offset")

        if abs(self.swipe_offset - clamped) < 0.5:
            self.swipe_offset = clamped

            return

        anim = Animation(
            swipe_offset=clamped, duration=duration, transition=transition
        )
        anim.start(self)

    @property
    def _swipe(self) -> float:
        """Return the current :attr:`swipe_offset` value."""

        return self.swipe_offset

    def _cancel_timers(self) -> None:
        """Cancel scheduled opening and closing animation timers."""

        if self._open_clock:
            self._open_clock.cancel()
            self._open_clock = None

        if self._close_clock:
            self._close_clock.cancel()
            self._close_clock = None

    def _update_open_progress(self, value) -> None:
        """Update :attr:`open_progress` from the current swipe offset."""

        max_bound = self._max_swipe_left if value > 0 else self._max_swipe_right

        if max_bound > 0:
            self.open_progress = max(0.0, min(1.0, abs(value) / max_bound))
        else:
            self.open_progress = 0.0

    def _on_swipe_offset_changed(self, instance, value) -> None:
        """
        Update layout, open progress, and swipe progress/completion events.
        """

        self.layout()
        self._update_open_progress(value)

        # Left swipe.
        if self._max_swipe_left > 0:
            left_prog = max(0.0, min(1.0, value / self._max_swipe_left))

            if value >= 0:
                self.dispatch("on_swipe_left_progress", left_prog)
            if left_prog >= 0.999 and not self._left_completed:
                self._left_completed = True
                self.dispatch("on_swipe_left_complete")
            elif left_prog < 0.95:
                self._left_completed = False

        # Right swipe.
        if self._max_swipe_right > 0:
            right_prog = max(0.0, min(1.0, -value / self._max_swipe_right))

            if value <= 0:
                self.dispatch("on_swipe_right_progress", right_prog)
            if right_prog >= 0.999 and not self._right_completed:
                self._right_completed = True
                self.dispatch("on_swipe_right_complete")
            elif right_prog < 0.95:
                self._right_completed = False


class MDCardSwipeFrontBox(MDCard):
    """
    Card swipe front box.

    For more information, see in the :class:`~MDCard` class documentation.

    ..deprecated:: 3.0.0
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        Logger.warning(
            "KivyMD: Do not use more "
            "`MDCardSwipeFrontBox` class. "
            "See https://kivymd.readthedocs.io/en/latest/components/card/#api-break page"
        )


class MDCardSwipeLayerBox(MDBoxLayout):
    """
    Card swipe back box.

    For more information, see in the :class:`~kivymd.uix.boxlayout.MDBoxLayout`
    class documentation.

    ..deprecated:: 3.0.0
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        Logger.warning(
            "KivyMD: Do not use more "
            "`MDCardSwipeLayerBox` class. "
            "See https://kivymd.readthedocs.io/en/latest/components/card/#api-break page"
        )
