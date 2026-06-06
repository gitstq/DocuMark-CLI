"""XML (.xml) converter - converts XML to Markdown."""

import xml.etree.ElementTree as ET
from xml.parsers.expat import ExpatError

from documark.converters.base import BaseConverter


class XmlConverter(BaseConverter):
    """Convert XML files to Markdown."""

    def convert(self, content: str) -> str:
        try:
            root = ET.fromstring(content)
        except (ET.ParseError, ExpatError) as e:
            return f"```xml\n{content}\n```\n\n> ❌ **XML parse error**: {e}\n"

        lines = [f"# XML Document: `{root.tag}`\n"]
        self._format_element(root, lines, level=1)
        return "".join(lines)

    def _format_element(self, elem, lines, level: int = 1):
        """Recursively format an XML element as Markdown."""
        indent = "  " * level
        tag = elem.tag

        # Get attributes
        if elem.attrib:
            attrs_str = " ".join(f'{k}="{v}"' for k, v in elem.attrib.items())
            heading = f"{indent}- **`<{tag}`** {attrs_str}"
        else:
            heading = f"{indent}- **`<{tag}>`**"

        # Get text content
        text = (elem.text or "").strip()
        children = list(elem)

        if not children and not text:
            lines.append(f"{heading}\n")
        elif not children and text:
            if len(text) < 100:
                lines.append(f"{heading}: {text}\n")
            else:
                lines.append(f"{heading}\n")
                lines.append(f"{indent}  ```\n{indent}  {text[:500]}\n{indent}  ```\n")
        elif children:
            lines.append(f"{heading}\n")
            for child in children:
                self._format_element(child, lines, level + 1)

    @property
    def input_extensions(self) -> list[str]:
        return [".xml", ".plist", ".svg"]

    @property
    def display_name(self) -> str:
        return "XML"