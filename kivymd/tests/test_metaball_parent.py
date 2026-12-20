"""A reattached metaball container resumes a single shader update loop."""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.behaviors.ios.metaball_behavior import IOSMetaballContainer
from kivymd.uix.screen import MDScreen


class MetaballParentApp(MDApp):
    def build(self):
        return MDScreen()

    def on_start(self):
        Clock.schedule_once(self.check_updates)

    def check_updates(self, dt):
        container = IOSMetaballContainer()

        def update_count():
            return sum(
                event.get_callback() == container._update_shader_uniforms
                for event in Clock.get_events()
            )

        for _ in range(2):
            self.root.add_widget(container)
            assert update_count() == 1
            self.root.remove_widget(container)
            assert update_count() == 0

        self.stop()


if __name__ == "__main__":
    MetaballParentApp().run()
