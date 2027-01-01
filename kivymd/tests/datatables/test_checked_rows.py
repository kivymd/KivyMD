"""
Test that the checked rows are the right ones if the table has several pages:
after checking rows by hand and from the code, checking all rows, switching
the pages, sorting, changing the number of rows per page and removing rows.
"""

from kivy.clock import Clock
from kivy.metrics import dp

from kivymd.app import MDApp
from kivymd.uix.datatables import MDDataTable
from kivymd.uix.screen import MDScreen

COLUMNS = 2


def sort_by_first_column(data):
    return zip(*sorted(enumerate(data), key=lambda row: row[1][0]))


class TestCheckedRows(MDApp):
    def build(self):
        self.table = MDDataTable(
            check=True,
            use_pagination=True,
            rows_num=3,
            column_data=[
                ("Name", dp(30), sort_by_first_column),
                ("Value", dp(30)),
            ],
            row_data=[(name, "") for name in "ABCDEFGH"],
        )
        return MDScreen(self.table)

    def on_start(self):
        Clock.schedule_once(self.check_rows, 1)

    def get_checkbox(self, page_row):
        table_data = self.table.table_data
        view = table_data.view_adapter.get_visible_view(page_row * COLUMNS)

        return view.ids.check

    def assert_checked(self, names, visible):
        """
        Compares the names of the checked rows, and the states of the visible
        checkboxes (`x` is a checked one).
        """

        for _ in range(3):
            Clock.tick()

        checked = sorted(row[0] for row in self.table.get_row_checks())
        assert "".join(checked) == names, checked

        rows = len(self.table.table_data.recycle_data) // COLUMNS
        states = "".join(
            "x" if self.get_checkbox(row).active else "-" for row in range(rows)
        )
        assert states == visible, states

    def check_rows(self, *args):
        table = self.table
        table_data = table.table_data

        # Checked by hand.
        self.get_checkbox(1).active = True
        self.assert_checked("B", "-x-")
        table_data.set_next_row_data_parts("forward")
        self.assert_checked("B", "---")
        self.get_checkbox(0).active = True
        self.assert_checked("BD", "x--")
        assert table.get_checked_row_indices() == [1, 3]
        assert table_data.current_selection_check == {0: [2], 1: [0]}
        table_data.set_next_row_data_parts("back")
        self.assert_checked("BD", "-x-")
        self.get_checkbox(1).active = False
        self.assert_checked("D", "---")

        # Checked from the code.
        table.set_row_checked(4, True)
        self.assert_checked("DE", "---")
        table_data.set_next_row_data_parts("forward")
        self.assert_checked("DE", "xx-")
        table.toggle_row_checked(3)
        self.assert_checked("E", "-x-")

        # Another number of rows per page.
        table_data.set_number_displayed_lines("5")
        self.assert_checked("E", "----x")
        table_data.set_number_displayed_lines("3")
        self.assert_checked("E", "---")

        # Sorted in the reverse order, `E` is the first row of the second page.
        table.header.ids.first_cell.ids.box.children[1].dispatch("on_release")
        assert table_data.row_data[0][0] == "H"
        self.assert_checked("E", "---")
        table_data.set_next_row_data_parts("forward")
        self.assert_checked("E", "x--")

        # All rows.
        table.check_all_rows()
        self.assert_checked("ABCDEFGH", "xxx")
        assert table.get_checked_row_indices() == list(range(8))
        table_data.set_next_row_data_parts("forward")
        self.assert_checked("ABCDEFGH", "xx")
        table.clear_all_checks()
        self.assert_checked("", "--")

        # A new row shows the rows in the original order again.
        table.header.ids.first_cell.ids.box.children[1].dispatch("on_release")
        table.header.ids.first_cell.ids.box.children[1].dispatch("on_release")
        assert table_data.row_data[0][0] == "H"
        table.set_row_checked(1, True)
        self.assert_checked("G", "-x-")
        table.add_row(("I", ""))
        self.assert_checked("G", "---")
        assert table.get_checked_row_indices() == [6]
        table.clear_all_checks()

        # The checked rows are removed.
        table.set_rows_checked([2, 7], True)
        names = {row[0] for row in table.get_row_checks()}

        for row in table.get_row_checks():
            table.remove_row(row)

        assert {row[0] for row in table.row_data} == set("ABCDEFGHI") - names
        self.assert_checked("", "---")
        self.stop()


if __name__ == "__main__":
    TestCheckedRows().run()
