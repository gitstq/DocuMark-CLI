"""Markdown (.md) converter - passes through existing Markdown."""

from documark.converters.base import PassthroughConverter


class MarkdownConverter(PassthroughConverter):
    """Passthrough converter for Markdown files."""

    @property
    def input_extensions(self) -> list[str]:
        return [".md", ".markdown", ".mdown", ".mdwn", ".mkd", ".mkdn"]

    @property
    def display_name(self) -> str:
        return "Markdown"