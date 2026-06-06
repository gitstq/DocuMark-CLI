<div align="center">

# 📝 DocuMark-CLI

**Lightweight Zero-Dependency Document to Markdown Converter**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![PyPI](https://img.shields.io/badge/PyPI-1.0.0-orange.svg)]()

[English](README.md) | [简体中文](README_zh-CN.md) | [繁體中文](README_zh-TW.md)

---

**Convert CSV, JSON, XML, HTML, YAML, TOML, INI, and plain text to beautiful Markdown — with zero external dependencies!**

</div>

---

## 🎉 Introduction

**DocuMark-CLI** is a lightweight, zero-dependency command-line tool that converts various document formats to clean, readable Markdown. Inspired by the trending open-source project [microsoft/markitdown](https://github.com/microsoft/markitdown), DocuMark-CLI is designed with **zero external dependencies** (pure Python standard library), making it instantly runnable on any system with Python installed.

### 💡 Why DocuMark-CLI?

- **Markdown is everywhere** — used in GitHub repos, documentation sites, AI context windows, and note-taking apps
- **Format fragmentation** — data lives in CSV, JSON, XML, HTML, config files, and plain text
- **No dependency hell** — pure Python, zero `pip install` requirements beyond the tool itself
- **Developer-friendly** — batch processing, recursive directory scanning, and auto-watch mode
- **Chinese-optimized** — proper character encoding support for Chinese, Japanese, and Korean text

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| **🎯 Zero Dependencies** | Pure Python standard library — no third-party packages needed |
| **📋 8+ Format Support** | CSV, TSV, JSON, XML, HTML, YAML, TOML/INI, TXT, Markdown passthrough |
| **🏃 Batch Processing** | Convert entire directories with one command |
| **🔍 Recursive Mode** | Process nested directory structures automatically |
| **👀 Watch Mode** | Auto-convert files when they change (great for live editing workflows) |
| **🌏 Multi-language** | Excellent support for CJK (Chinese, Japanese, Korean) character encoding |
| **📊 Smart Formatting** | CSV→tables, JSON→key-value listings, XML→structured trees, HTML→clean markdown |
| **📁 Auto-encoding Detection** | Automatically detects UTF-8, GBK, GB2312, Shift-JIS, and more |
| **🐧 Cross-Platform** | Works on Windows, macOS, and Linux |

---

## 🚀 Quick Start

### Requirements

- Python 3.8 or higher

### Installation

```bash
# Install via pip
pip install documark-cli

# Or run directly from source
git clone https://github.com/gitstq/DocuMark-CLI.git
cd DocuMark-CLI
python -m documark --help
```

### Basic Usage

```bash
# Convert a single file
documark input.csv

# Convert with custom output path
documark input.json -o output.md

# Batch convert all files in a directory
documark ./documents/ --recursive

# Pipe output
documark input.csv --quiet 2>/dev/null
```

---

## 📖 Detailed Usage Guide

### Single File Conversion

```bash
# CSV to Markdown table
documark data.csv

# JSON to structured Markdown
documark config.json -o config.md

# HTML to clean Markdown
documark article.html

# XML to Markdown tree
documark data.xml

# YAML to Markdown
documark config.yaml -o output.md

# INI/TOML config to Markdown
documark settings.ini
```

### Directory Batch Conversion

```bash
# Convert all supported files in current directory
documark ./

# Recursive conversion
documark ./docs/ --recursive

# Save all output to a specific directory
documark ./docs/ --recursive -o ./markdown_output/
```

### Watch Mode (Live Conversion)

```bash
# Watch a single file
documark notes.csv --watch

# Watch a directory (auto-convert new/modified files)
documark ./data/ --watch --recursive

# Watch with custom output directory
documark ./data/ --watch -o ./output/
```

### Listing Supported Formats

```bash
documark --list-formats
```

### Common Scenarios

```mermaid
graph LR
    A[CSV Files] --> D[DocuMark-CLI]
    B[JSON Data] --> D
    C[HTML Pages] --> D
    E[XML/Config] --> D
    F[YAML Files] --> D
    D --> G[✨ Clean Markdown]
```

**Example: Convert a CSV file with Chinese content**

```bash
# Input: users.csv
# 姓名,年龄,城市
# 张三,28,北京
# 李四,22,上海

documark users.csv
```

**Output:**
```markdown
| 姓名 | 年龄 | 城市 |
| --- | --- | --- |
| 张三 | 28 | 北京 |
| 李四 | 22 | 上海 |

> 📊 **2 rows** × **3 columns**
```

---

## 💡 Design Philosophy & Roadmap

### Design Principles

| Principle | Description |
|-----------|-------------|
| **Zero-Dependency Core** | The core converter uses only Python standard library — no `requests`, no `pyyaml`, no `beautifulsoup4` |
| **One Tool, Many Formats** | Instead of installing separate tools for each format, use one unified CLI |
| **Developer Experience First** | Clear output, batched operations, watch mode, and sensible defaults |
| **Locale-Aware** | Automatic encoding detection ensures CJK and other non-Latin text is handled correctly |

### Tech Stack

| Component | Technology | Rationale |
|-----------|------------|-----------|
| Language | Python 3.8+ | Universal availability, zero compile step |
| CLI Framework | `argparse` | Built-in, zero dependency |
| HTML Parsing | `html.parser` | Standard library, no external parser needed |
| XML Parsing | `xml.etree.ElementTree` | Built-in XML support |
| Config Parsing | `configparser` | INI/TOML parsing without extra packages |
| CSV Parsing | `csv` | Native CSV support including dialect sniffing |

### Roadmap

- [x] **v1.0** — Core format support (CSV, JSON, XML, HTML, YAML, INI, TXT, MD)
- [ ] **v1.1** — PDF plain text extraction, image EXIF data extraction
- [ ] **v1.2** — Custom output templates, Markdown frontmatter generation
- [ ] **v1.5** — Plugin system for custom format converters
- [ ] **v2.0** — WASM build for browser use, Python API for programmatic access

### Contributing

We welcome contributions! Please see the [Contributing Guide](#-contributing) below.

---

## 📦 Packaging & Deployment

### Install from Source

```bash
git clone https://github.com/gitstq/DocuMark-CLI.git
cd DocuMark-CLI
pip install .
```

### Build Distributable Package

```bash
# Build source and wheel distributions
python -m pip install --upgrade build
python -m build

# Distributions will be in dist/
ls dist/
# documark_cli-1.0.0.tar.gz
# documark_cli-1.0.0-py3-none-any.whl
```

### Install from Local Build

```bash
pip install dist/documark_cli-1.0.0-py3-none-any.whl
```

### Docker (Optional)

```dockerfile
FROM python:3.12-slim
COPY . /app
WORKDIR /app
RUN pip install .
ENTRYPOINT ["documark"]
```

```bash
docker build -t documark-cli .
docker run --rm -v $(pwd):/data documark-cli /data/input.csv
```

---

## 🤝 Contributing

We love contributions! Here's how you can help:

1. **🐛 Report Bugs** — Open an [Issue](https://github.com/gitstq/DocuMark-CLI/issues) with clear reproduction steps
2. **💡 Feature Requests** — Suggest new formats or features via Issues
3. **🔧 Code Contributions** — PRs are welcome!
   - Fork the repository
   - Create your feature branch (`git checkout -b feature/amazing`)
   - Run tests (`python -m unittest discover`)
   - Commit your changes (`git commit -m 'feat: add amazing feature'`)
   - Push to the branch (`git push origin feature/amazing`)
   - Open a Pull Request

### Commit Convention

We follow [Angular Commit Convention](https://www.conventionalcommits.org/):
- `feat:` — New feature
- `fix:` — Bug fix
- `docs:` — Documentation
- `refactor:` — Code refactoring
- `test:` — Tests
- `chore:` — Maintenance

---

## 📄 License

This project is **MIT Licensed** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ by [gitstq](https://github.com/gitstq)**

⭐ Star this project if you find it useful! ⭐

</div>