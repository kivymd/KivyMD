"""
Test that IOSButton (IOSGlassBehavior) properly binds to a Video background,
updates its FBO texture, and toggles video playback state and icon on release.
"""

from pathlib import Path

import pytest
from kivy.clock import Clock
from kivy.core.video import Video as VideoProvider
from kivy.core.video.video_null import VideoNull
from kivy.graphics.cgl import cgl_get_backend_name
from kivy.metrics import dp, sp
from kivy.uix.video import Video

from kivymd.app import MDApp
from kivymd.uix.button import IOSButton, IOSIconButton
from kivymd.uix.screen import MDScreen

VIDEO_PATH = str(
    Path(__file__).resolve().parent.parent
    / "data"
    / "Awesome-Kivy-and-KivyMD.mp4"
)


class TestIOSButtonVideoBackground(MDApp):
    play_button: IOSButton
    video: Video

    def build(self):
        layout = MDScreen()

        self.video = Video(
            source=VIDEO_PATH,
            state="play",
            options={"eos": "loop"},
        )
        self.video.bind(texture=self.on_video_texture)

        self.play_button = IOSButton(
            IOSIconButton(
                id="icon",
                icon="play",
                theme_font_size="Custom",
                font_size=sp(42),
                theme_icon_color="Custom",
                icon_color="white",
                pos_hint={"center_y": 0.5},
            ),
            size_hint=[None, None],
            size=[dp(100), dp(100)],
            border_radius=[dp(50)] * 4,
            target_background=self.video,
            padding=dp(29),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        self.play_button.bind(on_release=self.toggle_video)

        layout.add_widget(self.video)
        layout.add_widget(self.play_button)

        return layout

    def toggle_video(self, instance):
        if self.video.state == "play":
            self.video.state = "pause"
            self.root.get_ids().icon.icon = "pause"
        else:
            self.video.state = "play"
            self.root.get_ids().icon.icon = "play"

    def on_video_texture(self, instance, texture):
        if texture is not None:
            # Unbind so the check runs only once on the first decoded frame.
            self.video.unbind(texture=self.on_video_texture)
            # Wait for _update_video_frame / _on_bg_update to draw into the FBO.
            Clock.schedule_once(self.check_video_glass_button, 0.1)

    def check_video_glass_button(self, *args):
        try:
            button = self.play_button
            video = self.video
            icon = self.root.get_ids().icon

            # Verify RenderContext is attached to canvas.before.
            assert (
                button._glass_rc in button.canvas.before.children
            ), "RenderContext was not added to canvas.before"

            # Verify target_background references the Video widget.
            assert (
                button.target_background is video
            ), "target_background does not reference the Video widget"

            # Verify the glass rectangle uses the FBO texture.
            assert button._fbo is not None, "FBO was not created"
            assert (
                button._glass_rect.texture is not None
            ), "_glass_rect has no texture assigned"
            assert (
                button._glass_rect.texture is button._fbo.texture
            ), "_glass_rect texture does not match FBO texture"

            # Verify the FBO actually captured non-empty video frame pixels.
            # The mock backend (used in CI on macOS) does not draw anything.
            if cgl_get_backend_name() != "mock":
                pixels = bytes(button._fbo.texture.pixels)
                assert any(
                    pixels
                ), "FBO texture is empty; frame from Video was not captured"

            # Verify initial state before release.
            assert (
                video.state == "play"
            ), f"Expected 'play', got '{video.state}'"
            assert (
                icon.icon == "play"
            ), f"Expected 'play' icon, got '{icon.icon}'"

            # Simulate first release: should pause video and switch icon.
            button.dispatch("on_release")
            assert (
                video.state == "pause"
            ), f"Expected 'pause' after release, got '{video.state}'"
            assert (
                icon.icon == "pause"
            ), f"Expected 'pause' icon after release, got '{icon.icon}'"

            # Simulate second release: should resume video and restore icon.
            button.dispatch("on_release")
            assert (
                video.state == "play"
            ), f"Expected 'play' after second release, got '{video.state}'"
            assert (
                icon.icon == "play"
            ), f"Expected 'play' icon after second release, got '{icon.icon}'"
        finally:
            self.video.state = "stop"
            self.stop()


if __name__ == "__main__":
    if VideoProvider is VideoNull:
        pytest.skip("Kivy found no video provider, for example `ffpyplayer`")

    TestIOSButtonVideoBackground().run()
