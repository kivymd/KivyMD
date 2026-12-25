"""
PyInstaller freezing test
=========================

PyInstaller must package KivyMD apps correctly.
"""

import subprocess
import sys
import tempfile
from pathlib import Path


def package_and_run(path, source) -> None:
    """
    Package the app and run it.

    PyInstaller runs in a new process, as it does for users. KivyMD may be
    imported in this one already, and that hides missing modules.
    """

    app_name = "userapp"
    distpath = path / "dist"
    app = path / (app_name + ".py")
    app.write_text(source)
    subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            "--workpath",
            str(path / "build"),
            "--distpath",
            str(distpath),
            "--specpath",
            str(path),
            str(app),
        ],
        check=True,
    )
    subprocess.run([str(distpath / app_name / app_name)], check=True)


def test_datas(tmp_path) -> None:
    """Test fonts, images and shaders."""

    package_and_run(
        tmp_path,
        """
import os

from kivy.core.text import LabelBase

import kivymd

fonts = os.listdir(kivymd.fonts_path)
print(fonts)
assert "Roboto-Regular.ttf" in fonts
assert "materialdesignicons-webfont.ttf" in fonts
print(LabelBase._fonts.keys())
assert "Roboto" in LabelBase._fonts.keys()  # NOQA
assert "Icons" in LabelBase._fonts.keys()  # NOQA

images = os.listdir(kivymd.images_path)
print(images)
assert "logo" in images
assert "folder.png" in images
assert "transparent.png" in images

shaders = os.listdir(os.path.join(kivymd.glsl_path, "ripple"))
print(shaders)
assert "ripple.glsl" in shaders
""",
    )


def test_widgets(tmp_path) -> None:
    """Test that all widgets are accesible."""

    package_and_run(
        tmp_path,
        """
from kivy.factory import Factory

import kivymd  # NOQA

for name, widget in list(Factory.classes.items()):
    if widget["module"] and widget["module"].startswith("kivymd."):
        print(name)
        getattr(Factory, name)
""",
    )


if __name__ == "__main__":
    for test in (test_datas, test_widgets):
        with tempfile.TemporaryDirectory() as directory:
            test(Path(directory))
