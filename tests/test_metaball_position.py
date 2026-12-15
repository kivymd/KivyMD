from kivy.uix.widget import Widget

from kivymd.uix.behaviors.ios.metaball_behavior import IOSMetaballContainer


def test_moving_container_recenters_only_merged_buttons():
    container = IOSMetaballContainer(size=(400, 80), pos=(0, 100))
    button = Widget(size=(40, 40), pos_hint={"center_x": 0.8})
    container._initial_states[button] = {"pos_hint": {"center_x": 0.2}}

    container.is_merged = True
    container.pos = (0, 200)
    assert button.center == container.center

    container.is_merged = False
    container.pos = (0, 300)
    assert button.pos_hint == {"center_x": 0.8}
