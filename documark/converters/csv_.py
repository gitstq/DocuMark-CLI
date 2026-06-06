"""CSV (.csv) converter - converts to Markdown table."""

import csv
import io

from documark.converters.base import BaseConverter


class CsvConverter(BaseConverter):
    """Convert CSV files to Markdown tables."""

    def convert(self, content: str) -> str:
        # Detect delimiter
        dialect = self._detect_dialect(content)
        reader = csv.reader(io.StringIO(content), dialect)

        rows = []
        for row in reader:
            rows.append(row)

        if not rows:
            return "*Empty CSV file*\n"

        # Build Markdown table
        lines = []
        # Header row
        header = rows[0]
        lines.append("| " + " | ".join(self._escape_cell(c) for c in header) + " |")
        # Separator
        lines.append("| " + " | ".join("---" for _ in header) + " |")
        # Data rows
        for row in rows[1:]:
            # Pad or truncate to match header length
            padded = list(row) + [""] * (len(header) - len(row))
            padded = padded[: len(header)]
            lines.append("| " + " | ".join(self._escape_cell(c) for c in padded) + " |")

        result = "\n".join(lines)
        stats = f"\n\n> 📊 **{len(rows) - 1} rows** × **{len(header)} columns**"
        return result + stats + "\n"

    def _detect_dialect(self, content: str) -> csv.Dialect:
        """Auto-detect CSV dialect (delimiter, quoting, etc.)."""
        sample = content[:4096]
        try:
            sniffer = csv.Sniffer()
            dialect = sniffer.sniff(sample)
            return dialect
        except csv.Error:
            class SimpleDialect(csv.Dialect):
                delimiter = ","
                quotechar = '"'
                doublequote = True
                skipinitialspace = True
                lineterminator = "\n"
                quoting = csv.QUOTE_MINIMAL
            return SimpleDialect()

    @staticmethod
    def _escape_cell(cell: str) -> str:
        """Escape special characters in table cell."""
        cell = cell.replace("|", "\\|")
        cell = cell.replace("\n", "<br>")
        return cell.strip()

    @property
    def input_extensions(self) -> list[str]:
        return [".csv", ".tsv"]