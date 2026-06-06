"""Plain text (.txt) converter - wraps content in code block."""

from documark.converters.base import BaseConverter


class TextConverter(BaseConverter):
    """Convert plain text to Markdown."""

    def convert(self, content: str) -> str:
        lines = content.split("\n")
        # Try to detect a title from first non-empty line
        title = None
        body_lines = []
        for i, line in enumerate(lines):
            stripped = line.strip()
            if not stripped:
                body_lines.append(line)
                continue
            if title is None and len(stripped) < 100 and i < 3:
                title = stripped
            else:
                body_lines.append(line)

        parts = []
        if title:
            parts.append(f"# {title}\n")
        if body_lines:
            text = "\n".join(body_lines).strip()
            # If content is short, use regular text; otherwise use code block
            if len(text) < 500:
                parts.append(text)
            else:
                parts.append("```text")
                parts.append(text)
                parts.append("```")
        return "\n\n".join(parts) + "\n"

    @property
    def input_extensions(self) -> list[str]:
        return [".txt", ".text", ".log"]