"""
Test that FitImage applies the shape no matter whether `source` or `shape` is
set first, that the shape can be changed later, and that the image is also
found in the Kivy resource paths.

An image with a shape has a texture of the size of the widget, an image without
a shape has a texture of the size of the image file.
"""

import os

from kivy.clock import Clock
from kivy.resources import resource_add_path, resource_remove_path

from kivymd import images_path
from kivymd.app import MDApp
from kivymd.uix.fitimage import FitImage
from kivymd.uix.screen import MDScreen

SOURCE = f"{images_path}/logo/kivymd-icon-128.png"
SOURCE_SIZE = (128, 128)
WIDGET_SIZE = (90, 90)


class TestFitImageShape(MDApp):
    def build(self):
        size = {"size_hint": (None, None), "size": WIDGET_SIZE}
        self.no_shape = FitImage(source=SOURCE, **size)
        self.shape_first = FitImage(shape="heart", source=SOURCE, **size)
        self.source_first = FitImage(source=SOURCE, shape="heart", **size)

        return MDScreen(self.no_shape, self.shape_first, self.source_first)

    def on_start(self):
        resource_add_path(images_path)
        self.source_first.source = "logo/kivymd-icon-128.png"
        resource_remove_path(images_path)
        assert os.path.samefile(self.source_first.image, SOURCE)

        Clock.schedule_interval(self.wait_for_image, 0.1)

    def wait_for_image(self, *args):
        if self.no_shape.texture.size != SOURCE_SIZE:
            return True

        Clock.schedule_once(self.check_order)
        return False

    def check_order(self, *args):
        assert self.shape_first.texture.size == WIDGET_SIZE
        assert self.source_first.texture.size == WIDGET_SIZE

        self.no_shape.shape = "heart"
        self.shape_first.shape = None
        Clock.schedule_once(self.check_change, 0.5)

    def check_change(self, *args):
        assert self.no_shape.texture.size == WIDGET_SIZE
        assert self.shape_first.texture.size == SOURCE_SIZE
        self.stop()


if __name__ == "__main__":
    TestFitImageShape().run()
