"""Merged buttons follow the selected button's anchor on layout changes."""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.behaviors.ios.metaball_behavior import IOSMetaballContainer
from kivymd.uix.button import IOSButton
from kivymd.uix.screen import MDScreen


class MetaballPositionApp(MDApp):
    def build(self):
        screen = MDScreen()
        self.container = IOSMetaballContainer(
            size_hint=(None, None),
            size=(800, 80),
            pos=(0, 260),
            merge_target=1,
            active_button_merge_duration=0,
            passive_button_merge_duration=0,
            buttons_separate_duration=0,
        )
        screen.add_widget(self.container)
        for x in (300, 400):
            self.container.add_widget(
                IOSButton(
                    size_hint=(None, None),
                    size=(56, 56),
                    adaptive_size=False,
                    target_background=screen,
                    x=x,
                    pos_hint={"center_y": 0.5},
                )
            )
        return screen

    def on_start(self):
        self.container.bind(on_merge=self.after_merge)
        Clock.schedule_once(lambda dt: self.container.animate_merge())

    def after_merge(self, container):
        # Let both animations finish before changing the layout.
        Clock.schedule_once(self.check_position)

    def check_position(self, dt):
        container = self.container
        for button in container.children:
            assert button.center == [328, 300]

        container.width = 840
        for button in container.children:
            assert button.center == [328, 300]

        container.pos = (20, 160)
        for button in container.children:
            assert button.center == [348, 200]

        container.bind(on_separate=self.after_separate)
        container.animate_separate()

    def after_separate(self, container):
        assert sorted(b.center_x for b in container.children) == [348, 448]
        for button in container.children:
            assert button.pos_hint == {"center_y": 0.5}
        self.stop()


if __name__ == "__main__":
    MetaballPositionApp().run()
