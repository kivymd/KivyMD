from typing import Optional

from kivy.animation import Animation
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.widget import Widget


class SwipeController:
    """
    Coordinates horizontal swipe gestures and action taps across
    :class:`MDCardSwipe` instances inside a
    :class:`~kivy.uix.scrollview.ScrollView`.

    ``mode`` supports ``"both"`` (left and right swipes), ``"left"`` (left
    swipe only), and ``"right"`` (right swipe only).

    ..versionadded:: 3.0.0
    """

    def __init__(self, cards, scrollview=None, mode="both"):
        self.cards = cards
        self.scrollview = scrollview
        self.mode = mode
        self.active = {}

        Window.bind(
            on_touch_down=self.on_down,
            on_touch_move=self.on_move,
            on_touch_up=self.on_up,
        )

    @property
    def allow_left(self) -> bool:
        """Return ``True`` if swiping left is enabled by :attr:`mode`."""

        return self.mode in ("both", "left")

    @property
    def allow_right(self) -> bool:
        """Return ``True`` if swiping right is enabled by :attr:`mode`."""

        return self.mode in ("both", "right")

    def find_card(self, pos) -> Optional[Widget]:
        """
        Find the topmost :class:`MDCardSwipe` under window coordinates ``pos``.
        """

        if self.scrollview and not self.scrollview.collide_point(*pos):
            return None

        for card in reversed(self.cards):
            if card.parent:
                local_pos = card.parent.to_widget(*pos)

                if card.collide_point(*local_pos):
                    return card

        return None

    def on_down(self, window, touch) -> None:
        """Begin tracking a potential swipe gesture on a touched card."""

        if touch.is_mouse_scrolling:
            return

        card = self.find_card(touch.pos)

        if card is None:
            return

        card._cancel_timers()
        Animation.cancel_all(card, "swipe_offset")

        self.active[touch] = {
            "card": card,
            "x": touch.x,
            "y": touch.y,
            "initial": card.swipe_offset,
            "horizontal": False,
        }

    def on_move(self, window, touch) -> None:
        """Classify horizontal vs. vertical motion and update swipe offset."""

        data = self.active.get(touch)

        if not data:
            return

        dx = touch.x - data["x"]
        dy = touch.y - data["y"]

        if not data["horizontal"]:
            if abs(dy) > dp(8) and abs(dy) > abs(dx) * 1.2:
                self.active.pop(touch, None)
                return

            if abs(dx) > dp(8) and abs(dx) > abs(dy) * 1.2:
                data["horizontal"] = True

        if data["horizontal"]:
            data["card"].set_swipe(
                data["initial"] - dx,
                allow_left=self.allow_left,
                allow_right=self.allow_right,
            )

    def on_up(self, window, touch) -> None:
        """
        Snap an open/closed card on release or dispatch revealed action taps.
        """

        data = self.active.pop(touch, None)

        if not data:
            return

        card = data["card"]
        dx = touch.x - data["x"]
        dy = touch.y - data["y"]

        if data["horizontal"]:
            if (
                card._max_swipe_left > 0
                and card.swipe_offset > card._max_swipe_left * 0.4
            ):
                card.animate_swipe(
                    card._max_swipe_left,
                    allow_left=self.allow_left,
                    allow_right=self.allow_right,
                    duration=card.opening_time,
                    transition=card.opening_transition,
                    interval=card.opening_interval,
                )
            elif (
                card._max_swipe_right > 0
                and card.swipe_offset < -card._max_swipe_right * 0.4
            ):
                card.animate_swipe(
                    -card._max_swipe_right,
                    allow_left=self.allow_left,
                    allow_right=self.allow_right,
                    duration=card.opening_time,
                    transition=card.opening_transition,
                    interval=card.opening_interval,
                )
            else:
                card.close_swipe()

            return

        if (
            abs(dx) < dp(8)
            and abs(dy) < dp(8)
            and abs(card.swipe_offset) > dp(10)
        ):
            local_pos = (
                card.parent.to_widget(*touch.pos) if card.parent else touch.pos
            )

            for widget in card.get_visible_widgets():
                if widget.collide_point(*local_pos):
                    if getattr(widget, "is_event_type", lambda _: False)(
                        "on_release"
                    ):
                        widget.dispatch("on_release", touch)

                    card.close_swipe()

                    return

            card.close_swipe()
