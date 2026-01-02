---
title: Document Analyzer
emoji: 📄
colorFrom: blue
colorTo: indigo
sdk: static
pinned: false
license: mit
---

# Document Analyzer - 文档智能分析工具

一个基于 Python 的智能文档分析工具，能够自动解析 PDF、DOCX、Markdown 和 TXT 文档，并生成结构化的摘要报告。

## ✨ 功能特性

- **多格式支持**: 支持 PDF、Word(DOCX)、Markdown、TXT 四种文档格式
- **智能解析**: 自动提取文档文本、元数据和结构信息
- **关键词提取**: 基于词频和停用词过滤提取核心关键词
- **摘要生成**: 提供简略、标准、详细三种摘要模式
- **语言检测**: 自动识别文档主要语言（中文/英文/混合）
- **结构化输出**: 生成美观的 Markdown 格式摘要

## 🚀 快速开始

### 本地安装

```bash
# 克隆仓库
git clone https://github.com/mrfeixiang/doc-body.git
cd doc-body

# 安装依赖
pip install -r requirements.txt

# 运行示例
python src/main.py test_samples/sample_doc.md
```

### 基本使用

```bash
# 标准模式分析
python src/main.py document.pdf

# 简略摘要
python src/main.py document.pdf -m brief

# 详细摘要
python src/main.py document.pdf -m detailed

# 保存摘要到文件
python src/main.py document.pdf -o summary.md

# 在终端打印摘要
python src/main.py document.pdf --print
```

## 📊 输出示例

```
📄 文件信息:
  文件名: sample_doc.md
  格式: MARKDOWN
  大小: 2.74 KB

📊 文本统计:
  总字数: 807
  中文: 802
  英文: 5
  语言: chinese
  句子数: 32

🔑 核心关键词:
  人工智能技术发展报告, 摘要, 机器学习,
  深度学习, 自然语言处理, 发展趋势
```

## 🛠️ 技术栈

- `PyPDF2` - PDF 文档解析
- `python-docx` - Word 文档解析
- `colorama` - 终端彩色输出
- `openai` - AI 智能摘要生成（可选）

## 📦 依赖项

```
PyPDF2==3.0.1
python-docx==1.1.0
markdownify==0.13.1
openai==1.12.0
python-dotenv==1.0.0
colorama==0.4.6
```

## 📖 项目结构

```
hello/
├── src/
│   ├── main.py                  # CLI 入口
│   ├── analyzer/                # 分析器模块
│   └── utils/                   # 工具模块
├── tests/                       # 测试文件
├── test_samples/                # 测试样例
└── requirements.txt             # 依赖列表
```

## 🧪 测试

```bash
# 运行所有测试
python3 tests/test_processor.py
```

## 🔗 链接

- [GitHub 仓库](https://github.com/mrfeixiang/doc-body)
- [GitHub Pages](https://mrfeixiang.github.io/doc-body/)
- [Hugging Face](https://huggingface.co/spaces/Mimixicool/doc-body)

## 📄 许可证

MIT License
