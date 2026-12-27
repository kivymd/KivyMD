"""
Test that IOSGlassBehavior updates its background FBO and shader uniforms when
used with ScrollView, RecycleView, animated widgets, and dynamic parent layouts.
"""

from kivy.clock import Clock
from kivy.graphics.cgl import cgl_get_backend_name
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout

from kivymd.app import MDApp
from kivymd.uix.behaviors import IOSGlassBehavior
from kivymd.uix.boxlayout import MDBoxLayout

KV = """
<DynamicRVItem@MDBoxLayout>:
    text: ""
    bg: [0, 0, 0, 1]
    size_hint_y: None
    height: dp(48)
    md_bg_color: root.bg

MDScreen:
    MDScrollView:
        id: scroll
        size_hint: None, None
        size: dp(240), dp(180)
        pos: dp(20), dp(380)

        MDBoxLayout:
            id: scroll_box
            orientation: "vertical"
            size_hint_y: None
            height: self.minimum_height

    GlassBox:
        id: glass_scroll
        target_background: scroll
        size_hint: None, None
        size: dp(180), dp(100)
        pos: dp(20), dp(380)

    MDRecycleView:
        id: rv
        size_hint: None, None
        size: dp(240), dp(180)
        pos: dp(280), dp(380)
        viewclass: "DynamicRVItem"

        RecycleBoxLayout:
            default_size: None, dp(48)
            default_size_hint: 1, None
            size_hint_y: None
            height: self.minimum_height
            orientation: "vertical"

    GlassBox:
        id: glass_rv
        target_background: rv
        size_hint: None, None
        size: dp(180), dp(100)
        pos: dp(280), dp(380)

    MDBoxLayout:
        id: anim_bg
        size_hint: None, None
        size: dp(200), dp(160)
        pos: dp(540), dp(380)
        md_bg_color: 0.1, 0.1, 0.1, 1

        MDCircularProgressIndicator:
            id: spinner
            size_hint: None, None
            size: dp(64), dp(64)
            active: True

    GlassBox:
        id: glass_anim
        target_background: anim_bg
        size_hint: None, None
        size: dp(140), dp(100)
        pos: dp(540), dp(380)

    MDScreen:
        id: nested_screen
        size_hint: None, None
        size: dp(300), dp(200)
        pos: dp(40), dp(40)

        MDBoxLayout:
            id: nested_bg
            md_bg_color: 0.2, 0.5, 0.8, 1

        MDScrollView:
            id: glass_parent_scroll

            MDBoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: dp(500)

                MDRelativeLayout:
                    size_hint_y: None
                    height: dp(100)

                    GlassBox:
                        id: glass_in_scroll
                        target_background: nested_bg
                        size_hint: None, None
                        size: dp(100), dp(60)
                        pos: dp(20), dp(20)
"""


class GlassBox(IOSGlassBehavior, BoxLayout):
    pass


