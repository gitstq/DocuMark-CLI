"""HTML (.html) converter - converts HTML to Markdown."""

import re
from html.parser import HTMLParser

from documark.converters.base import BaseConverter


class _HtmlToMarkdownParser(HTMLParser):
    """HTML parser that extracts Markdown-formatted text."""

    def __init__(self):
        super().__init__()
        self.output = []
        self._list_stack = []  # Track nested lists
        self._in_code = False
        self._in_pre = False
        self._in_paragraph = False
        self._in_heading = False
        self._heading_level = 0
        self._skip_newlines = 0
        self._link_href = None
        self._link_text = None
        self._in_link = False
        self._img_alt = None
        self._img_src = None
        self._in_img = False
        self._table_cells = []
        self._table_rows = []
        self._in_table = False
        self._in_table_row = False
        self._in_table_cell = False
        self._cell_text = ""
        self._list_item_counters = {}  # Track ol counters

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        tag = tag.lower()

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._heading_level = int(tag[1])
            self._in_heading = True
            self._ensure_newline(2)
        elif tag == "p":
            self._in_paragraph = True
            self._ensure_newline(1)
        elif tag == "br":
            self.output.append("  \n")
        elif tag == "hr":
            self._ensure_newline(1)
            self.output.append("---\n")
            self._ensure_newline(1)
        elif tag in ("ul", "ol"):
            self._list_stack.append({"type": tag, "counter": 0})
        elif tag == "li":
            self._ensure_newline(1)
        elif tag == "pre":
            self._in_pre = True
            self._ensure_newline(1)
            self.output.append("```\n")
        elif tag == "code":
            if not self._in_pre:
                self.output.append("`")
                self._in_code = True
        elif tag == "a":
            self._in_link = True
            self._link_text = ""
            self._link_href = attrs_dict.get("href", "")
        elif tag == "img":
            self._in_img = True
            alt = attrs_dict.get("alt", "")
            src = attrs_dict.get("src", "")
            self.output.append(f"![{alt}]({src})")
            self._in_img = False
        elif tag in ("b", "strong"):
            self.output.append("**")
        elif tag in ("i", "em"):
            self.output.append("*")
        elif tag in ("u", "ins"):
            self.output.append("<u>")
        elif tag == "del":
            self.output.append("~~")
        elif tag in ("blockquote", "q"):
            self._ensure_newline(1)
        elif tag == "table":
            self._in_table = True
            self._table_rows = []
            self._ensure_newline(1)
        elif tag == "tr":
            self._in_table_row = True
            self._table_cells = []
        elif tag in ("td", "th"):
            self._in_table_cell = True
            self._cell_text = ""
        elif tag == "div":
            self._ensure_newline(1)
        elif tag in ("span", "font", "center"):
            pass  # Inline, no special handling
        else:
            self._ensure_newline(1)

    def handle_endtag(self, tag):
        tag = tag.lower()

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._in_heading = False
            self._heading_level = 0
            self._ensure_newline(2)
        elif tag == "p":
            self._in_paragraph = False
            self._ensure_newline(1)
        elif tag in ("ul", "ol"):
            if self._list_stack:
                self._list_stack.pop()
            self._ensure_newline(1)
        elif tag == "li":
            pass
        elif tag == "pre":
            if self.output and self.output[-1].endswith("\n"):
                self.output.append("```\n")
            else:
                self.output.append("\n```\n")
            self._in_pre = False
            self._ensure_newline(1)
        elif tag == "code":
            if self._in_code:
                self.output.append("`")
                self._in_code = False
        elif tag == "a":
            if self._in_link and self._link_href:
                text = self._link_text or ""
                href = self._link_href
                if text and href:
                    self.output.append(f"[{text}]({href})")
                elif href:
                    self.output.append(f"<{href}>")
            self._in_link = False
            self._link_href = None
            self._link_text = None
        elif tag in ("b", "strong"):
            self.output.append("**")
        elif tag in ("i", "em"):
            self.output.append("*")
        elif tag in ("u", "ins"):
            self.output.append("</u>")
        elif tag == "del":
            self.output.append("~~")
        elif tag in ("blockquote", "q"):
            self._ensure_newline(1)
        elif tag == "table":
            self._in_table = False
            self._render_table()
            self._ensure_newline(1)
        elif tag == "tr":
            self._in_table_row = False
            self._table_rows.append(list(self._table_cells))
        elif tag in ("td", "th"):
            self._in_table_cell = False
            self._table_cells.append(self._cell_text.strip())
            self._cell_text = ""

    def handle_data(self, data):
        if self._in_pre:
            self.output.append(data)
            return
        if self._in_table_cell:
            self._cell_text += data
            return
        if self._in_link:
            self._link_text = (self._link_text or "") + data

        if self._in_heading:
            heading_markup = "#" * self._heading_level
            self.output.append(f"{heading_markup} {data}")
        elif self._in_paragraph:
            self.output.append(data)
        elif self._list_stack:
            current_list = self._list_stack[-1]
            if current_list["type"] == "ol":
                current_list["counter"] += 1
                self.output.append(f"{current_list['counter']}. {data}\n")
            else:
                self.output.append(f"- {data}\n")
        else:
            stripped = data.strip()
            if stripped:
                self.output.append(data)

    def _ensure_newline(self, count=1):
        """Ensure we have at least `count` trailing newlines."""
        result = "".join(self.output).rstrip("\n")
        if result:
            self.output.clear()
            self.output.append(result)
        self.output.append("\n" * count)

    def _render_table(self):
        """Render accumulated table rows as Markdown."""
        if not self._table_rows:
            return

        # Determine max columns
        max_cols = max(len(row) for row in self._table_rows)

        # Use first row as header
        header = self._table_rows[0]
        # Pad to max_cols
        while len(header) < max_cols:
            header.append("")

        self.output.append("| " + " | ".join(header) + " |\n")
        self.output.append("| " + " | ".join(["---"] * max_cols) + " |\n")

        for row in self._table_rows[1:]:
            while len(row) < max_cols:
                row.append("")
            # Escape pipe characters
            escaped = [c.replace("|", "\\|") for c in row]
            self.output.append("| " + " | ".join(escaped) + " |\n")


class HtmlConverter(BaseConverter):
    """Convert HTML files to Markdown."""

    def convert(self, content: str) -> str:
        parser = _HtmlToMarkdownParser()
        try:
            parser.feed(content)
        except Exception:
            # Fallback: strip tags and return plain text
            text = re.sub(r"<[^>]+>", "", content)
            return text.strip() + "\n"

        result = "".join(parser.output).strip()
        # Clean up excessive blank lines
        result = re.sub(r"\n{4,}", "\n\n\n", result)
        return result + "\n"

    @property
    def input_extensions(self) -> list[str]:
        return [".html", ".htm", ".xhtml"]