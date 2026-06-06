"""INI/TOML/CFG (.ini, .cfg, .toml) converter."""

import configparser
import io
import re

from documark.converters.base import BaseConverter


class IniConverter(BaseConverter):
    """Convert INI/TOML/CFG config files to Markdown."""

    def convert(self, content: str) -> str:
        result_parts = []

        # Try to detect if this is TOML-style
        is_toml_like = "[toml]" in content.lower() or bool(
            re.search(r'^\w+\s*=\s*"[^"]*"', content, re.MULTILINE)
        )

        if is_toml_like:
            return self._convert_toml_like(content)
        else:
            return self._convert_ini(content)

    def _convert_ini(self, content: str) -> str:
        """Convert INI-style config to Markdown."""
        config = configparser.ConfigParser(allow_no_value=True)

        try:
            config.read_string(content)
        except configparser.Error:
            # Manual fallback parsing
            return self._convert_ini_manual(content)

        lines = []
        for section in config.sections():
            lines.append(f"## [{section}]\n")
            for key, value in config.items(section):
                if value is None:
                    lines.append(f"- **{key}**\n")
                else:
                    lines.append(f"- **{key}**: `{value}`\n")
            lines.append("")

        return "".join(lines) if config.sections() else self._convert_ini_manual(content)

    def _convert_ini_manual(self, content: str) -> str:
        """Manual INI parsing when configparser fails."""
        lines = []
        current_section = "Global"
        for line in content.split("\n"):
            stripped = line.strip()
            if not stripped or stripped.startswith(";") or stripped.startswith("#"):
                if stripped.startswith(";") or stripped.startswith("#"):
                    if not lines or not lines[-1].startswith("> "):
                        lines.append(f"> {stripped.lstrip(';#').strip()}")
                continue
            section_match = re.match(r"^\[(.+)]", stripped)
            if section_match:
                current_section = section_match.group(1)
                lines.append(f"\n## [{current_section}]\n")
                continue
            kv_match = re.match(r"^([^=]+?)\s*=\s*(.*)", stripped)
            if kv_match:
                key, value = kv_match.groups()
                lines.append(f"- **{key.strip()}**: `{value.strip()}`")
            else:
                lines.append(f"- {stripped}")

        return "\n".join(lines) + "\n"

    def _convert_toml_like(self, content: str) -> str:
        """Convert TOML-style content to Markdown."""
        lines = []
        current_section = "root"
        for line in content.split("\n"):
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or stripped.startswith("//"):
                continue
            section_match = re.match(r"^\[(.+)]", stripped)
            if section_match:
                current_section = section_match.group(1)
                lines.append(f"\n## `{current_section}`\n")
                continue
            array_match = re.match(r"^\[\[(.+)]]", stripped)
            if array_match:
                current_section = array_match.group(1)
                lines.append(f"\n### `{current_section}` (array)\n")
                continue
            kv_match = re.match(r"^([^=#]+?)\s*=\s*(.*)", stripped)
            if kv_match:
                key, value = kv_match.groups()
                lines.append(f"- **{key.strip()}**: `{value.strip()}`")

        return "\n".join(lines) + "\n"

    @property
    def input_extensions(self) -> list[str]:
        return [".ini", ".cfg", ".conf", ".toml"]