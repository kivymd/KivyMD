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
# TODO: break the cycle itself (metaball_behavior -> kivymd.uix.floatlayout ->
# kivymd.uix.behaviors -> ios -> metaball_behavior) and re-import eagerly.
_LAZY = {"IOSMetaballBehavior", "IOSMetaballContainer"}


def __getattr__(name):
    # PEP 562: called only when the normal lookup fails, so caching the value
    # in globals() makes every later access a plain module attribute.
    if name in _LAZY:
        from . import metaball_behavior

        attr = getattr(metaball_behavior, name)
        globals()[name] = attr
        return attr
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
