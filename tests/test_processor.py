"""
文档处理器测试
"""
import unittest
import os
import sys
from pathlib import Path

# 添加src目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.analyzer.processor import DocumentProcessor
from src.utils.file_handler import FileHandler
from src.utils.text_utils import TextUtils


class TestFileHandler(unittest.TestCase):
    """文件处理器测试"""

    def test_validate_file_not_exists(self):
        """测试不存在的文件"""
        with self.assertRaises(FileNotFoundError):
            FileHandler.validate_file('nonexistent.pdf')

    def test_get_file_extension(self):
        """测试获取文件扩展名"""
        self.assertEqual(FileHandler.get_file_extension('test.pdf'), '.pdf')
        self.assertEqual(FileHandler.get_file_extension('document.docx'), '.docx')


class TestTextUtils(unittest.TestCase):
    """文本工具测试"""

    def test_count_words(self):
        """测试字数统计"""
        text = "Hello 你好 world 世界"
        result = TextUtils.count_words(text)
        self.assertEqual(result['total'], 6)
        self.assertEqual(result['chinese'], 4)
        self.assertEqual(result['english'], 2)

    def test_extract_keywords(self):
        """测试关键词提取"""
        text = "数据分析 机器学习 深度学习 数据分析 机器学习 算法 模型"
        keywords = TextUtils.extract_keywords(text, top_n=3)
        self.assertEqual(len(keywords), 3)
        self.assertIn('数据分析', keywords)
        self.assertIn('机器学习', keywords)

    def test_detect_language(self):
        """测试语言检测"""
        self.assertEqual(TextUtils.detect_language('这是一篇中文文档'), 'chinese')
        self.assertEqual(TextUtils.detect_language('This is an English document'), 'english')
        self.assertEqual(TextUtils.detect_language('This 中English文 mixed'), 'mixed')

    def test_split_sentences(self):
        """测试句子分割"""
        text = "这是第一句。这是第二句！这是第三句？"
        sentences = TextUtils.split_sentences(text)
        self.assertEqual(len(sentences), 3)


class TestDocumentProcessor(unittest.TestCase):
    """文档处理器测试"""

    def setUp(self):
        """测试准备"""
        # 创建测试文件
        test_dir = Path(__file__).parent.parent / 'test_samples'
        test_dir.mkdir(exist_ok=True)

        self.test_file = test_dir / 'test_doc.md'
        self.test_file.write_text("""# 测试文档标题

这是文档的第一段内容。

## 二级标题

这是第二段内容，包含一些重要信息。

### 三级标题

第三段内容。

## 关键概念

数据分析、机器学习、深度学习是人工智能的重要分支。
            """)

    def tearDown(self):
        """测试清理"""
        # 测试文件保留用于演示
        pass

    def test_analyze_markdown(self):
        """测试分析Markdown文档"""
        processor = DocumentProcessor(str(self.test_file))
        result = processor.analyze()

        self.assertIsNotNone(result)
        self.assertIn('file_info', result)
        self.assertIn('text_stats', result)
        self.assertIn('text_stats', result)
        self.assertIn('titles', result)

    def test_generate_summary(self):
        """测试生成摘要"""
        processor = DocumentProcessor(str(self.test_file))
        processor.analyze()

        # 测试三种模式
        for mode in ['brief', 'standard', 'detailed']:
            summary = processor.generate_summary(mode)
            self.assertIsNotNone(summary)
            self.assertIn('文档概览', summary)
            self.assertIn('测试文档标题', summary)


if __name__ == '__main__':
    unittest.main()
