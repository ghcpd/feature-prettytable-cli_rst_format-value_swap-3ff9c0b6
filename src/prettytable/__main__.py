from __future__ import annotations

import argparse
import csv
import sys

from prettytable import PrettyTable, TableStyle
from prettytable.colortable import ColorTable, Theme, Themes

FIELD_NAMES = ["City name", "Area", "Population", "Annual Rainfall"]
ROWS = [
    ["Adelaide", 1295, 1158259, 600.5],
    ["Brisbane", 5905, 1857594, 1146.4],
    ["Darwin", 112, 120900, 1714.7],
    ["Hobart", 1357, 205556, 619.5],
    ["Melbourne", 1566, 3806092, 646.9],
    ["Perth", 5386, 1554769, 869.4],
    ["Sydney", 2058, 4336374, 1214.8],
]

STYLE_MAP: dict[str, TableStyle] = {
    "default": TableStyle.DEFAULT,
    "msword": TableStyle.MSWORD_FRIENDLY,
    "columns": TableStyle.PLAIN_COLUMNS,
    "markdown": TableStyle.MARKDOWN,
    "orgmode": TableStyle.ORGMODE,
    "double": TableStyle.DOUBLE_BORDER,
    "single": TableStyle.SINGLE_BORDER,
    "rst": TableStyle.RST,
    "random": TableStyle.RANDOM,
}

FORMAT_OPTIONS = ["text", "html", "json", "csv", "latex", "mediawiki", "rst"]


def read_csv_input(
    input_file, delimiter: str = ",", has_header: bool = True
) -> PrettyTable:
    """Read CSV data from a file object and return a PrettyTable.

    Arguments:

    input_file - file-like object containing CSV data
    delimiter - field delimiter character
    has_header - whether the first row contains field names
    """
    reader = csv.reader(input_file, delimiter=delimiter)
    table = PrettyTable()

    rows = list(reader)
    if not rows:
        return table

    if has_header:
        table.field_names = rows[0]
        data_rows = rows[1:]
    else:
        data_rows = rows

    for row in data_rows:
        table.add_row(row)

    return table


def build_demo_table() -> PrettyTable:
    """Build the standard demo table with Australian city data."""
    table = PrettyTable()
    table.field_names = FIELD_NAMES
    for row in ROWS:
        if row[0] == "Hobart":
            table.add_row(row, divider=True)
        else:
            table.add_row(row)
    return table


def run_demo() -> None:
    """Run the full demonstration of PrettyTable and ColorTable styles."""
    table = build_demo_table()

    for style in TableStyle:
        print("PrettyTable style:", style.name)
        print()
        table.set_style(style)
        print(table)
        print()

    color_table = ColorTable()
    color_table.field_names = FIELD_NAMES
    for row in ROWS:
        if row[0] == "Hobart":
            color_table.add_row(row, divider=True)
        else:
            color_table.add_row(row)

    for name, theme in vars(Themes).items():
        if isinstance(theme, Theme):
            print("ColorTable theme:", name)
            print()
            color_table.theme = theme
            print(color_table)
            print()


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the prettytable CLI."""
    parser = argparse.ArgumentParser(
        prog="prettytable",
        description="Format tabular data as pretty-printed tables.",
    )

    parser.add_argument(
        "input_file",
        nargs="?",
        default=None,
        help="Input CSV file path. Reads from stdin if not provided.",
    )

    parser.add_argument(
        "--demo",
        action="store_true",
        default=False,
        help="Run the built-in demonstration of all styles and themes.",
    )

    parser.add_argument(
        "-f",
        "--format",
        choices=FORMAT_OPTIONS,
        default="text",
        dest="output_format",
        help="Output format (default: text).",
    )

    parser.add_argument(
        "-s",
        "--style",
        choices=list(STYLE_MAP.keys()),
        default="default",
        help="Table style (default: default).",
    )

    parser.add_argument(
        "-d",
        "--delimiter",
        default=",",
        help="CSV input delimiter character (default: comma).",
    )

    parser.add_argument(
        "--no-header",
        action="store_true",
        default=False,
        help="Input CSV has no header row; auto-generate field names.",
    )

    parser.add_argument(
        "-a",
        "--align",
        choices=["l", "c", "r"],
        default=None,
        help="Alignment for all columns (l=left, c=center, r=right).",
    )

    parser.add_argument(
        "--no-border",
        action="store_true",
        default=False,
        help="Disable table border.",
    )

    parser.add_argument(
        "--title",
        default=None,
        help="Table title.",
    )

    parser.add_argument(
        "--sortby",
        default=None,
        help="Field name to sort rows by.",
    )

    parser.add_argument(
        "--reversesort",
        action="store_true",
        default=False,
        help="Sort in descending order (requires --sortby).",
    )

    parser.add_argument(
        "--padding",
        type=int,
        default=None,
        help="Padding width on each side of column data.",
    )

    return parser


def main(argv: list[str] | None = None) -> None:
    """Main entry point for the prettytable CLI."""
    parser = create_parser()
    args = parser.parse_args(argv)

    if args.demo:
        run_demo()
        return

    # Read input data
    if args.input_file:
        with open(args.input_file, newline="") as f:
            table = read_csv_input(
                f, delimiter=args.delimiter, has_header=not args.no_header
            )
    elif not sys.stdin.isatty():
        table = read_csv_input(
            sys.stdin, delimiter=args.delimiter, has_header=not args.no_header
        )
    else:
        # No input provided and not piped — run demo
        run_demo()
        return

    # Apply style
    table.set_style(STYLE_MAP[args.style])

    # Apply formatting options
    if args.align:
        table.align = args.align

    if args.no_border:
        table.border = False

    if args.title:
        table.title = args.title

    if args.sortby:
        table.sortby = args.sortby

    if args.reversesort:
        table.reversesort = True

    if args.padding is not None:
        table.padding_width = args.padding

    # Output in requested format
    print(table.get_formatted_string(args.output_format))


if __name__ == "__main__":
    main()
