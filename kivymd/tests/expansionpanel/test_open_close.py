"""
Test that an expansion panel slides open to the height of its content, also if
it's opened as soon as it's created or while it's closing. The transparent
content must not react to taps on the header meanwhile, and it can have its own
height.
"""

from kivy.clock import Clock
from kivy.factory import Factory
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.tests.common import UnitTestTouch

from kivymd.app import MDApp

KV = """
<ItemPanel@MDExpansionPanel>
    opening_time: 0.5
    closing_time: 1
    on_open: app.events.append("open")
    on_close: app.events.append("close")

    MDExpansionPanelHeader:

        MDListItem:
            id: header
            on_release: app.events.append("header")

    MDExpansionPanelContent:
        id: content
        orientation: "vertical"

        MDListItem:
            on_release: app.events.append("content")

        MDListItem:
            on_release: app.events.append("content")


<ScrollPanel@MDExpansionPanel>

    MDExpansionPanelHeader:

        MDListItem:

    MDExpansionPanelContent:
        id: content
        height: "100dp"

        ScrollView:


MDScreen:

    MDList:
        id: container
"""


class TestOpenClose(MDApp):
    events = []
    heights = []

    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(self.open_panels, 1)

    def open_panels(self, *args):
        self.panel = Factory.ItemPanel()
        self.scroll_panel = Factory.ScrollPanel()

        for panel in (self.panel, self.scroll_panel):
            self.root.ids.container.add_widget(panel)
            panel.open()

        self.header = self.panel.ids.header
        self.content = self.panel.ids.content
        self.watcher = Clock.schedule_interval(self.add_height, 0)
        Clock.schedule_once(self.check_opened, 2)

    def add_height(self, *args):
        self.heights.append(self.content.height)

    def check_opened(self, *args):
        self.watcher.cancel()
        height = self.content.minimum_height
        assert self.content.height == height > 0
        assert any(0 < value < height for value in self.heights)
        assert self.scroll_panel.ids.content.height == dp(100)

        self.panel.open()  # It's already open.
        Clock.schedule_once(self.close_panel, 1)

    def close_panel(self, *args):
        assert self.events == ["open"]
        self.panel.close()
        self.watcher = Clock.schedule_interval(self.tap_header, 0)

    def tap_header(self, *args):
        # Wait until the content is so low that its items are over the header.
        assert self.content.parent
        if self.content.height > self.header.height:
            return

        self.watcher.cancel()
        touch = UnitTestTouch(*self.header.center)
        touch.touch_down()
        touch.touch_up()
        self.panel.open()
        Clock.schedule_once(self.check_opened_again, 2)

    def check_opened_again(self, *args):
        assert self.content.parent is self.panel
        assert self.content.height == self.content.minimum_height
        assert self.content.opacity == 1
        assert self.events == ["open", "close", "header", "open"]
        self.stop()


if __name__ == "__main__":
    TestOpenClose().run()
