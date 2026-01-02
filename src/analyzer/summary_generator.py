"""
摘要生成器模块
根据文档分析结果生成结构化摘要
"""
from typing import Dict, Any, List
import math


class SummaryGenerator:
    """摘要生成器"""

    def __init__(self, analysis_result: Dict[str, Any]):
        """
        初始化摘要生成器

        Args:
            analysis_result: 文档分析结果
        """
        self.analysis_result = analysis_result

    def generate(self, mode: str = 'standard') -> str:
        """
        生成摘要

        Args:
            mode: 摘要模式 ('brief', 'standard', 'detailed')

        Returns:
            Markdown格式的摘要文本
        """
        summary_parts = []

        # 1. 文档基本信息
        summary_parts.append(self._generate_header())

        # 2. 文档概览
        summary_parts.append(self._generate_overview())

        # 3. 根据模式生成不同详细程度的内容
        if mode == 'brief':
            summary_parts.append(self._generate_brief_summary())
        elif mode == 'standard':
            summary_parts.append(self._generate_standard_summary())
        elif mode == 'detailed':
            summary_parts.append(self._generate_detailed_summary())

        return '\n\n'.join(summary_parts)

    def _generate_header(self) -> str:
        """生成文档标题"""
        metadata = self.analysis_result.get('metadata', {})
        file_info = self.analysis_result.get('file_info', {})

        title = metadata.get('title', '未命名文档')
        if not title:
            title = file_info.get('name', '文档分析报告')

        return f"# {title}\n"

    def _generate_overview(self) -> str:
        """生成文档概览"""
        file_info = self.analysis_result.get('file_info', {})
        text_stats = self.analysis_result.get('text_stats', {})
        doc_info = self.analysis_result.get('doc_info', {})

        overview_parts = [
            "## 文档概览\n",
            f"- **文件名**: {file_info.get('name', 'N/A')}",
            f"- **文件格式**: {file_info.get('format', 'N/A').upper()}",
            f"- **文件大小**: {file_info.get('size', 0) / 1024:.2f} KB",
        ]

        if 'pages' in doc_info:
            overview_parts.append(f"- **页数**: {doc_info['pages']}")
        if 'paragraphs' in doc_info:
            overview_parts.append(f"- **段落数**: {doc_info['paragraphs']}")

        if text_stats:
            word_count = text_stats.get('word_count', {})
            overview_parts.extend([
                f"- **总字数**: {word_count.get('total', 0)}",
                f"- **主要语言**: {text_stats.get('language', 'unknown')}"
            ])

        return '\n'.join(overview_parts)

    def _generate_brief_summary(self) -> str:
        """生成简略摘要"""
        keywords = self.analysis_result.get('keywords', [])
        titles = self.analysis_result.get('titles', [])

        parts = [
            "## 简略摘要\n",
            "**核心关键词**: " + ', '.join(keywords[:5]) if keywords else "无关键词",
        ]

        if titles:
            parts.append("\n**主要章节**:")
            for title in titles[:5]:
                indent = '  ' * (title['level'] - 1)
                parts.append(f"{indent}- {title['text']}")

        return '\n'.join(parts)

    def _generate_standard_summary(self) -> str:
        """生成标准摘要"""
        keywords = self.analysis_result.get('keywords', [])
        titles = self.analysis_result.get('titles', [])
        sentences = self.analysis_result.get('important_sentences', [])

        parts = [
            "## 标准摘要\n",
            "**核心关键词**: " + ', '.join(keywords) if keywords else "无关键词",
        ]

        if sentences:
            parts.append("\n**核心观点**:")
            for i, sentence in enumerate(sentences[:3], 1):
                parts.append(f"{i}. {sentence}")

        if titles:
            parts.append("\n**文档结构**:")
            for title in titles:
                indent = '  ' * (title['level'] - 1)
                parts.append(f"{indent}- {title['text']}")

        return '\n'.join(parts)

    def _generate_detailed_summary(self) -> str:
        """生成详细摘要"""
        keywords = self.analysis_result.get('keywords', [])
        titles = self.analysis_result.get('titles', [])
        sentences = self.analysis_result.get('important_sentences', [])
        text_stats = self.analysis_result.get('text_stats', {})

        parts = [
            "## 详细摘要\n",
            "**核心关键词**: " + ', '.join(keywords) if keywords else "无关键词",
        ]

        if text_stats.get('language'):
            parts.append(f"\n**语言特征**: {text_stats['language']}")

        if sentences:
            parts.append("\n**核心观点**:")
            for i, sentence in enumerate(sentences, 1):
                parts.append(f"{i}. {sentence}")

        if titles:
            parts.append("\n**完整文档结构**:")
            for title in titles:
                indent = '  ' * (title['level'] - 1)
                icon = '#' * title['level']
                parts.append(f"{indent}{icon} {title['text']}")

        parts.append("\n---\n*由文档智能分析工具自动生成*")

        return '\n'.join(parts)

    def score_sentence_importance(self, sentences: List[str], keywords: List[str]) -> List[tuple]:
        """
        评估句子重要性

        Args:
            sentences: 句子列表
            keywords: 关键词列表

        Returns:
            按重要性排序的(句子, 分数)元组列表
        """
        scored_sentences = []

        for sentence in sentences:
            score = 0
            # 基于关键词评分
            for keyword in keywords:
                if keyword.lower() in sentence.lower():
                    score += 1

            # 基于长度评分（中等长度更重要）
            length = len(sentence)
            if 20 <= length <= 100:
                score += 0.5

            # 基于位置评分（首句更重要）
            if sentences.index(sentence) < len(sentences) * 0.2:
                score += 0.3

            scored_sentences.append((sentence, score))

        # 按分数降序排序
        scored_sentences.sort(key=lambda x: x[1], reverse=True)
        return scored_sentences
