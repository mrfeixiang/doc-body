"""
文件处理工具模块
提供文件读取、验证等基础功能
"""
import os
from pathlib import Path
from typing import Optional, Dict, Any


class FileHandler:
    """文件处理工具类"""

    SUPPORTED_FORMATS = {
        '.pdf': 'pdf',
        '.docx': 'docx',
        '.md': 'markdown',
        '.txt': 'text'
    }

    @staticmethod
    def read_file(file_path: str) -> str:
        """
        读取文件内容

        Args:
            file_path: 文件路径

        Returns:
            文件内容字符串

        Raises:
            FileNotFoundError: 文件不存在
            IOError: 文件读取失败
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def validate_file(file_path: str) -> Dict[str, Any]:
        """
        验证文件并返回基本信息

        Args:
            file_path: 文件路径

        Returns:
            文件信息字典，包含路径、扩展名、格式类型、大小等

        Raises:
            FileNotFoundError: 文件不存在
            ValueError: 不支持的文件格式
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")

        path = Path(file_path)
        extension = path.suffix.lower()

        if extension not in FileHandler.SUPPORTED_FORMATS:
            raise ValueError(
                f"不支持的文件格式: {extension}。"
                f"支持的格式: {', '.join(FileHandler.SUPPORTED_FORMATS.keys())}"
            )

        file_size = os.path.getsize(file_path)

        return {
            'path': file_path,
            'extension': extension,
            'format': FileHandler.SUPPORTED_FORMATS[extension],
            'size': file_size,
            'name': path.name
        }

    @staticmethod
    def get_file_extension(file_path: str) -> str:
        """获取文件扩展名"""
        return Path(file_path).suffix.lower()

    @staticmethod
    def get_file_size(file_path: str) -> int:
        """获取文件大小(字节)"""
        return os.path.getsize(file_path)
