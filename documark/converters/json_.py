"""JSON (.json) converter - converts structured JSON to Markdown."""

import json

from documark.converters.base import BaseConverter


class JsonConverter(BaseConverter):
    """Convert JSON files to readable Markdown."""

    def convert(self, content: str) -> str:
        try:
            data = json.loads(content)
        except json.JSONDecodeError as e:
            return f"```json\n{content}\n```\n\n> ❌ **JSON parse error**: {e}\n"

        return self._format_json(data, level=0)

    def _format_json(self, data, level: int = 0) -> str:
        """Recursively format JSON data as Markdown."""
        indent = "  " * level
        lines = []

        if isinstance(data, dict):
            if level == 0 and len(data) < 15:
                # Top-level flat dict → table format
                return self._dict_to_table(data)
            for key, value in data.items():
                heading_prefix = "#" * min(level + 2, 6)
                if isinstance(value, (dict, list)):
                    lines.append(f"\n{indent}{heading_prefix} {key}\n")
                    lines.append(self._format_json(value, level + 1))
                else:
                    formatted = self._format_scalar(value)
                    lines.append(f"{indent}- **{key}**: {formatted}")
        elif isinstance(data, list):
            if not data:
                return f"{indent}*Empty list*\n"
            # Check if list contains simple values
            all_simple = all(not isinstance(item, (dict, list)) for item in data)
            if all_simple and len(data) < 50:
                for item in data:
                    lines.append(f"{indent}- {self._format_scalar(item)}")
            else:
                for i, item in enumerate(data):
                    if isinstance(item, (dict, list)):
                        heading_prefix = "#" * min(level + 2, 6)
                        lines.append(f"\n{indent}{heading_prefix} Item {i + 1}\n")
                        lines.append(self._format_json(item, level + 1))
                    else:
                        lines.append(f"{indent}- {self._format_scalar(item)}")
        else:
            lines.append(self._format_scalar(data))

        return "\n".join(lines) + "\n"

    def _dict_to_table(self, data: dict) -> str:
        """Convert a flat dict to a Markdown table."""
        lines = ["| Key | Value |", "| --- | --- |"]
        for key, value in data.items():
            val_str = self._format_scalar(value)
            lines.append(f"| {key} | {val_str} |")
        return "\n".join(lines) + "\n"

    @staticmethod
    def _format_scalar(value) -> str:
        if value is None:
            return "*null*"
        if isinstance(value, bool):
            return f"`{'true' if value else 'false'}`"
        if isinstance(value, (int, float)):
            return f"`{value}`"
        if isinstance(value, str):
            if len(value) > 200:
                return f"```\n{value[:200]}...\n```"
            return value.replace("\n", " ")
        return str(value)

    @property
    def input_extensions(self) -> list[str]:
        return [".json", ".jsonc"]