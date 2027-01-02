"""
Test that a table without pagination shows all of its rows, also after rows
were added, removed and replaced, and that `rows_num` still limits the rows of
a table with pagination.
"""

# Test for https://github.com/kivymd/KivyMD/issues/1216 issue.

from kivy.clock import Clock
from kivy.metrics import dp

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.datatables import MDDataTable


def create_table(rows, **kwargs):
    return MDDataTable(
        check=True,
        column_data=[("Name", dp(30)), ("Value", dp(30))],
        row_data=[(str(row), "") for row in range(rows)],
        **kwargs,
    )


class TestRowsWithoutPagination(MDApp):
    def build(self):
        self.table = create_table(12)
        self.empty_table = create_table(0, rows_num=2)
        self.table_with_pagination = create_table(12, use_pagination=True)

        return MDBoxLayout(
            self.table, self.empty_table, self.table_with_pagination
        )

    def on_start(self):
        Clock.schedule_once(self.check_tables, 1)

    def get_rows(self, table):
        return [cell["text"] for cell in table.table_data.recycle_data[::2]]

    def check_tables(self, *args):
        table = self.table
        assert self.get_rows(table) == [str(row) for row in range(12)]

        table.add_row(("12", ""))
        assert self.get_rows(table) == [str(row) for row in range(13)]

        table.remove_row(("0", ""))
        assert self.get_rows(table) == [str(row) for row in range(1, 13)]

        table.set_row_checked(9, True)
        assert table.get_row_checks() == [("10", "")]

        # The last row can be reached by scrolling.
        table.table_data.scroll_y = 0

        for _ in range(3):
            Clock.tick()

        view_adapter = table.table_data.view_adapter
        assert view_adapter.get_visible_view(22).text == "12"

        table.row_data = [("a", ""), ("b", "")]
        assert self.get_rows(table) == ["a", "b"]

        for row in range(4):
            self.empty_table.add_row((str(row), ""))

        assert self.get_rows(self.empty_table) == ["0", "1", "2", "3"]

        table = self.table_with_pagination
        assert self.get_rows(table) == [str(row) for row in range(5)]
        table.add_row(("12", ""))
        assert self.get_rows(table) == [str(row) for row in range(5)]
        self.stop()


if __name__ == "__main__":
    TestRowsWithoutPagination().run()
