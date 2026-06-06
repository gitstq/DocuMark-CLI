"""Tests for DocuMark-CLI converters."""

import os
import sys
import tempfile
import unittest

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from documark.cli import (
    get_converter_for_file,
    get_supported_extensions,
    convert_file,
    list_formats,
)
from documark.converters.text import TextConverter
from documark.converters.csv_ import CsvConverter
from documark.converters.json_ import JsonConverter
from documark.converters.xml_ import XmlConverter
from documark.converters.html_ import HtmlConverter
from documark.converters.ini_ import IniConverter
from documark.converters.yaml_ import YamlConverter
from documark.converters.markdown import MarkdownConverter
from documark.utils import detect_file_type, read_file_content


FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


class TestConverterRegistration(unittest.TestCase):
    """Test that all converters are properly registered."""

    def test_all_formats_registered(self):
        extensions = get_supported_extensions()
        self.assertIn(".txt", extensions)
        self.assertIn(".csv", extensions)
        self.assertIn(".json", extensions)
        self.assertIn(".xml", extensions)
        self.assertIn(".html", extensions)
        self.assertIn(".ini", extensions)
        self.assertIn(".yaml", extensions)
        self.assertIn(".md", extensions)

    def test_converter_mapping(self):
        self.assertIsInstance(get_converter_for_file("test.csv"), CsvConverter)
        self.assertIsInstance(get_converter_for_file("test.json"), JsonConverter)
        self.assertIsInstance(get_converter_for_file("test.xml"), XmlConverter)
        self.assertIsInstance(get_converter_for_file("test.html"), HtmlConverter)
        self.assertIsInstance(get_converter_for_file("test.ini"), IniConverter)
        self.assertIsInstance(get_converter_for_file("test.txt"), TextConverter)
        self.assertIsInstance(get_converter_for_file("test.md"), MarkdownConverter)

    def test_unsupported_format(self):
        self.assertIsNone(get_converter_for_file("test.xyz"))

    def test_detect_file_type(self):
        self.assertEqual(detect_file_type("test.csv"), ".csv")
        self.assertEqual(detect_file_type("test.JSON"), ".json")
        self.assertEqual(detect_file_type("/path/to/file.HTML"), ".html")


class TestTextConverter(unittest.TestCase):
    """Test TextConverter."""

    def setUp(self):
        self.converter = TextConverter()

    def test_plain_text_conversion(self):
        content = "Hello World\nThis is a test."
        result = self.converter.convert(content)
        self.assertIn("Hello World", result)
        self.assertTrue(result.endswith("\n"))

    def test_empty_content(self):
        result = self.converter.convert("")
        self.assertIn("\n", result)


class TestCsvConverter(unittest.TestCase):
    """Test CsvConverter."""

    def setUp(self):
        self.converter = CsvConverter()

    def test_csv_conversion(self):
        content = "name,age\nAlice,30\nBob,25"
        result = self.converter.convert(content)
        self.assertIn("| name | age |", result)
        self.assertIn("| --- | --- |", result)
        self.assertIn("Alice", result)
        self.assertIn("Bob", result)

    def test_csv_with_unicode(self):
        content = "姓名,年龄\n张三,28\n李四,22"
        result = self.converter.convert(content)
        self.assertIn("张三", result)
        self.assertIn("李四", result)


class TestJsonConverter(unittest.TestCase):
    """Test JsonConverter."""

    def setUp(self):
        self.converter = JsonConverter()

    def test_json_object(self):
        content = '{"name": "DocuMark", "version": "1.0", "author": "gitstq"}'
        result = self.converter.convert(content)
        self.assertIn("DocuMark", result)

    def test_json_array(self):
        content = '["a", "b", "c"]'
        result = self.converter.convert(content)
        self.assertIn("a", result)
        self.assertIn("b", result)

    def test_invalid_json(self):
        content = "not json"
        result = self.converter.convert(content)
        self.assertIn("JSON parse error", result)


class TestXmlConverter(unittest.TestCase):
    """Test XmlConverter."""

    def setUp(self):
        self.converter = XmlConverter()

    def test_xml_conversion(self):
        content = "<root><item id=\"1\">Hello</item></root>"
        result = self.converter.convert(content)
        self.assertIn("XML Document", result)
        self.assertIn("root", result)

    def test_invalid_xml(self):
        content = "<root><invalid>"
        result = self.converter.convert(content)
        self.assertIn("XML parse error", result)


class TestHtmlConverter(unittest.TestCase):
    """Test HtmlConverter."""

    def setUp(self):
        self.converter = HtmlConverter()

    def test_html_basic(self):
        content = "<h1>Title</h1><p>Paragraph text</p>"
        result = self.converter.convert(content)
        self.assertIn("Title", result)
        self.assertIn("Paragraph", result)

    def test_html_with_list(self):
        content = "<ul><li>Item 1</li><li>Item 2</li></ul>"
        result = self.converter.convert(content)
        self.assertIn("Item 1", result)
        self.assertIn("Item 2", result)

    def test_html_with_table(self):
        content = "<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>"
        result = self.converter.convert(content)
        self.assertIn("A", result)
        self.assertIn("B", result)
        self.assertIn("1", result)


class TestFileConversion(unittest.TestCase):
    """Test end-to-end file conversion."""

    def test_convert_csv_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.csv")
        self.assertTrue(os.path.exists(input_path))
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("张三", content)
            self.assertIn("Jane Smith", content)
        finally:
            os.unlink(output_path)

    def test_convert_json_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.json")
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("DocuMark-CLI", content)
        finally:
            os.unlink(output_path)

    def test_convert_xml_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.xml")
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("Python Programming", content)
        finally:
            os.unlink(output_path)

    def test_convert_html_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.html")
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("DocuMark-CLI", content)
        finally:
            os.unlink(output_path)

    def test_convert_ini_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.ini")
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("DocuMark-CLI", content)
        finally:
            os.unlink(output_path)

    def test_convert_yaml_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.yaml")
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("DocuMark-CLI", content)
        finally:
            os.unlink(output_path)

    def test_convert_txt_file(self):
        input_path = os.path.join(FIXTURES_DIR, "sample.txt")
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
            output_path = tmp.name
        try:
            result = convert_file(input_path, output_path)
            self.assertTrue(os.path.exists(result))
            content = read_file_content(result)
            self.assertIn("纯文本文件", content)
        finally:
            os.unlink(output_path)


if __name__ == "__main__":
    unittest.main()