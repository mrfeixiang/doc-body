#!/usr/bin/env python3
"""
文档智能分析工具 - CLI入口
"""
import sys
import argparse
from pathlib import Path
from colorama import init, Fore, Style

# 添加src目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.analyzer.processor import DocumentProcessor

# 初始化colorama
init(autoreset=True)


def print_colored(text: str, color: str = Fore.WHITE):
    """打印彩色文本"""
    print(color + text + Style.RESET_ALL)


def print_header():
    """打印程序标题"""
    print_colored("\n" + "=" * 50, Fore.CYAN)
    print_colored("        文档智能分析工具 v1.0", Fore.CYAN)
    print_colored("=" * 50 + "\n", Fore.CYAN)


def print_success(message: str):
    """打印成功消息"""
    print_colored(f"✓ {message}", Fore.GREEN)


def print_error(message: str):
    """打印错误消息"""
    print_colored(f"✗ {message}", Fore.RED)


def print_info(message: str):
    """打印信息消息"""
    print_colored(f"ℹ {message}", Fore.BLUE)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='文档智能分析工具 - 自动解析文档并生成摘要',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python src/main.py document.pdf                    # 标准模式分析
  python src/main.py document.pdf -m brief           # 简略摘要
  python src/main.py document.pdf -m detailed        # 详细摘要
  python src/main.py document.pdf -o summary.md      # 保存摘要到文件
  python src/main.py document.pdf --print            # 在终端打印摘要
        """
    )

    parser.add_argument(
        'file',
        help='要分析的文档文件路径'
    )

    parser.add_argument(
        '-m', '--mode',
        choices=['brief', 'standard', 'detailed'],
        default='standard',
        help='摘要模式: brief(简略), standard(标准), detailed(详细) [默认: standard]'
    )

    parser.add_argument(
        '-o', '--output',
        help='输出摘要到指定文件'
    )

    parser.add_argument(
        '--print',
        action='store_true',
        help='在终端打印摘要内容'
    )

    parser.add_argument(
        '--stats',
        action='store_true',
        help='仅显示文档统计信息'
    )

    args = parser.parse_args()

    try:
        print_header()

        # 创建处理器并分析文档
        print_info(f"正在分析文档: {args.file}")

        processor = DocumentProcessor(args.file)
        result = processor.analyze()

        # 显示基本信息
        print_success("文档分析完成")
        print()

        # 显示文件信息
        file_info = result['file_info']
        print_colored("📄 文件信息:", Fore.YELLOW)
        print(f"  文件名: {file_info['name']}")
        print(f"  格式: {file_info['format'].upper()}")
        print(f"  大小: {file_info['size'] / 1024:.2f} KB")
        print()

        # 显示统计信息
        text_stats = result['text_stats']
        word_count = text_stats['word_count']
        print_colored("📊 文本统计:", Fore.YELLOW)
        print(f"  总字数: {word_count['total']}")
        print(f"  中文: {word_count['chinese']}")
        print(f"  英文: {word_count['english']}")
        print(f"  语言: {text_stats['language']}")
        print(f"  句子数: {text_stats['sentence_count']}")
        print()

        # 显示关键词
        keywords = result['keywords']
        print_colored("🔑 核心关键词:", Fore.YELLOW)
        print(f"  {', '.join(keywords)}")
        print()

        # 根据参数执行操作
        if args.stats:
            # 仅显示统计信息
            print_success("统计信息显示完成")
            return

        # 生成摘要
        print_info(f"正在生成{args.mode}模式摘要...")
        summary = processor.generate_summary(mode=args.mode)

        # 保存摘要
        if args.output:
            processor.save_summary(args.output, mode=args.mode)
            print_success(f"摘要已保存到: {args.output}")
            print()

        # 打印摘要
        if args.print or not args.output:
            print_colored("📝 文档摘要:", Fore.YELLOW)
            print()
            print_colored(summary, Fore.WHITE)
            print()

        print_success("分析完成!")

    except FileNotFoundError as e:
        print_error(str(e))
        sys.exit(1)
    except ValueError as e:
        print_error(str(e))
        sys.exit(1)
    except Exception as e:
        print_error(f"分析过程中发生错误: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
