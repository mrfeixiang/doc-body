"""
PDF文档解析器
使用PyPDF2提取PDF文本和元数据
"""
from typing import Dict, Any, List
import PyPDF2


class PDFParser:
    """PDF文档解析器"""

    def __init__(self, file_path: str):
        """
        初始化PDF解析器

        Args:
            file_path: PDF文件路径
        """
        self.file_path = file_path
        self.metadata = {}

    def parse(self) -> Dict[str, Any]:
        """
        解析PDF文件

        Returns:
            包含文本内容和元数据的字典
        """
        result = {
            'text': '',
            'pages': 0,
            'metadata': {}
        }

        try:
            with open(self.file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                # 提取元数据
                if pdf_reader.metadata:
                    result['metadata'] = {
                        'title': pdf_reader.metadata.get('/Title', ''),
                        'author': pdf_reader.metadata.get('/Author', ''),
                        'subject': pdf_reader.metadata.get('/Subject', ''),
                        'creator': pdf_reader.metadata.get('/Creator', ''),
                        'producer': pdf_reader.metadata.get('/Producer', ''),
                        'pages': len(pdf_reader.pages)
                    }

                # 提取文本
                text_parts = []
                for page_num, page in enumerate(pdf_reader.pages, 1):
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            text_parts.append(f"\n--- 第 {page_num} 页 ---\n{page_text}")
                    except Exception as e:
                        print(f"警告: 第{page_num}页解析失败: {e}")
                        continue

                result['text'] = '\n'.join(text_parts)
                result['pages'] = len(pdf_reader.pages)

        except Exception as e:
            raise RuntimeError(f"PDF解析失败: {str(e)}")

        return result

    def extract_text_by_page(self, page_num: int) -> str:
        """
        提取指定页的文本

        Args:
            page_num: 页码（从1开始）

        Returns:
            该页的文本内容
        """
        with open(self.file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)

            if page_num < 1 or page_num > len(pdf_reader.pages):
                raise ValueError(f"页码超出范围: {page_num}")

            page = pdf_reader.pages[page_num - 1]
            return page.extract_text()
