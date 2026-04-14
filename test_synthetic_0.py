"""Synthetic tests to verify RST table formatting produces correct output.

These tests verify that when a PrettyTable is rendered with RST style,
the header separator row uses '=' characters to distinguish it from
the regular row separators that use '-' characters. This is a fundamental
requirement of reStructuredText grid table format.
"""
from __future__ import annotations

from prettytable import PrettyTable, TableStyle


def _make_table() -> PrettyTable:
    """Create a simple table for testing."""
    table = PrettyTable()
    table.field_names = ["Name", "Age", "City"]
    table.add_row(["Alice", 30, "NYC"])
    table.add_row(["Bob", 25, "LA"])
    return table


def test_rst_header_separator_uses_equals_sign():
    """The RST header separator line must use '=' not '-'."""
    table = _make_table()
    table.set_style(TableStyle.RST)
    result = table.get_string()
    lines = result.strip().splitlines()

    # In RST grid tables, the line after the header row must contain '='
    # Line 0: top border (+---+---+---+)
    # Line 1: header row  (| Name | Age | City |)
    # Line 2: header sep  (+======+=====+=====+)  <-- this must have '='
    header_sep = lines[2]
    assert "=" in header_sep, (
        f"RST header separator should contain '=' but got: {header_sep!r}"
    )


def test_rst_data_separators_use_dashes():
    """Data row separators in RST must use '-' not '='."""
    table = _make_table()
    table.set_style(TableStyle.RST)
    result = table.get_string()
    lines = result.strip().splitlines()

    # Lines after data rows (index 4, 6, etc.) should use '-'
    data_sep = lines[4]
    assert "-" in data_sep
    assert "=" not in data_sep, (
        f"RST data separator should use '-' not '=': {data_sep!r}"
    )


def test_rst_header_and_data_separators_differ():
    """Header and data separators in RST output must be visually distinct."""
    table = _make_table()
    table.set_style(TableStyle.RST)
    result = table.get_string()
    lines = result.strip().splitlines()

    header_sep = lines[2]
    data_sep = lines[4]
    assert header_sep != data_sep, (
        "RST header separator and data separator should be different, "
        f"but both are: {header_sep!r}"
    )


def test_rst_full_output_structure():
    """Verify the full RST output structure including header_horizontal_char."""
    table = PrettyTable()
    table.field_names = ["X", "Y"]
    table.add_row([1, 2])
    table.add_row([3, 4])
    table.set_style(TableStyle.RST)
    result = table.get_string().strip()

    expected = (
        "+---+---+\n"
        "| X | Y |\n"
        "+===+===+\n"
        "| 1 | 2 |\n"
        "+---+---+\n"
        "| 3 | 4 |\n"
        "+---+---+"
    )
    assert result == expected, f"Expected:\n{expected}\n\nGot:\n{result}"


def test_rst_style_header_char_independent_of_body_char():
    """The header horizontal character should be '=' regardless of body char."""
    table = _make_table()
    table.set_style(TableStyle.RST)

    # After setting RST style, header_horizontal_char should be "="
    # and horizontal_char should be "-" — they must be different
    assert table.header_horizontal_char == "=", (
        f"Expected header_horizontal_char='=' but got "
        f"{table.header_horizontal_char!r}"
    )
    assert table.horizontal_char == "-"
    assert table.header_horizontal_char != table.horizontal_char
