"""
Test that heroes also fly if their widgets were added after the start of the
application or created again, and that the screen manager doesn't keep the
heroes of a removed screen.
"""

# Test for https://github.com/kivymd/KivyMD/issues/1514 issue.

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.hero import MDHeroFrom
from kivymd.uix.label import MDLabel
from kivymd.uix.transition import (
    MDFadeSlideTransition,
    MDSharedAxisTransition,
    MDSlideTransition,
)

KV = """
MDScreenManager:

    MDScreen:
        name: "list"

        MDGridLayout:
            id: box
            cols: 2

    MDScreen:
        name: "details"
        heroes_to: [hero_to]

        MDHeroTo:
            id: hero_to
            size_hint: None, None
            size: "120dp", "120dp"
"""


class TestHeroesAddedLater(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.check_heroes, 1)

    def fill_list(self, *tags):
        self.root.ids.box.clear_widgets()

        for tag in tags:
            self.root.ids.box.add_widget(MDHeroFrom(MDLabel(text=tag), tag=tag))

        Clock.tick()

    def switch_screen(self, name, tag):
        self.root.ids.hero_to.tag = tag
        self.root.current_heroes = [tag]
        self.root.current = name

        while self.root.transition.is_active:
            Clock.tick()

    def assert_heroes(self, from_text, to_text):
        """
        Compares the texts of the heroes in the list, `-` is an empty
        container, and the text of the hero on the second screen.
        """

        texts = [
            "".join(label.text for label in hero.children) or "-"
            for hero in reversed(self.root.ids.box.children)
        ]
        assert " ".join(texts) == from_text, texts

        texts = [label.text for label in self.root.ids.hero_to.children]
        assert "".join(texts) == to_text, texts

        # No hero is left in the window.
        assert self.root_window.children == [self.root]

    def check_heroes(self, *args):
        for transition in (
            MDSharedAxisTransition,
            MDSlideTransition,
            MDFadeSlideTransition,
        ):
            self.root.transition = transition(duration=0.1)

            # Added after the start.
            self.fill_list("one", "two")
            self.switch_screen("details", "one")
            self.assert_heroes("- two", "one")
            self.switch_screen("list", "one")
            self.assert_heroes("one two", "")

            # Created again, with one more hero.
            self.fill_list("one", "two", "three")
            self.switch_screen("details", "three")
            self.assert_heroes("one two -", "three")

            # Created again while the hero is on the second screen.
            self.fill_list("one", "two", "three")
            self.switch_screen("list", "three")
            self.assert_heroes("one two three", "")
            self.switch_screen("details", "three")
            self.assert_heroes("one two -", "three")
            self.switch_screen("list", "three")
            self.assert_heroes("one two three", "")

            # Removed while the hero is on the second screen.
            self.switch_screen("details", "three")
            self.fill_list("one", "two")
            self.switch_screen("list", "three")
            self.assert_heroes("one two", "")
            self.switch_screen("details", "two")
            self.assert_heroes("one -", "two")
            self.switch_screen("list", "two")
            self.assert_heroes("one two", "")

        # Removed together with its screen.
        self.root.current_heroes = ["one"]
        assert len(self.root.get_hero_from_widget()) == 1
        self.switch_screen("details", "")
        self.root.remove_widget(self.root.get_screen("list"))
        self.root.current_heroes = ["one"]
        assert self.root.get_hero_from_widget() == []
        self.stop()


if __name__ == "__main__":
    TestHeroesAddedLater().run()
