"""DocuMark-CLI - Main command-line interface."""

import argparse
import os
import sys
import time

from documark import __version__
from documark.converters.base import BaseConverter
from documark.converters.text import TextConverter
from documark.converters.csv_ import CsvConverter
from documark.converters.json_ import JsonConverter
from documark.converters.xml_ import XmlConverter
from documark.converters.html_ import HtmlConverter
from documark.converters.ini_ import IniConverter
from documark.converters.yaml_ import YamlConverter
from documark.converters.markdown import MarkdownConverter
from documark.utils import (
    detect_file_type,
    ensure_output_path,
    read_file_content,
    write_file_content,
    count_lines,
    format_file_size,
    glob_files,
)
from documark.watcher import FileWatcher


# Registry of all converters
_CONVERTERS: list[BaseConverter] = [
    MarkdownConverter(),
    TextConverter(),
    CsvConverter(),
    JsonConverter(),
    XmlConverter(),
    HtmlConverter(),
    IniConverter(),
    YamlConverter(),
]


def _build_extension_map() -> dict[str, BaseConverter]:
    """Build mapping of file extension -> converter."""
    mapping = {}
    for converter in _CONVERTERS:
        for ext in converter.input_extensions:
            mapping[ext] = converter
    return mapping


_EXTENSION_MAP = _build_extension_map()


def get_supported_extensions() -> set[str]:
    """Get all supported file extensions."""
    return set(_EXTENSION_MAP.keys())


def get_converter_for_file(file_path: str) -> BaseConverter | None:
    """Get the appropriate converter for a file."""
    ext = detect_file_type(file_path)
    return _EXTENSION_MAP.get(ext)


