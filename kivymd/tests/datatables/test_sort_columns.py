"""
Test that the table can be sorted by every column with a sorting function, the
first one included, and that `sorted_on` marks the column with the arrow.
"""

from kivy.clock import Clock
from kivy.metrics import dp

from kivymd.app import MDApp
from kivymd.uix.datatables import MDDataTable
from kivymd.uix.screen import MDScreen

ROWS = [("F", "2", "x"), ("A", "3", "z"), ("D", "1", "y")]


def sort_by(column):
    return lambda data: zip(
        *sorted(enumerate(data), key=lambda row: row[1][column])
    )


class TestSortColumns(MDApp):
    def build(self):
        self.table = MDDataTable(
            check=True,
            column_data=[
                ("First", dp(30), sort_by(0)),
                ("Second", dp(30), sort_by(1)),
                ("Third", dp(30), sort_by(2), "Tooltip"),
                ("Fourth", dp(30)),
            ],
            row_data=[(*row, "") for row in ROWS],
            sorted_on="First",
            sorted_order="ASC",
        )
        return MDScreen(self.table)

    def on_start(self):
        Clock.schedule_once(self.check_columns, 1)

    def get_sort_buttons(self):
        header = self.table.header
        cells = [header.ids.first_cell, *header.ids.header.children[-2::-1]]
        buttons = {}

        for cell in cells:
            children = cell.ids.box.children
            buttons[cell.text] = children[1] if len(children) == 2 else None

        return buttons

    def get_visible_arrows(self):
        return [
            text
            for text, button in self.get_sort_buttons().items()
            if button and button.opacity
        ]

    def get_column(self, column):
        return "".join(row[column] for row in self.table.table_data.row_data)

    def check_columns(self, *args):
        buttons = self.get_sort_buttons()
        assert list(buttons) == ["First", "Second", "Third", "Fourth"]
        assert buttons["Fourth"] is None
        assert self.get_visible_arrows() == ["First"]

        for column, text, orders in (
            (0, "First", ("ADF", "FDA")),
            (1, "Second", ("321", "123")),
            (2, "Third", ("zyx", "xyz")),
        ):
            for order in orders:
                buttons[text].dispatch("on_release")
                assert self.get_column(column) == order

        assert self.get_visible_arrows() == []
        self.stop()


if __name__ == "__main__":
    TestSortColumns().run()
