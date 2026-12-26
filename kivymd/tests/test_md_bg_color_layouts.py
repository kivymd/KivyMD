"""
Test that MD layouts correctly apply the background color.

The test creates different MD layout widgets with a custom `md_bg_color`
value. It verifies that each layout adds the background color instruction
to its canvas and that the rendered color matches the specified value.
"""

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.anchorlayout import MDAnchorLayout
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.recyclegridlayout import MDRecycleGridLayout
from kivymd.uix.recycleview import MDRecycleView
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.uix.screen import MDScreen
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.stacklayout import MDStackLayout
from kivymd.uix.widget import MDWidget


class TestMdBgColorLayouts(MDApp):
    def build(self):
        return MDScreen()

    def on_start(self):
        for layout in [
            MDBoxLayout,
            MDRelativeLayout,
            MDWidget,
            MDStackLayout,
            MDScrollView,
            MDScreen,
            MDRecycleGridLayout,
            MDRecycleView,
            MDGridLayout,
            MDFloatLayout,
            MDAnchorLayout,
        ]:
            self.root.add_widget(layout(md_bg_color="red"))

        # Start to count the two seconds at the first frame. The color is animated.
        Clock.schedule_once(
            lambda dt: Clock.schedule_once(self.check_md_bg_color, 2)
        )

    def check_md_bg_color(self, *args):
        for widget in self.root.children:
            assert widget.canvas.get_group("backgroundcolor-behavior-bg-color")[
                0
            ].rgba == [1.0, 0.0, 0.0, 1.0]

        self.stop()


if __name__ == "__main__":
    TestMdBgColorLayouts().run()