def convert_file(input_path: str, output_path: str | None = None, verbose: bool = False) -> str:
    """Convert a single file to Markdown.

    Args:
        input_path: Path to input file.
        output_path: Optional output path. Auto-generated if None.
        verbose: Whether to print progress info.

    Returns:
        Output file path.
    """
    if not os.path.exists(input_path):
        print(f"❌ Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    converter = get_converter_for_file(input_path)
    if converter is None:
        print(
            f"❌ Error: Unsupported file format: {input_path}",
            file=sys.stderr,
        )
        print(f"   Supported extensions: {', '.join(sorted(get_supported_extensions()))}")
        sys.exit(1)

    content = read_file_content(input_path)
    if not content:
        if verbose:
            print(f"  ℹ️  Empty file: {input_path}")
        return ""

    result = converter.convert(content)
    output_path = output_path or ensure_output_path(input_path, None)

    write_file_content(output_path, result)

    if verbose:
        input_size = format_file_size(input_path)
        in_lines = count_lines(content)
        out_lines = count_lines(result)
        print(
            f"  ✅ {os.path.basename(input_path)} "
            f"({input_size}, {in_lines} lines) → "
            f"{os.path.basename(output_path)} ({out_lines} lines)"
        )

    return output_path


def convert_directory(
    input_dir: str,
    output_dir: str | None = None,
    recursive: bool = False,
    verbose: bool = False,
) -> list[str]:
    """Convert all supported files in a directory.

    Args:
        input_dir: Input directory path.
        output_dir: Output directory path. If None, saves alongside originals.
        recursive: Whether to search recursively.
        verbose: Whether to print progress.

    Returns:
        List of output file paths.
    """
    if not os.path.isdir(input_dir):
        print(f"❌ Error: Directory not found: {input_dir}", file=sys.stderr)
        sys.exit(1)

    supported = get_supported_extensions()
    if recursive:
        files = glob_files(input_dir, supported)
    else:
        files = []
        for f in sorted(os.listdir(input_dir)):
            full = os.path.join(input_dir, f)
            if os.path.isfile(full) and detect_file_type(full) in supported:
                files.append(full)

    if not files:
        print(f"  ℹ️  No supported files found in {input_dir}")
        return []

    output_files = []
    total = len(files)

    if verbose:
        print(f"\n📁 Converting {total} file(s)...\n")

    for i, file_path in enumerate(files, 1):
        try:
            if output_dir:
                rel_path = os.path.relpath(file_path, input_dir)
                out_path = ensure_output_path(
                    file_path, os.path.join(output_dir, os.path.dirname(rel_path))
                )
            else:
                out_path = ensure_output_path(file_path, None)

            result = convert_file(file_path, out_path, verbose=verbose)
            if result:
                output_files.append(result)
        except Exception as e:
            print(f"  ❌ Error converting {file_path}: {e}", file=sys.stderr)

    if verbose:
        print(f"\n✅ Done! {len(output_files)}/{total} files converted successfully.\n")

    return output_files


def run_watch(
    paths: list[str],
    output_dir: str | None = None,
    recursive: bool = False,
    verbose: bool = False,
):
    """Watch files/directories and auto-convert on changes.

    Args:
        paths: List of file/directory paths to watch.
        output_dir: Output directory.
        recursive: Whether to watch directories recursively.
        verbose: Whether to print progress.
    """
    print(f"\n👀 Watching {len(paths)} path(s) for changes...")
    print(f"   Press Ctrl+C to stop.\n")

    def on_change(event_type: str, file_path: str):
        if event_type in ("modified", "created"):
            converter = get_converter_for_file(file_path)
            if converter is None:
                return
            timestamp = time.strftime("%H:%M:%S")
            try:
                if output_dir:
                    rel = os.path.relpath(file_path, os.path.commonpath(paths))
                    out = ensure_output_path(file_path, os.path.join(output_dir, os.path.dirname(rel)))
                else:
                    out = ensure_output_path(file_path, None)
                result = convert_file(file_path, out, verbose=False)
                if result:
                    print(f"  [{timestamp}] 🔄 {os.path.basename(file_path)} → {os.path.basename(out)}")
            except Exception as e:
                print(f"  [{timestamp}] ❌ {os.path.basename(file_path)}: {e}")

    watcher = FileWatcher(paths, on_change)
    try:
        watcher.start()
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 Watcher stopped.")
        watcher.stop()


def list_formats():
    """Display all supported formats."""
    print(f"\n📋 DocuMark-CLI v{__version__} - Supported Formats\n")
    print(f"  {'Format':<20} {'Extensions':<30} {'Description'}")
    print(f"  {'-'*20} {'-'*30} {'-'*40}")
    for converter in _CONVERTERS:
        exts = ", ".join(converter.input_extensions)
        desc = converter.display_name
        if not exts:
            exts = "(passthrough)"
        print(f"  {desc:<20} {exts:<30} {converter.__class__.__doc__ or ''}")
    print()


def create_arg_parser() -> argparse.ArgumentParser:
    """Create the argument parser."""
    parser = argparse.ArgumentParser(
        prog="documark",
        description="📝 DocuMark-CLI - Lightweight Zero-Dependency Document to Markdown Converter",
        epilog="For more info: https://github.com/gitstq/DocuMark-CLI",
    )

    parser.add_argument(
        "input",
        nargs="?",
        help="Input file or directory path",
    )

    parser.add_argument(
        "-o", "--output",
        help="Output file or directory path",
    )

    parser.add_argument(
        "-r", "--recursive",
        action="store_true",
        help="Process directories recursively",
    )

    parser.add_argument(
        "-w", "--watch",
        action="store_true",
        help="Watch file(s) for changes and auto-convert",
    )

    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Suppress progress output",
    )

    parser.add_argument(
        "--list-formats",
        action="store_true",
        help="List all supported formats and exit",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"DocuMark-CLI v{__version__}",
    )

    return parser


def main():
    """Main entry point for DocuMark-CLI."""
    parser = create_arg_parser()
    args = parser.parse_args()

    # Handle --list-formats
    if args.list_formats:
        list_formats()
        return

    # No input provided
    if not args.input:
        parser.print_help()
        return

    verbose = not args.quiet
    input_path = args.input

    # Single file conversion
    if os.path.isfile(input_path):
        converter = get_converter_for_file(input_path)
        if converter is None:
            print(f"❌ Unsupported file format: {input_path}", file=sys.stderr)
            print(f"   Supported: {', '.join(sorted(get_supported_extensions()))}")
            sys.exit(1)

        if args.watch:
            run_watch([input_path], args.output, verbose=verbose)
        else:
            if verbose:
                print(f"\n🔄 Converting: {input_path}")
            output = convert_file(input_path, args.output, verbose=verbose)
            if output and verbose:
                print(f"\n✅ Output: {output}\n")

    # Directory conversion
    elif os.path.isdir(input_path):
        if args.watch:
            run_watch([input_path], args.output, recursive=args.recursive, verbose=verbose)
        else:
            output_files = convert_directory(
                input_path, args.output,
                recursive=args.recursive, verbose=verbose,
            )
            if not verbose and output_files:
                for f in output_files:
                    print(f)

    # Invalid input
    else:
        print(f"❌ Error: '{input_path}' does not exist.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()