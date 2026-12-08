from .backgroundcolor_behavior import IOSBackgroundColorBehavior
from .button_behavior import IOSButtonBehavior
from .dropdown_behavior import (
    IOSLiquidDropdownBehavior,
    IOSLiquidDropdownContainer,
)
from .glass_behavior import IOSBaseGlassBehavior, IOSGlassBehavior
from .native_behavior import IOSNativeBehavior
from .stretch_behavior import IOSStretchBehavior

# metaball_behavior imports kivymd.uix.floatlayout, which imports
# kivymd.uix.behaviors: importing it here made a circular import whenever
# MDFloatLayout was the first KivyMD widget imported. Load it on first access.
_LAZY = {"IOSMetaballBehavior", "IOSMetaballContainer"}


def __getattr__(name):
    if name in _LAZY:
        from . import metaball_behavior

        return getattr(metaball_behavior, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
