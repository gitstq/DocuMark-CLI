<div align="center">

# 📝 DocuMark-CLI

**轻量级零依赖文档转 Markdown 工具**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![PyPI](https://img.shields.io/badge/PyPI-1.0.0-orange.svg)]()

[English](README.md) | [简体中文](README_zh-CN.md) | [繁體中文](README_zh-TW.md)

---

**将 CSV、JSON、XML、HTML、YAML、TOML、INI 和纯文本文件一键转换为精美 Markdown —— 零外部依赖！**

</div>

---

## 🎉 项目介绍

**DocuMark-CLI** 是一款轻量级、零依赖的命令行工具，能够将多种文档格式转换为清晰、可读的 Markdown。灵感来源于本周 GitHub 热榜爆火项目 [microsoft/markitdown](https://github.com/microsoft/markitdown)（145K+ Stars），DocuMark-CLI 采用 **纯 Python 标准库实现，零外部依赖**，在任意安装了 Python 的系统上即可开箱即用。

### 💡 为什么选择 DocuMark-CLI？

- **Markdown 无处不在** —— GitHub 仓库、技术文档、AI 上下文窗口、笔记应用都需要 Markdown
- **格式碎片化困扰** —— 数据分散在 CSV、JSON、XML、HTML、配置文件等不同格式中
- **告别依赖地狱** —— 纯 Python 实现，无需安装任何第三方包
- **开发者友好** —— 批量处理、递归目录扫描、自动监听模式样样精通
- **中文优先** —— 完美支持中文、日文、韩文字符编码，自动检测 GBK/UTF-8

---

## ✨ 核心特性

| 特性 | 说明 |
|------|------|
| **🎯 零外部依赖** | 纯 Python 标准库实现，无需任何第三方包 |
| **📋 8+ 格式支持** | CSV、TSV、JSON、XML、HTML、YAML、TOML/INI、TXT、MD 透传 |
| **🏃 批量转换** | 一条命令转换整个目录的所有文件 |
| **🔍 递归模式** | 自动处理嵌套目录结构 |
| **👀 监听模式** | 文件变化时自动转换（适合实时编辑场景） |
| **🌏 多语言支持** | 完美支持中文、日文、韩文等 CJK 字符编码 |
| **📊 智能格式化** | CSV→表格、JSON→键值列表、XML→结构化树、HTML→纯净 Markdown |
| **📁 自动编码检测** | 自动识别 UTF-8、GBK、GB2312、Shift-JIS 等编码 |
| **🐧 跨平台** | 支持 Windows、macOS 和 Linux |

---

## 🚀 快速开始

### 环境要求

- Python 3.8 或更高版本

### 安装

```bash
# 通过 pip 安装
pip install documark-cli

# 或直接从源码运行
git clone https://github.com/gitstq/DocuMark-CLI.git
cd DocuMark-CLI
python -m documark --help
```

### 基础用法

```bash
# 转换单个文件
documark input.csv

# 指定输出路径
documark input.json -o output.md

# 批量转换目录下所有文件
documark ./documents/ --recursive

# 静默模式（只输出文件路径）
documark input.csv --quiet
```

---

## 📖 详细使用指南

### 单文件转换

```bash
# CSV 转 Markdown 表格
documark data.csv

# JSON 转结构化 Markdown
documark config.json -o config.md

# HTML 转纯净 Markdown
documark article.html

# XML 转 Markdown 树形结构
documark data.xml

# YAML 转 Markdown
documark config.yaml -o output.md

# INI/TOML 配置文件转 Markdown
documark settings.ini
```

### 目录批量转换

```bash
# 转换当前目录下所有支持的文件
documark ./

# 递归转换
documark ./docs/ --recursive

# 将所有输出保存到指定目录
documark ./docs/ --recursive -o ./markdown_output/
```

### 监听模式（实时转换）

```bash
# 监听单个文件
documark notes.csv --watch

# 监听目录（自动转换新增/修改的文件）
documark ./data/ --watch --recursive

# 监听并指定输出目录
documark ./data/ --watch -o ./output/
```

### 列出支持的格式

```bash
documark --list-formats
```

### 常见使用场景

```mermaid
graph LR
    A[CSV 文件] --> D[DocuMark-CLI]
    B[JSON 数据] --> D
    C[HTML 页面] --> D
    E[XML/配置文件] --> D
    F[YAML 文件] --> D
    D --> G[✨ 纯净 Markdown]
```

**示例：转换含中文的 CSV 文件**

```bash
# 输入文件 users.csv
# 姓名,年龄,城市
# 张三,28,北京
# 李四,22,上海

documark users.csv
```

**输出效果：**
```markdown
| 姓名 | 年龄 | 城市 |
| --- | --- | --- |
| 张三 | 28 | 北京 |
| 李四 | 22 | 上海 |

> 📊 **2 行** × **3 列**
```

---

## 💡 设计思路与迭代规划

### 设计原则

| 原则 | 说明 |
|------|------|
| **零依赖核心** | 核心转换器仅使用 Python 标准库，不依赖 requests、pyyaml、beautifulsoup4 等包 |
| **一工具多格式** | 无需为每种格式安装不同的工具，一个命令搞定所有格式转换 |
| **开发者体验优先** | 清晰的输出、批量操作、监听模式和合理的默认值 |
| **多语言感知** | 自动编码检测确保中文、日文等非拉丁文字正确渲染 |

### 技术栈

| 组件 | 技术 | 选择理由 |
|------|------|----------|
| 语言 | Python 3.8+ | 通用性强、无需编译 |
| CLI 框架 | `argparse` | Python 内置，零依赖 |
| HTML 解析 | `html.parser` | 标准库自带，无需外部解析器 |
| XML 解析 | `xml.etree.ElementTree` | 内置 XML 支持 |
| 配置解析 | `configparser` | 无需额外包的 INI/TOML 支持 |
| CSV 解析 | `csv` | 原生支持，含方言自动检测 |

### 迭代规划

- [x] **v1.0** —— 核心格式支持（CSV, JSON, XML, HTML, YAML, INI, TXT, MD）
- [ ] **v1.1** —— PDF 纯文本提取、图片 EXIF 数据提取
- [ ] **v1.2** —— 自定义输出模板、Markdown 前置元数据生成
- [ ] **v1.5** —— 插件系统，支持自定义格式转换器
- [ ] **v2.0** —— WASM 构建可在浏览器运行、Python API 编程接口

---

## 📦 打包与部署指南

### 从源码安装

```bash
git clone https://github.com/gitstq/DocuMark-CLI.git
cd DocuMark-CLI
pip install .
```

### 构建分发包

```bash
# 构建源码包和 wheel 分发
python -m pip install --upgrade build
python -m build

# 分发包在 dist/ 目录
ls dist/
# documark_cli-1.0.0.tar.gz
# documark_cli-1.0.0-py3-none-any.whl
```

### 从本地构建安装

```bash
pip install dist/documark_cli-1.0.0-py3-none-any.whl
```

### Docker 部署（可选）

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

## 🤝 贡献指南

欢迎贡献代码和想法！您可以通过以下方式参与：

1. **🐛 报告 Bug** — 在 [Issues](https://github.com/gitstq/DocuMark-CLI/issues) 中提交，附带清晰的复现步骤
2. **💡 功能建议** — 通过 Issues 提出新格式或新功能建议
3. **🔧 代码贡献** — 欢迎提交 PR！
   - Fork 本仓库
   - 创建特性分支 (`git checkout -b feature/amazing`)
   - 运行测试 (`python -m unittest discover`)
   - 提交代码 (`git commit -m 'feat: 添加惊艳的新功能'`)
   - 推送到分支 (`git push origin feature/amazing`)
   - 创建 Pull Request

### 提交规范

我们遵循 [Angular 提交规范](https://www.conventionalcommits.org/)：
- `feat:` — 新功能
- `fix:` — 修复 Bug
- `docs:` — 文档更新
- `refactor:` — 代码重构
- `test:` — 测试相关
- `chore:` — 维护性工作

---

## 📄 开源协议

本项目采用 **MIT 许可证** 开源 —— 详见 [LICENSE](LICENSE) 文件。

---

<div align="center">

**用 ❤️ 制作 by [gitstq](https://github.com/gitstq)**

⭐ 如果这个项目对你有帮助，欢迎点个 Star！ ⭐

</div>