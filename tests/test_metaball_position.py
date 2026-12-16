from kivy.app import App
from kivy.uix.widget import Widget

from kivymd.app import MDApp

from kivymd.uix.behaviors.ios.metaball_behavior import IOSMetaballContainer


def test_moving_container_recenters_only_merged_buttons(monkeypatch):
    monkeypatch.setattr(App, "_running_app", None)
    app = MDApp()
    assert App.get_running_app() is app
    container = IOSMetaballContainer(size=(400, 80), pos=(0, 100))
    button = Widget(size=(40, 40), pos_hint={"center_x": 0.8})
    container._initial_states[button] = {"pos_hint": {"center_x": 0.2}}

    container.is_merged = True
    container.pos = (0, 200)
    assert button.center == container.center

    container.is_merged = False
    container.pos = (0, 300)
    assert button.pos_hint == {"center_x": 0.8}
