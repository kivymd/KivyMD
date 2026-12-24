"""
Test that GlassContainer (IOSGlassBehavior) captures the background texture
from FitImage and applies a translucent glass color.
"""

import math

from kivy.clock import Clock
from kivy.graphics.cgl import cgl_get_backend_name
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

from kivymd.app import MDApp
from kivymd.uix.behaviors import IOSGlassBehavior

KV = """
MDScreen:

    FitImage:
        id: bg_image
        source: "https://picsum.photos/800/600?random=2"
        on_load: app.on_image_load()

    GlassContainer:
        id: glass
        target_background: bg_image
        border_radius: [dp(26), dp(26), dp(26), dp(26)]
        glass_color: [1.0, 1.0, 1.0, 0.18]
        blur_amount: 10.0
        size_hint: None, None
        size: "400dp", "200dp"
        pos_hint: {"center_x": .5, "center_y": .5}
"""


class GlassContainer(IOSGlassBehavior, BoxLayout):
    pass


class TestIOSGlassBehaviorTexture(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_image_load(self):
        # Wait for the next frame so IOSGlassBehavior finishes its
        # deferred _on_bg_update redraw into the FBO.
        Clock.schedule_once(self.check_glass_texture, 0)

    def check_glass_texture(self, *args):
        try:
            bg_image = self.root.ids.bg_image
            glass = self.root.ids.glass

            # Verify RenderContext is attached to canvas.before.
            assert (
                glass._glass_rc in glass.canvas.before.children
            ), "RenderContext was not added to canvas.before"

            # Verify the glass rectangle uses the FBO texture.
            assert glass._fbo is not None, "FBO was not created"
            assert (
                glass._glass_rect.texture is not None
            ), "_glass_rect has no texture assigned"
            assert (
                glass._glass_rect.texture is glass._fbo.texture
            ), "_glass_rect texture does not match FBO texture"

            # Verify the glass tint color is translucent.
            glass_color = glass._glass_rc["u_glass_color"]
            assert math.isclose(
                glass_color[3], 0.18, abs_tol=1e-4
            ), f"Expected glass alpha to be 0.18, got {glass_color[3]}"
            assert glass_color[3] < 1.0, "Glass color is not translucent"

            # Verify the FBO actually captured non-empty pixels from FitImage.
            # The mock backend (used in CI on macOS) does not draw anything.
            if cgl_get_backend_name() != "mock":
                pixels = bytes(glass._fbo.texture.pixels)
                assert any(pixels), (
                    "FBO texture is empty; "
                    "background from FitImage was not captured"
                )

            # Verify target_background points to FitImage.
            assert (
                glass.target_background is bg_image
            ), "target_background does not reference bg_image"
        finally:
            self.stop()


if __name__ == "__main__":
    TestIOSGlassBehaviorTexture().run()
