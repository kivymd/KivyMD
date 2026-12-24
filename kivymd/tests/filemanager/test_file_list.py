"""
Test the list of files in the file manager: the order for every `sort_by`,
hidden files, a file without a date and a size (a broken link), the names in
`preview` mode, and that a tap on the first item selects this file.
"""

import os
import tempfile

from kivy.clock import Clock

from kivymd.app import MDApp
from kivymd.uix.filemanager import MDFileManager
from kivymd.uix.screen import MDScreen

# Name, size and date of the last change.
FILES = (
    ("a.txt", 2, 3000),
    ("b.png", 3, 1000),
    (".c.png", 1, 2000),
    ("gone.jpg", 0, 0),
)
# Expected items and the properties of the file manager.
CASES = (
    ("a.txt b.png gone.jpg", {}),
    ("a.txt b.png gone.jpg", {"sort_by": "date"}),
    ("b.png a.txt gone.jpg", {"sort_by": "size"}),
    ("gone.jpg b.png a.txt", {"sort_by": "type"}),
    ("b.png", {"ext": [".png"]}),
    (".c.png b.png", {"ext": [".png"], "show_hidden_files": True}),
    ("b.png gone.jpg", {"ext": [".png", ".jpg"], "sort_by": "date"}),
    ("b.png gone.jpg", {"preview": True}),
    ("b.png gone.jpg", {"preview": True, "sort_by": "date"}),
    ("b.png gone.jpg", {"preview": True, "sort_by": "size"}),
)


def fail_if_gone(function):
    """Like a broken link, which can not be created on every system."""

    def wrapper(path):
        if os.path.basename(path) == "gone.jpg":
            raise FileNotFoundError(path)
        return function(path)

    return wrapper


class TestFileList(MDApp):
    def build(self):
        os.path.getsize = fail_if_gone(os.path.getsize)
        os.path.getmtime = fail_if_gone(os.path.getmtime)
        self.folder = tempfile.TemporaryDirectory()

        for name, size, date in FILES:
            path = os.path.join(self.folder.name, name)
            with open(path, "w") as file:
                file.write("." * size)
            os.utime(path, (date, date))

        return MDScreen()

    def on_start(self):
        self.cases = iter(CASES)
        self.show_next_case()

    def on_stop(self):
        self.folder.cleanup()

    def show_next_case(self):
        names, params = next(self.cases, (None, None))

        if names is None:
            self.stop()
            return

        self.names = names.split()
        self.selected = []
        self.manager = MDFileManager(select_path=self.selected.append, **params)
        self.manager.show(self.folder.name)
        Clock.schedule_once(self.check_case, 0.5)

    def check_case(self, *args):
        item_list = self.manager.ids.rv
        names = [
            item.get("dir_or_file_name", item.get("name"))
            for item in item_list.data
        ]
        assert names == self.names

        item = item_list.view_adapter.get_visible_view(0)

        if self.manager.preview:
            item = item.children[-1]  # the thumbnail above the name

        item.dispatch("on_release")
        assert self.selected == [os.path.join(self.folder.name, names[0])]
        self.manager.close()
        self.show_next_case()


if __name__ == "__main__":
    TestFileList().run()
