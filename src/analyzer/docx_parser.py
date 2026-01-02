"""
Word文档解析器
使用python-docx提取DOCX文本和结构
"""
from typing import Dict, Any, List
from docx import Document


class DocxParser:
    """Word文档解析器"""

    def __init__(self, file_path: str):
        """
        初始化Word文档解析器

        Args:
            file_path: DOCX文件路径
        """
        self.file_path = file_path

    def parse(self) -> Dict[str, Any]:
        """
        解析DOCX文件

        Returns:
            包含文本内容和结构的字典
        """
        result = {
            'text': '',
            'paragraphs': 0,
            'titles': [],
            'metadata': {}
        }

        try:
            doc = Document(self.file_path)

            # 提取元数据
            core_props = doc.core_properties
            result['metadata'] = {
                'title': core_props.title or '',
                'author': core_props.author or '',
                'subject': core_props.subject or '',
                'created': str(core_props.created) if core_props.created else '',
                'modified': str(core_props.modified) if core_props.modified else '',
                'keywords': core_props.keywords or ''
            }

            # 提取文本和标题
            text_parts = []
            for paragraph in doc.paragraphs:
                text = paragraph.text.strip()
                if not text:
                    continue

                # 检测标题（基于段落样式）
                style_name = paragraph.style.name.lower()
                if 'heading' in style_name or 'title' in style_name:
                    level = 1
                    if 'heading 1' in style_name or 'title' in style_name:
                        level = 1
                    elif 'heading 2' in style_name:
                        level = 2
                    elif 'heading 3' in style_name:
                        level = 3
                    elif 'heading 4' in style_name:
                        level = 4
                    elif 'heading 5' in style_name:
                        level = 5
                    elif 'heading 6' in style_name:
                        level = 6

                    result['titles'].append({
                        'level': level,
                        'text': text
                    })
                    text_parts.append(f"\n{'#' * level} {text}\n")
                else:
                    text_parts.append(text + '\n')

            result['text'] = ''.join(text_parts)
            result['paragraphs'] = len(doc.paragraphs)

        except Exception as e:
            raise RuntimeError(f"DOCX解析失败: {str(e)}")

        return result

    def extract_tables(self) -> List[List[List[str]]]:
        """
        提取文档中的表格

        Returns:
            表格列表，每个表格是行和单元格的二维数组
        """
        doc = Document(self.file_path)
        tables = []

        for table in doc.tables:
            table_data = []
            for row in table.rows:
                row_data = [cell.text.strip() for cell in row.cells]
                table_data.append(row_data)
            tables.append(table_data)

        return tables