class TestIOSGlassDynamicUpdates(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        scroll_box = self.root.ids.scroll_box
        for i in range(16):
            color = (1, 0, 0, 1) if i < 8 else (0, 1, 0, 1)
            scroll_box.add_widget(
                MDBoxLayout(
                    size_hint_y=None,
                    height=dp(60),
                    md_bg_color=color,
                )
            )

        self.root.ids.rv.data = [
            {
                "text": f"Item {i}",
                "bg": [1, 0, 0, 1] if i < 10 else [0, 0, 1, 1],
            }
            for i in range(30)
        ]

        Clock.schedule_once(self._capture_initial, 0.25)

    def _capture_initial(self, dt):
        glass_scroll = self.root.ids.glass_scroll
        glass_rv = self.root.ids.glass_rv
        glass_anim = self.root.ids.glass_anim
        glass_in_scroll = self.root.ids.glass_in_scroll

        # Late-added ScrollView children must be bound.
        first_item = self.root.ids.scroll_box.children[-1]
        assert id(first_item) in glass_scroll._bg_bound_widgets

        # Active animated spinner must trigger continuous frame sync.
        assert glass_anim._frame_sync_running

        # Glass widget inside ScrollView/RelativeLayout must track window pos.
        assert list(glass_in_scroll._glass_rc["u_pos"]) == list(
            glass_in_scroll.to_window(*glass_in_scroll.pos)
        )

        self._scroll_before = bytes(glass_scroll._fbo.texture.pixels)
        self._rv_before = bytes(glass_rv._fbo.texture.pixels)
        self._anim_before = bytes(glass_anim._fbo.texture.pixels)

        # Trigger scrolling and nested parent scrolling.
        self.root.ids.scroll.scroll_y = 0.0
        self.root.ids.rv.scroll_y = 0.0
        self.root.ids.glass_parent_scroll.scroll_y = 0.0

        Clock.schedule_once(self._check_after_scroll, 0.25)

    def _check_after_scroll(self, dt):
        glass_scroll = self.root.ids.glass_scroll
        glass_rv = self.root.ids.glass_rv
        glass_anim = self.root.ids.glass_anim
        glass_in_scroll = self.root.ids.glass_in_scroll

        if cgl_get_backend_name() != "mock":
            assert (
                bytes(glass_scroll._fbo.texture.pixels) != self._scroll_before
            ), "ScrollView scroll did not update IOSGlassBehavior FBO"
            assert (
                bytes(glass_rv._fbo.texture.pixels) != self._rv_before
            ), "RecycleView scroll did not update IOSGlassBehavior FBO"
            assert (
                bytes(glass_anim._fbo.texture.pixels) != self._anim_before
            ), "Animated widget did not update IOSGlassBehavior FBO"

        expected_win_pos = list(glass_in_scroll.to_window(*glass_in_scroll.pos))
        assert list(glass_in_scroll._glass_rc["u_pos"]) == expected_win_pos

        # Verify late-added ScrollView child updates FBO when modified.
        self._child_before = bytes(glass_scroll._fbo.texture.pixels)
        bottom_item = self.root.ids.scroll_box.children[0]
        bottom_item.md_bg_color = (0, 0, 1, 1)
        bottom_item.opacity = 0.2

        # Deactivate spinner and verify continuous frame sync stops.
        self.root.ids.spinner.active = False

        Clock.schedule_once(self._check_cleanup_and_reattach, 0.25)

    def _check_cleanup_and_reattach(self, dt):
        glass_scroll = self.root.ids.glass_scroll
        glass_anim = self.root.ids.glass_anim

        if cgl_get_backend_name() != "mock":
            assert (
                bytes(glass_scroll._fbo.texture.pixels) != self._child_before
            ), "Late-added child update did not refresh IOSGlassBehavior FBO"

        assert not glass_anim._frame_sync_running

        # Explicit is_moving flag toggles continuous frame sync cleanly.
        anim_bg = self.root.ids.anim_bg
        anim_bg.is_moving = True
        glass_anim._check_moving_widgets()
        assert glass_anim._frame_sync_running
        anim_bg.is_moving = False
        glass_anim._check_moving_widgets()
        assert not glass_anim._frame_sync_running

        # Removing a child from background must prune its binding.
        removed_child = self.root.ids.scroll_box.children[0]
        self.root.ids.scroll_box.remove_widget(removed_child)
        assert id(removed_child) not in glass_scroll._bg_bound_widgets

        # Detaching and re-attaching glass widget must clean up and restore.
        parent = glass_scroll.parent
        parent.remove_widget(glass_scroll)
        assert not glass_scroll._bg_bound_widgets
        assert not glass_scroll._ancestor_bound_widgets
        assert not glass_scroll._window_resize_bound

        parent.add_widget(glass_scroll)
        assert glass_scroll._bg_bound_widgets
        assert glass_scroll._ancestor_bound_widgets
        assert glass_scroll._window_resize_bound

        self.stop()


if __name__ == "__main__":
    TestIOSGlassDynamicUpdates().run()
