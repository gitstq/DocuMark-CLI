"""Base converter class for all format converters."""

from abc import ABC, abstractmethod


class BaseConverter(ABC):
    """Abstract base class for document format converters."""

    @abstractmethod
    def convert(self, content: str) -> str:
        """Convert input content string to Markdown format.

        Args:
            content: Raw file content as string.

        Returns:
            Converted Markdown string.
        """
        ...

    @property
    @abstractmethod
    def input_extensions(self) -> list[str]:
        """List of file extensions this converter handles."""
        ...

    @property
    def display_name(self) -> str:
        """Human-readable name for this converter."""
        return self.__class__.__name__.replace("Converter", "")


class PassthroughConverter(BaseConverter):
    """A converter that passes content through unchanged."""

    def convert(self, content: str) -> str:
        return content

    @property
    def input_extensions(self) -> list[str]:
        return []

    @property
    def display_name(self) -> str:
        return "Passthrough"