#!/usr/bin/env python3
"""
MarkItDown 批量文件转换脚本
用法：
  python3 convert.py <文件或文件夹路径>

将指定路径下的所有文件转换为 Markdown (.md) 格式，
输出到工作区的 converted_md/ 文件夹中，保持原文件夹结构。
"""

import sys
import os
import subprocess
from pathlib import Path

# ---- 配置 ----
# 输出目录（统一放在此脚本所在的文件夹内）
SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_ROOT = SCRIPT_DIR / "converted_md"

# markitdown 可执行文件路径
MARKITDOWN_BIN = "/usr/local/bin/markitdown"


def convert_file(input_path: Path, output_path: Path) -> bool:
    """将单个文件转换为 Markdown"""
    # 确保输出目录存在
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # 如果输出文件已存在，跳过
    if output_path.exists():
        print(f"  ⏭  跳过（已存在）: {output_path.name}")
        return True

    print(f"  🔄 转换中: {input_path.name} ...", end=" ")

    try:
        result = subprocess.run(
            [MARKITDOWN_BIN, str(input_path), "-o", str(output_path)],
            capture_output=True,
            text=True,
            timeout=120  # 大文件最多等 2 分钟
        )
        if result.returncode == 0:
            print("✅ 完成")
            return True
        else:
            print(f"❌ 失败")
            if result.stderr.strip():
                print(f"     错误: {result.stderr.strip()}")
            return False
    except subprocess.TimeoutExpired:
        print("⏰ 超时")
        return False
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False


def process_path(input_path: Path) -> dict:
    """处理一个路径（文件或文件夹），返回统计信息"""
    stats = {"成功": 0, "失败": 0, "跳过": 0}

    if not input_path.exists():
        print(f"❌ 路径不存在: {input_path}")
        return stats

    # ---- 情况1：单个文件 ----
    if input_path.is_file():
        output_file = OUTPUT_ROOT / (input_path.stem + ".md")
        if convert_file(input_path, output_file):
            stats["成功"] += 1
        else:
            stats["失败"] += 1
        return stats

    # ---- 情况2：文件夹 ----
    if input_path.is_dir():
        print(f"📁 扫描文件夹: {input_path}")
        files = [f for f in input_path.rglob("*") if f.is_file()]
        print(f"   找到 {len(files)} 个文件\n")

        for i, file_path in enumerate(files, 1):
            # 计算相对路径，保持文件夹结构
            relative = file_path.relative_to(input_path)
            # 将扩展名改为 .md
            output_file = OUTPUT_ROOT / relative.with_suffix(".md")

            print(f"[{i}/{len(files)}] {relative}")
            if convert_file(file_path, output_file):
                stats["成功"] += 1
            else:
                stats["失败"] += 1

        return stats

    print(f"❌ 路径类型不支持: {input_path}")
    return stats


def main():
    if len(sys.argv) < 2:
        print("=" * 50)
        print("  MarkItDown 文件转换工具")
        print("=" * 50)
        print()
        print("用法: python3 convert.py <文件或文件夹路径>")
        print()
        print("示例:")
        print("  python3 convert.py ~/Documents/report.pdf")
        print("  python3 convert.py ~/Desktop/MyProject/")
        print()
        print("所有文件将转换为 .md 格式，输出到: converted_md/")
        sys.exit(0)

    input_path = Path(sys.argv[1]).expanduser().resolve()

    print()
    print("=" * 50)
    print("  MarkItDown 文件转换工具")
    print("=" * 50)
    print(f"  输入: {input_path}")
    print(f"  输出: {OUTPUT_ROOT}")
    print("=" * 50)
    print()

    stats = process_path(input_path)

    print()
    print("=" * 50)
    print(f"  转换完成！")
    print(f"  成功: {stats['成功']}  失败: {stats['失败']}")
    print(f"  输出目录: {OUTPUT_ROOT}")
    print("=" * 50)

    # 如果有失败的文件，返回非零退出码
    if stats["失败"] > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
