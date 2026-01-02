# 文档智能分析工具

一个基于Python的智能文档分析工具，能够自动解析PDF、DOCX、Markdown和TXT文档，并生成结构化的摘要报告。

## 功能特性

- **多格式支持**: 支持PDF、Word(DOCX)、Markdown、TXT四种文档格式
- **智能解析**: 自动提取文档文本、元数据和结构信息
- **关键词提取**: 基于词频和停用词过滤提取核心关键词
- **摘要生成**: 提供简略、标准、详细三种摘要模式
- **语言检测**: 自动识别文档主要语言（中文/英文/混合）
- **结构化输出**: 生成美观的Markdown格式摘要

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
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

# 仅显示统计信息
python src/main.py document.pdf --stats
```

### 命令行参数

- `file`: 要分析的文档文件路径（必需）
- `-m, --mode`: 摘要模式
  - `brief`: 简略摘要
  - `standard`: 标准摘要（默认）
  - `detailed`: 详细摘要
- `-o, --output`: 输出摘要到指定文件
- `--print`: 在终端打印摘要内容
- `--stats`: 仅显示文档统计信息

## 输出示例

### 文档分析报告

```
# 文档智能分析工具
============================================================

ℹ 正在分析文档: example.pdf
✓ 文档分析完成

📄 文件信息:
  文件名: example.pdf
  格式: PDF
  大小: 245.67 KB

📊 文本统计:
  总字数: 1234
  中文: 856
  英文: 378
  语言: chinese
  句子数: 56

🔑 核心关键词:
  数据分析, 机器学习, 深度学习, 算法, 模型, 训练, 预测, 准确率, 特征, 性能

ℹ 正在生成standard模式摘要...
📝 文档摘要:
...
```

## 技术架构

### 项目结构

```
hello/
├── skills/
│   └── document-analyzer/       # Skill配置
│       ├── skill.json
│       └── prompt.md
├── src/
│   ├── main.py                  # CLI入口
│   ├── analyzer/                # 分析器模块
│   │   ├── processor.py         # 文档处理器
│   │   ├── pdf_parser.py        # PDF解析器
│   │   ├── docx_parser.py       # Word解析器
│   │   └── summary_generator.py # 摘要生成器
│   └── utils/                   # 工具模块
│       ├── file_handler.py      # 文件处理
│       └── text_utils.py        # 文本处理
├── tests/                       # 测试文件
├── test_samples/                # 测试样例
├── requirements.txt             # 依赖列表
└── README.md                    # 项目文档
```

### 核心模块

1. **DocumentProcessor**: 文档处理器主类，协调各模块完成分析流程
2. **PDFParser/DocxParser**: 专门解析PDF和Word文档
3. **SummaryGenerator**: 摘要生成器，支持多种输出模式
4. **FileHandler/TextUtils**: 文件处理和文本分析工具类

## 开发说明

### 添加新的文档格式支持

1. 在 `src/analyzer/` 创建新的解析器类
2. 在 `FileHandler.SUPPORTED_FORMATS` 添加新格式
3. 在 `DocumentProcessor._parse_document()` 添加解析逻辑

### 扩展摘要功能

修改 `SummaryGenerator` 类中的 `_generate_*_summary()` 方法即可。

## 依赖项

- PyPDF2: PDF文档解析
- python-docx: Word文档解析
- colorama: 终端彩色输出

## 🔗 链接

- **GitHub 仓库**: https://github.com/mrfeixiang/doc-body
- **GitHub Pages**: https://mrfeixiang.github.io/doc-body/
- **Hugging Face Spaces**: https://huggingface.co/spaces/mrfeixiang/doc-body

## 许可证

MIT License
