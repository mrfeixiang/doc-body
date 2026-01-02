"""
文本处理工具模块
提供文本分析、统计和处理功能
"""
import re
from typing import List, Dict
from collections import Counter


class TextUtils:
    """文本处理工具类"""

    # 中英文分词正则
    WORD_PATTERN = re.compile(r'[\w]+|[\u4e00-\u9fff]', re.UNICODE)
    SENTENCE_PATTERN = re.compile(r'[.!?。！？]+[\s\n]*')
    CHINESE_PATTERN = re.compile(r'[\u4e00-\u9fff]')

    @staticmethod
    def count_words(text: str) -> Dict[str, int]:
        """
        统计文本字数

        Args:
            text: 文本内容

        Returns:
            包含总字数、中文字数、英文字数的字典
        """
        chinese_chars = TextUtils.CHINESE_PATTERN.findall(text)
        english_words = re.findall(r'\b[a-zA-Z]+\b', text)

        return {
            'total': len(chinese_chars) + len(english_words),
            'chinese': len(chinese_chars),
            'english': len(english_words)
        }

    @staticmethod
    def extract_keywords(text: str, top_n: int = 10) -> List[str]:
        """
        提取关键词

        Args:
            text: 文本内容
            top_n: 返回前N个关键词

        Returns:
            关键词列表
        """
        words = TextUtils.WORD_PATTERN.findall(text.lower())

        # 过滤停用词（简单版）
        stop_words = {
            '的', '了', '是', '在', '我', '有', '和', '就', '不', '人',
            '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去',
            '你', '会', '着', '没有', '看', '好', '自己', '这',
            'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been',
            'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of',
            'with', 'by', 'from', 'this', 'that', 'these', 'those'
        }

        filtered_words = [w for w in words if len(w) > 1 and w not in stop_words]

        if not filtered_words:
            return []

        word_counts = Counter(filtered_words)
        return [word for word, count in word_counts.most_common(top_n)]

    @staticmethod
    def detect_language(text: str) -> str:
        """
        检测文本主要语言

        Args:
            text: 文本内容

        Returns:
            'chinese', 'english' 或 'mixed'
        """
        chinese_count = len(TextUtils.CHINESE_PATTERN.findall(text))
        total_count = len(text)

        if total_count == 0:
            return 'unknown'

        chinese_ratio = chinese_count / total_count

        if chinese_ratio > 0.3:
            return 'chinese'
        elif chinese_ratio < 0.1:
            return 'english'
        else:
            return 'mixed'

    @staticmethod
    def split_sentences(text: str) -> List[str]:
        """
        分割句子

        Args:
            text: 文本内容

        Returns:
            句子列表
        """
        sentences = TextUtils.SENTENCE_PATTERN.split(text.strip())
        return [s.strip() for s in sentences if s.strip()]

    @staticmethod
    def extract_titles(text: str) -> List[str]:
        """
        提取标题（基于Markdown格式或特殊符号）

        Args:
            text: 文本内容

        Returns:
            标题列表
        """
        titles = []

        # 匹配Markdown标题 (# Title)
        md_titles = re.findall(r'^(#{1,6})\s+(.+)$', text, re.MULTILINE)
        for level, title in md_titles:
            titles.append({'level': len(level), 'text': title.strip()})

        return titles
