"""YAML (.yaml, .yml) converter - simple YAML to Markdown."""

import re

from documark.converters.base import BaseConverter


class YamlConverter(BaseConverter):
    """Convert YAML files to Markdown.

    Uses a pure-Python parser (no PyYAML dependency).
    Handles common YAML patterns: scalars, lists, nested dictionaries.
    """

    def convert(self, content: str) -> str:
        try:
            data = self._parse_yaml(content)
        except Exception:
            return f"```yaml\n{content}\n```\n"
        return self._format(data, level=0)

    def _parse_yaml(self, content: str):
        """Simple YAML parser for common patterns."""
        lines = content.split("\n")
        root = {}
        stack = [(0, root, "key")]  # (indent, parent_dict, insertion_mode)
        # Track list indices
        list_stack = []

        for line in lines:
            stripped = line.rstrip()
            if not stripped or stripped.strip().startswith("#"):
                continue

            indent = len(line) - len(line.lstrip())
            stripped_content = stripped.strip()

            # Detect list item
            list_match = re.match(r"^-\s+(.*)", stripped_content)
            # Detect key-value
            kv_match = re.match(r"^([^:#]+?):\s*(.*)", stripped_content)
            # Detect key only (value on next line)
            key_only_match = re.match(r"^([^:#]+?):\s*$", stripped_content)

            # Pop stack to correct indent level
            while stack and stack[-1][0] >= indent:
                stack.pop()

            if list_match:
                item = list_match.group(1).strip()
                # Add to the nearest list
                parent_indent, parent, mode = stack[-1] if stack else (0, root, "key")
                if "items" not in parent:
                    parent["items"] = []
                parent["items"].append(self._parse_scalar(item))
            elif kv_match:
                key = kv_match.group(1).strip()
                value = kv_match.group(2).strip()
                parent_indent, parent, mode = stack[-1] if stack else (0, root, "key")
                if not value:
                    # Value may be nested content
                    parent[key] = {}
                    stack.append((indent, parent[key], "key"))
                elif value == "|" or value == ">" or value.startswith("|-"):
                    # Block scalar - collect next lines
                    parent[key] = self._collect_block(lines, lines.index(line) + 1, indent + 1)
                elif value.startswith("[") and value.endswith("]"):
                    # Inline list
                    items = [x.strip().strip("'\"") for x in value[1:-1].split(",") if x.strip()]
                    parent[key] = [self._parse_scalar(x) for x in items]
                else:
                    parent[key] = self._parse_scalar(value)
            elif key_only_match:
                key = key_only_match.group(1).strip()
                parent_indent, parent, mode = stack[-1] if stack else (0, root, "key")
                parent[key] = {}
                stack.append((indent, parent[key], "key"))

        return root

    def _parse_scalar(self, value: str):
        """Parse a YAML scalar value."""
        if not value or value.lower() in ("null", "~", ""):
            return None
        if value.lower() == "true":
            return True
        if value.lower() == "false":
            return False
        try:
            if "." in value:
                return float(value)
            return int(value)
        except ValueError:
            pass
        # Strip quotes
        if (value.startswith('"') and value.endswith('"')) or \
           (value.startswith("'") and value.endswith("'")):
            return value[1:-1]
        return value

    def _collect_block(self, lines, start_idx, base_indent):
        """Collect block scalar content."""
        block_lines = []
        for i in range(start_idx, len(lines)):
            stripped = lines[i]
            actual_indent = len(stripped) - len(stripped.lstrip())
            if not stripped.strip():
                block_lines.append("")
            elif actual_indent < base_indent:
                break
            else:
                block_lines.append(stripped.strip())
        return "\n".join(block_lines)

    def _format(self, data, level: int = 0) -> str:
        """Format parsed YAML data as Markdown."""
        indent = "  " * level
        lines = []

        if isinstance(data, dict):
            if level == 0 and len(data) <= 10:
                lines.append("| Key | Value |")
                lines.append("| --- | --- |")
                for key, value in data.items():
                    if not isinstance(value, (dict, list)):
                        lines.append(f"| {key} | {self._scalar_to_str(value)} |")
                if len(lines) > 2:
                    return "\n".join(lines) + "\n"

            for key, value in data.items():
                heading = "#" * min(level + 2, 6)
                if isinstance(value, dict):
                    lines.append(f"\n{indent}{heading} {key}\n")
                    lines.append(self._format(value, level + 1))
                elif isinstance(value, list):
                    lines.append(f"\n{indent}{heading} {key}\n")
                    for item in value:
                        if isinstance(item, dict):
                            lines.append(f"{indent}  - {self._format(item, level + 2)}")
                        else:
                            lines.append(f"{indent}  - {self._scalar_to_str(item)}")
                else:
                    lines.append(f"{indent}- **{key}**: {self._scalar_to_str(value)}")
        elif isinstance(data, list):
            for item in data:
                if isinstance(item, dict):
                    lines.append(self._format(item, level))
                else:
                    lines.append(f"{indent}- {self._scalar_to_str(item)}")
        else:
            lines.append(self._scalar_to_str(data))

        return "\n".join(lines) + "\n"

    @staticmethod
    def _scalar_to_str(value) -> str:
        if value is None:
            return "*null*"
        if isinstance(value, bool):
            return f"`{'true' if value else 'false'}`"
        if isinstance(value, str):
            if "\n" in value:
                return f"\n```\n{value}\n```"
            return value
        return str(value)

    @property
    def input_extensions(self) -> list[str]:
        return [".yaml", ".yml"]