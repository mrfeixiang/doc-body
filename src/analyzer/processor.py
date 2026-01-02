"""
文档处理器模块
协调各解析器，执行完整的文档分析流程
"""
from typing import Dict, Any
from .pdf_parser import PDFParser
from .docx_parser import DocxParser
from .summary_generator import SummaryGenerator
from ..utils.file_handler import FileHandler
from ..utils.text_utils import TextUtils


class DocumentProcessor:
    """文档处理器主类"""

    def __init__(self, file_path: str):
        """
        初始化文档处理器

        Args:
            file_path: 文档文件路径
        """
        self.file_path = file_path
        self.file_info = None
        self.analysis_result = {}

    def analyze(self) -> Dict[str, Any]:
        """
        执行完整的文档分析

        Returns:
            分析结果字典
        """
        # 1. 验证文件
        self.file_info = FileHandler.validate_file(self.file_path)

        # 2. 根据文件类型解析文档
        doc_content = self._parse_document()

        # 3. 文本分析
        text_stats = self._analyze_text(doc_content['text'])

        # 4. 提取结构信息
        titles = TextUtils.extract_titles(doc_content['text'])

        # 5. 提取重要句子
        important_sentences = self._extract_important_sentences(
            doc_content['text'],
            text_stats.get('keywords', [])
        )

        # 6. 组装分析结果
        self.analysis_result = {
            'file_info': self.file_info,
            'doc_info': doc_content.get('metadata', {}),
            'text': doc_content['text'],
            'text_stats': text_stats,
            'titles': titles,
            'important_sentences': important_sentences,
            'metadata': doc_content.get('metadata', {}),
            'keywords': text_stats.get('keywords', [])
        }

        return self.analysis_result

    def _parse_document(self) -> Dict[str, Any]:
        """
        根据文件类型解析文档

        Returns:
            文档内容字典
        """
        format_type = self.file_info['format']

        if format_type == 'pdf':
            parser = PDFParser(self.file_path)
            return parser.parse()
        elif format_type == 'docx':
            parser = DocxParser(self.file_path)
            return parser.parse()
        elif format_type in ['markdown', 'text']:
            text = FileHandler.read_file(self.file_path)
            return {
                'text': text,
                'metadata': {}
            }
        else:
            raise ValueError(f"不支持的文件格式: {format_type}")

    def _analyze_text(self, text: str) -> Dict[str, Any]:
        """
        分析文本特征

        Args:
            text: 文本内容

        Returns:
            文本统计信息字典
        """
        word_count = TextUtils.count_words(text)
        keywords = TextUtils.extract_keywords(text, top_n=10)
        language = TextUtils.detect_language(text)

        return {
            'word_count': word_count,
            'keywords': keywords,
            'language': language,
            'sentence_count': len(TextUtils.split_sentences(text))
        }

    def _extract_important_sentences(
        self,
        text: str,
        keywords: list,
        top_n: int = 5
    ) -> list:
        """
        提取重要句子

        Args:
            text: 文本内容
            keywords: 关键词列表
            top_n: 返回前N个重要句子

        Returns:
            重要句子列表
        """
        sentences = TextUtils.split_sentences(text)

        if not sentences:
            return []

        generator = SummaryGenerator(self.analysis_result)
        scored = generator.score_sentence_importance(sentences, keywords)

        # 返回分数最高的句子
        return [sentence for sentence, score in scored[:top_n] if score > 0]

    def generate_summary(self, mode: str = 'standard') -> str:
        """
        生成文档摘要

        Args:
            mode: 摘要模式 ('brief', 'standard', 'detailed')

        Returns:
            Markdown格式的摘要文本
        """
        if not self.analysis_result:
            self.analyze()

        generator = SummaryGenerator(self.analysis_result)
        return generator.generate(mode)

    def save_summary(self, output_path: str, mode: str = 'standard'):
        """
        保存摘要到文件

        Args:
            output_path: 输出文件路径
            mode: 摘要模式
        """
        summary = self.generate_summary(mode)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(summary)

    def get_analysis_report(self) -> Dict[str, Any]:
        """
        获取完整分析报告

        Returns:
            分析报告字典
        """
        if not self.analysis_result:
            self.analyze()

        return self.analysis_result
