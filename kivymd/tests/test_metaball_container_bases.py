"""
IOSMetaballContainer repeats MDFloatLayout's bases instead of subclassing it
(importing kivymd.uix.floatlayout from metaball_behavior.py is a circular
import). This test keeps the two base lists in sync.
"""

from kivymd.uix.behaviors import IOSMetaballBehavior, IOSMetaballContainer
from kivymd.uix.floatlayout import MDFloatLayout


def test_metaball_container_has_mdfloatlayout_bases():
    assert IOSMetaballContainer.__mro__[1] is IOSMetaballBehavior
    assert IOSMetaballContainer.__mro__[2:] == MDFloatLayout.__mro__[1:]


if __name__ == "__main__":
    test_metaball_container_has_mdfloatlayout_bases()
    print("ok")
