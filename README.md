# markitdown-converter

This directory contains scripts to convert and process Markdown files.

Contents:
- `convert.py` — conversion utility
- `convert.command` — helper command

Usage:
1. Inspect `convert.py` and `convert.command`.
2. Ensure required Python environment is available.
3. Initialize a git repo and push to GitHub (see instructions in parent workspace).
# MarkItDown 文件转换工具

基于 Microsoft [MarkItDown](https://github.com/microsoft/markitdown) 的多格式文件批量转换工具。将 PDF、Word、Excel、PPT、HTML、图片等各种格式的文件一键转换为 Markdown (`.md`) 文件。

## 支持格式

| 格式 | 扩展名 |
|------|--------|
| PDF | `.pdf` |
| Word | `.docx` |
| PowerPoint | `.pptx` |
| Excel | `.xlsx` |
| HTML | `.html`, `.htm` |
| 图片（含 OCR） | `.jpg`, `.png`, `.gif`, `.bmp`, `.tiff` |
| 音频（含转录） | `.mp3`, `.wav`, `.m4a` |
| 纯文本 | `.txt`, `.csv`, `.json`, `.xml` |
| 压缩包 | `.zip` |

## 环境要求

- **macOS**（脚本针对 macOS 编写）
- **Python 3.8+**
- **markitdown**（已通过 Homebrew 安装或 `pip install markitdown`）

```bash
# 如未安装 markitdown，执行：
pip3 install markitdown
```

## 项目结构

```
markitdown-converter/
├── convert.command    ← 双击启动文件
├── convert.py         ← 核心转换脚本
├── README.md          ← 本说明文件
└── converted_md/      ← 转换输出目录（自动创建）
```

## 使用方式

### 方式一：双击启动（推荐）

1. 在 Finder 中打开 `markitdown-converter/` 文件夹
2. 双击 `convert.command`
3. 在弹出的终端窗口中拖入文件或文件夹，按回车
4. 等待转换完成，结果保存在 `converted_md/` 目录

### 方式二：命令行

```bash
# 转换单个文件
python3 ~/Desktop/Claude/markitdown-converter/convert.py ~/Documents/report.pdf

# 转换整个文件夹（保持子目录结构）
python3 ~/Desktop/Claude/markitdown-converter/convert.py ~/Desktop/MyProject/
```

## 功能说明

- **保持目录结构**：转换文件夹时，输出的 `.md` 文件会保持原始的子目录结构
- **跳过已有文件**：同名 `.md` 文件已存在时自动跳过，避免重复转换
- **独立错误处理**：单个文件转换失败不影响其他文件
- **批量进度显示**：转换文件夹时显示实时进度 `[当前/总数]`

## 输出示例

```
输入: ~/Documents/项目资料/
输出: converted_md/

📁 原目录结构:
项目资料/
├── 需求文档.docx
├── 数据表格.xlsx
└── 附件/
    └── 截图.png

📄 转换后:
converted_md/
├── 需求文档.md
├── 数据表格.md
└── 附件/
    └── 截图.md
```

## 常见问题

### Q: 双击 .command 文件后提示"无法打开"？
> 右键点击文件 → 选择"打开" → 点击"仍要打开"。终端首次运行未签名脚本需要手动放行一次。

### Q: 转换图片没有文字？
> 确保图片中包含可识别的文字内容。MarkItDown 使用 OCR 提取图片文字，纯风景图等无文字图片将生成空白输出。

### Q: 大文件转换很慢？
> PDF 和大型文档转换时间较长，脚本设置了 2 分钟超时。如遇超时可尝试先拆分文件再转换。

### Q: 提示 `markitdown: command not found`？
> 执行 `pip3 install markitdown` 安装后重试。
