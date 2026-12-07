from faker import Faker
from kivy.graphics import PushMatrix, Scale, PopMatrix
from kivy.metrics import dp
from kivy.properties import StringProperty
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleview.views import RecycleDataViewBehavior

from kivymd.app import MDApp
from kivymd.theming import ThemableBehavior
from kivymd.uix.button import MDIconButton
from kivymd.uix.card import MDCardSwipe
from kivymd.uix.controllers import SwipeController
from kivymd.uix.list import MDListItemHeadlineText, MDListItem
from kivymd.uix.screen import MDScreen


class SwipeChatRow(RecycleDataViewBehavior, ThemableBehavior, MDCardSwipe):
    chat_name = StringProperty("")

    def __init__(self, **kwargs):
        self._headline = MDListItemHeadlineText(text="")
        front = MDListItem(
            self._headline,
            ripple_effect=False,
        )

        self._left_icon_btn = MDIconButton(icon="heart-outline")
        self._right_icon_btn = MDIconButton(icon="plus")

        self._all_side_widgets = [
            self._left_icon_btn,
            self._right_icon_btn,
        ]

        super().__init__(
            front_widget=front,
            left_widgets=[self._left_icon_btn],
            right_widgets=[self._right_icon_btn],
            slot_width=dp(88),
            **kwargs,
        )
        self.bg_back_color = self.theme_cls.errorColor

        front_idx = self.children.index(self.front) if self.front in self.children else 0

        for lbl in (self._left_label, self._right_label):
            if lbl not in self.children:
                self.add_widget(lbl, index=front_idx + 1)

        self.bg_color = self.theme_cls.errorColor

        self._setup_action_animations(self._all_side_widgets)

        self.bind(open_progress=self._on_row_open_progress)
        self.bind(on_swipe_left_complete=self._handle_left_complete)

    def refresh_view_attrs(self, rv, index, data):
        self.index = index
        self.chat_name = data.get("text", "")
        self._headline.text = self.chat_name

        if "bg_color" in data:
            self.bg_color = data["bg_color"]

        self.left_widgets = [self._left_icon_btn]
        self.right_widgets = [self._right_icon_btn]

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
        print(f"[{self.chat_name}] свайп влево завершён")

    def _on_row_open_progress(self, instance, value):
        active_widgets = self.left_widgets + self.right_widgets
        self._apply_progress(active_widgets, value)

    @staticmethod
    def _setup_action_animations(widgets):
        for w in widgets:
            with w.canvas.before:
                PushMatrix()
                scale = Scale(0.7, 0.7, 1.0)
            with w.canvas.after:
                PopMatrix()

            w._swipe_scale = scale
            w.opacity = 0.2

            def _sync_origin(widget, *_):
                widget._swipe_scale.origin = widget.center

            w.bind(pos=_sync_origin, size=_sync_origin)

    @staticmethod
    def _apply_progress(widgets, progress):
        p = max(0.0, min(1.0, float(progress)))
        scale_val = 0.7 + 0.3 * p
        opacity_val = 0.2 + 0.8 * p

        for w in widgets:
            w.opacity = opacity_val

            if hasattr(w, "_swipe_scale"):
                w._swipe_scale.origin = w.center
                w._swipe_scale.x = scale_val
                w._swipe_scale.y = scale_val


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
                "bg_color": self.theme_cls.errorColor,
                "on_swipe_right_complete": self.on_swipe_right_complete,
                "on_swipe_right_progress": self.on_swipe_right_progress,
            }
            for idx in range(100)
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
