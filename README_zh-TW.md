<div align="center">

# 📝 DocuMark-CLI

**輕量級零依賴文件轉 Markdown 工具**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![PyPI](https://img.shields.io/badge/PyPI-1.0.0-orange.svg)]()

[English](README.md) | [简体中文](README_zh-CN.md) | [繁體中文](README_zh-TW.md)

---

**將 CSV、JSON、XML、HTML、YAML、TOML、INI 與純文字檔案一鍵轉換為精美 Markdown —— 零外部依賴！**

</div>

---

## 🎉 專案介紹

**DocuMark-CLI** 是一款輕量級、零依賴的命令列工具，能夠將多種文件格式轉換為清晰、可讀的 Markdown。靈感來源於本週 GitHub 熱榜爆紅專案 [microsoft/markitdown](https://github.com/microsoft/markitdown)（145K+ Stars），DocuMark-CLI 採用 **純 Python 標準庫實現，零外部依賴**，在任意安裝了 Python 的系統上即可開箱即用。

### 💡 為什麼選擇 DocuMark-CLI？

- **Markdown 無所不在** —— GitHub 倉庫、技術文件、AI 上下文視窗、筆記應用都需要 Markdown
- **格式碎片化困擾** —— 數據分散在 CSV、JSON、XML、HTML、設定檔等不同格式中
- **告別依賴地獄** —— 純 Python 實現，無需安裝任何第三方套件
- **開發者友善** —— 批次處理、遞迴目錄掃描、自動監聽模式樣樣精通
- **中文優先** —— 完美支援中文、日文、韓文字元編碼，自動檢測 GBK/UTF-8

---

## ✨ 核心特性

| 特性 | 說明 |
|------|------|
| **🎯 零外部依賴** | 純 Python 標準庫實現，無需任何第三方套件 |
| **📋 8+ 格式支援** | CSV、TSV、JSON、XML、HTML、YAML、TOML/INI、TXT、MD 透傳 |
| **🏃 批次轉換** | 一條指令轉換整個目錄的所有檔案 |
| **🔍 遞迴模式** | 自動處理巢狀目錄結構 |
| **👀 監聽模式** | 檔案變更時自動轉換（適合即時編輯場景） |
| **🌏 多語言支援** | 完美支援中文、日文、韓文等 CJK 字元編碼 |
| **📊 智慧格式化** | CSV→表格、JSON→鍵值列表、XML→結構化樹、HTML→純淨 Markdown |
| **📁 自動編碼檢測** | 自動識別 UTF-8、GBK、GB2312、Shift-JIS 等編碼 |
| **🐧 跨平台** | 支援 Windows、macOS 和 Linux |

---

## 🚀 快速開始

### 環境要求

- Python 3.8 或更高版本

### 安裝

```bash
# 通過 pip 安裝
pip install documark-cli

# 或直接從原始碼執行
git clone https://github.com/gitstq/DocuMark-CLI.git
cd DocuMark-CLI
python -m documark --help
```

### 基本用法

```bash
# 轉換單一檔案
documark input.csv

# 指定輸出路徑
documark input.json -o output.md

# 批次轉換目錄下所有檔案
documark ./documents/ --recursive

# 靜默模式（只輸出檔案路徑）
documark input.csv --quiet
```

---

## 📖 詳細使用指南

### 單一檔案轉換

```bash
# CSV 轉 Markdown 表格
documark data.csv

# JSON 轉結構化 Markdown
documark config.json -o config.md

# HTML 轉純淨 Markdown
documark article.html

# XML 轉 Markdown 樹狀結構
documark data.xml

# YAML 轉 Markdown
documark config.yaml -o output.md

# INI/TOML 設定檔轉 Markdown
documark settings.ini
```

### 目錄批次轉換

```bash
# 轉換目前目錄下所有支援的檔案
documark ./

# 遞迴轉換
documark ./docs/ --recursive

# 將所有輸出儲存到指定目錄
documark ./docs/ --recursive -o ./markdown_output/
```

### 監聽模式（即時轉換）

```bash
# 監聽單一檔案
documark notes.csv --watch

# 監聽目錄（自動轉換新增/修改的檔案）
documark ./data/ --watch --recursive

# 監聽並指定輸出目錄
documark ./data/ --watch -o ./output/
```

### 列出支援的格式

```bash
documark --list-formats
```

**範例：轉換含中文的 CSV 檔案**

```bash
# 輸入檔案 users.csv
# 姓名,年齡,城市
# 張三,28,台北
# 李四,22,高雄

documark users.csv
```

**輸出效果：**
```markdown
| 姓名 | 年齡 | 城市 |
| --- | --- | --- |
| 張三 | 28 | 台北 |
| 李四 | 22 | 高雄 |

> 📊 **2 行** × **3 列**
```

---

## 💡 設計思路與迭代規劃

### 設計原則

| 原則 | 說明 |
|------|------|
| **零依賴核心** | 核心轉換器僅使用 Python 標準庫，不依賴 requests、pyyaml、beautifulsoup4 等套件 |
| **一工具多格式** | 無需為每種格式安裝不同的工具，一個指令搞定所有格式轉換 |
| **開發者體驗優先** | 清晰的輸出、批次操作、監聽模式和合理的預設值 |
| **多語言感知** | 自動編碼檢測確保中文、日文等非拉丁文字正確渲染 |

### 技術棧

| 元件 | 技術 | 選擇理由 |
|------|------|----------|
| 語言 | Python 3.8+ | 通用性強、無需編譯 |
| CLI 框架 | `argparse` | Python 內建，零依賴 |
| HTML 解析 | `html.parser` | 標準庫自帶，無需外部解析器 |
| XML 解析 | `xml.etree.ElementTree` | 內建 XML 支援 |
| 設定解析 | `configparser` | 無需額外套件的 INI/TOML 支援 |
| CSV 解析 | `csv` | 原生支援，含方言自動檢測 |

### 迭代規劃

- [x] **v1.0** —— 核心格式支援（CSV, JSON, XML, HTML, YAML, INI, TXT, MD）
- [ ] **v1.1** —— PDF 純文字提取、圖片 EXIF 數據提取
- [ ] **v1.2** —— 自定義輸出模板、Markdown 前置元數據生成
- [ ] **v1.5** —— 外掛系統，支援自定義格式轉換器
- [ ] **v2.0** —— WASM 建置可在瀏覽器執行、Python API 程式介面

---

## 📦 打包與部署指南

### 從原始碼安裝

```bash
git clone https://github.com/gitstq/DocuMark-CLI.git
cd DocuMark-CLI
pip install .
```

### 建置散佈套件

```bash
# 建置原始碼套件和 wheel 散佈
python -m pip install --upgrade build
python -m build

# 散佈套件在 dist/ 目錄
ls dist/
# documark_cli-1.0.0.tar.gz
# documark_cli-1.0.0-py3-none-any.whl
```

### 從本地建置安裝

```bash
pip install dist/documark_cli-1.0.0-py3-none-any.whl
```

### Docker 部署（可選）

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

## 🤝 貢獻指南

歡迎貢獻程式碼和想法！您可以透過以下方式參與：

1. **🐛 回報 Bug** — 在 [Issues](https://github.com/gitstq/DocuMark-CLI/issues) 中提交，附帶清晰的重現步驟
2. **💡 功能建議** — 透過 Issues 提出新格式或新功能建議
3. **🔧 程式碼貢獻** — 歡迎提交 PR！
   - Fork 本倉庫
   - 建立特性分支 (`git checkout -b feature/amazing`)
   - 執行測試 (`python -m unittest discover`)
   - 提交程式碼 (`git commit -m 'feat: 添加驚豔的新功能'`)
   - 推送到分支 (`git push origin feature/amazing`)
   - 建立 Pull Request

### 提交規範

我們遵循 [Angular 提交規範](https://www.conventionalcommits.org/)：
- `feat:` — 新功能
- `fix:` — 修復 Bug
- `docs:` — 文件更新
- `refactor:` — 程式碼重構
- `test:` — 測試相關
- `chore:` — 維護性工作

---

## 📄 開源協議

本專案採用 **MIT 許可證** 開源 —— 詳見 [LICENSE](LICENSE) 檔案。

---

<div align="center">

**用 ❤️ 製作 by [gitstq](https://github.com/gitstq)**

⭐ 如果這個專案對你有幫助，歡迎點個 Star！ ⭐

</div>