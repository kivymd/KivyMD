"""
PyInstaller hook for KivyMD
===========================

Adds fonts, images, shaders and KV files to package.

Also adds the modules that are only named in KV files, because PyInstaller
does not find them: the modules of all registered widgets and the icons.
"""

import os
from pathlib import Path

from kivy.tools.packaging.pyinstaller_hooks import get_factory_modules

import kivymd

hiddenimports = sorted(
    {"kivymd.icon_definitions"}.union(
        module
        for module in get_factory_modules()
        if module.startswith("kivymd.")
    )
)

datas = [
    # Add `.glsl` files from the `kivymd/data/glsl` directory.
    (
        kivymd.glsl_path,
        str(Path("kivymd").joinpath("data", "glsl")),
    ),
    # Add `.ttf` files from the `kivymd/fonts` directory.
    (
        kivymd.fonts_path,
        str(Path("kivymd").joinpath(Path(kivymd.fonts_path).name)),
    ),
    # Add files from the `kivymd/images` directory.
    (
        kivymd.images_path,
        str(Path("kivymd").joinpath(Path(kivymd.images_path).name)),
    ),
]

# Add `.kv. files from the `kivymd/uix` directory.
for path_to_kv_file in Path(kivymd.uix_path).glob("**/*.kv"):
    datas.append(
        (
            str(Path(path_to_kv_file).parent.joinpath("*.kv")),
            str(
                Path("kivymd").joinpath(
                    "uix",
                    str(Path(path_to_kv_file).parent).split(
                        str(Path("kivymd").joinpath("uix")) + os.sep
                    )[1],
                )
            ),
        )
    )
