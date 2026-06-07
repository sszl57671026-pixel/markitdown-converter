#!/bin/bash
# MarkItDown 转换器 - 双击启动文件
# 将此文件放在 convert.py 同一目录下，双击即可运行

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CONVERT_PY="$SCRIPT_DIR/convert.py"
CONVERTED_DIR="$SCRIPT_DIR/converted_md"

# 输出目录不存在时自动创建
mkdir -p "$CONVERTED_DIR"

clear

echo "╔══════════════════════════════════════════════════╗"
echo "║       MarkItDown 文件转换工具 v1.0              ║"
echo "║                                                  ║"
echo "║  支持格式: PDF, Word, Excel, PPT, HTML,          ║"
echo "║            CSV, JSON, XML, 图片 等               ║"
echo "╚══════════════════════════════════════════════════╝"
echo ""

# 接收用户输入
echo "请将文件或文件夹拖入此窗口，或手动输入路径："
echo ""
read -r INPUT_PATH

# 去除路径两端的空白和引号（拖入时可能带引号）
INPUT_PATH=$(echo "$INPUT_PATH" | sed 's/^[[:space:]'"'"'"]*//;s/[[:space:]'"'"'"]*$//')

if [ -z "$INPUT_PATH" ]; then
    echo "❌ 未输入任何路径，按任意键退出..."
    read -n 1
    exit 1
fi

echo ""
echo "正在转换，请稍候..."
echo ""

# 运行转换脚本
python3 "$CONVERT_PY" "$INPUT_PATH"

echo ""
echo "按任意键退出..."
read -n 1
