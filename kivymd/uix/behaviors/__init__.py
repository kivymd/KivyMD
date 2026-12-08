"""
Behaviors
=========

Modules and classes implementing various behaviors for buttons etc.
"""

from .backgroundcolor_behavior import (
    BackgroundColorBehavior,
    BaseBackgroundColorBehavior,
)

# flake8: NOQA
from .declarative_behavior import DeclarativeBehavior
from .elevation import CommonElevationBehavior
from .ios import (
    IOSBackgroundColorBehavior,
    IOSBaseGlassBehavior,
    IOSButtonBehavior,
    IOSGlassBehavior,
    IOSLiquidDropdownBehavior,
    IOSLiquidDropdownContainer,
    IOSNativeBehavior,
    IOSStretchBehavior,
)
from .magic_behavior import MagicBehavior
from .motion_behavior import (
    MotionDialogBehavior,
    MotionDropDownMenuBehavior,
    MotionShackBehavior,
)
from .ripple_behavior import (
    CircularRippleBehavior,
    M3CircularRippleBehavior,
    M3RectangularRippleBehavior,
    RectangularRippleBehavior,
)
from .rotate_behavior import RotateBehavior
from .scale_behavior import ScaleBehavior
from .stencil_behavior import StencilBehavior
from .tilt_behavior import TiltBehavior
from .touch_behavior import TouchBehavior

from .hover_behavior import HoverBehavior  # isort:skip


def __getattr__(name):
    # The metaball classes load lazily: see ios/__init__.py (and its TODO).
    # The value is cached in globals(), so this runs once per name.
    if name in ("IOSMetaballBehavior", "IOSMetaballContainer"):
        from . import ios

        attr = getattr(ios, name)
        globals()[name] = attr
        return attr
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
