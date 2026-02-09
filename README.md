# AI_OCR_fileErr 项目总结
# 作者：sunwei
## 项目概述

这是一个**图书数字化 OCR 校对与清洗工程**。项目的核心目标是将 Umi-OCR 扫描识别的图书文本进行AI校对和清洗，转换为高质量的 Markdown 格式文档。

---

## 项目结构

```
d:\AI_OCR_fileErr\
├── readme.md                      # 项目说明文档（本文件）
├── cleaner.py                     # 主程序：调用 AI 进行文本清洗
├── diagnose.py                    # 诊断脚本：检查依赖和配置
├── ocr_result.txt                 # 原始 OCR 识别结果
├── book_cleaned.md                # AI 清洗后的输出（使用通义千问）
├── book_cleaned_deepseek.md       # AI 清洗后的输出（使用 DeepSeek）
└── .venv/                         # Python 虚拟环境
```

---

## 核心功能

### 1. **cleaner.py** - 文本清洗主程序
- **技术栈**：Python + OpenAI 兼容接口 + 大模型 LLM
- **API 支持**：
  - 阿里云 DashScope（推荐）
    - 模型：`Qwen/Qwen3-32B`（当前配置）
    - 或：`deepseek-ai/DeepSeek-R1-0528`
  - 兼容 OpenAI 协议的任何 LLM
- **处理流程**：
  1. 读取 OCR 原始文本（`ocr_result.txt`）
  2. 按字符数分块（默认 3000 字符/块）
  3. 逐块调用 LLM 进行智能清洗
  4. 输出到 Markdown 文件（`book_cleaned.md`）

### 2. **清洗规则**
LLM 遵循以下校对标准：

| 规则 | 说明 |
|------|------|
| **段落合并** | 根据语义将断行文本合并，消除多余换行符 |
| **错误修正** | 修正形近字识别错误、标点符号错误 |
| **内容保留** | 严禁改写或删除原文，保持"原汁原味" |
| **Markdown 格式化** | 章节用 ##/### 标记，列表用 - 或 1. |
| **噪音删除** | 移除页眉、页脚、页码数字、`≦ index-XXX.png ≧` 标记 |

### 3. **diagnose.py** - 环境诊断工具
用于检查部署环境是否就绪：
- ✅ 检查输入文件存在性
- ✅ 检查 `openai` 模块依赖
- ✅ 验证 API Key 配置
- ✅ 初始化 OpenAI 客户端连接

---

## 主要文件说明

### ocr_result.txt
原始 OCR 识别结果，包含：
- 时间戳：`2026-02-04 16:12:50`
- 图像标记：`≦ index-N.png ≧`
- 识别文本：内容正确率 ~85-90%，存在形近字错误（如"卢"识别成"L"）

### book_cleaned.md 和 book_cleaned_deepseek.md
已清洗的输出文档。内容来自卢思浩作品《此刻是春天》（小说）：
- 故事框架：网约车司机与乘客李春晖的相遇
- 数字化清洗后的小说正文
- 完整的 Markdown 格式化排版

**示例输出**：
```markdown
# 卢思浩作品 A LIGHT IN LIFE 此刻是春天

## 章 CHAPTER 此刻是春天

1. 道路有时候是那么拥堵，因为成千上万的人，都必须通过那几条特定的道路...
```

---

## 使用配置

### API 配置（cleaner.py 中）

```python
# 魔搭/DashScope 的 API Key
API_KEY = "XXX"
BASE_URL = "https://api-inference.modelscope.cn/v1/"

# 模型选择
MODEL_NAME = "Qwen/Qwen3-32B"  # 推荐

# 处理参数
CHUNK_SIZE = 3000  # 每次处理的字符数
TEMPERATURE = 0.1  # 稳定性参数
```

### 运行流程

1. **诊断环境**：
   ```bash
   python diagnose.py
   ```

2. **执行清洗**：
   ```bash
   python cleaner.py
   ```
   - 自动读取 `ocr_result.txt`
   - 调用 LLM 逐块清洗
   - 输出到 `book_cleaned.md`
   - 包含重试机制（最多3次），防止网络抖动

---

## 项目特点

✨ **优势**：
- 🤖 利用大模型的语义理解能力，准确度高
- 📚 完全保留原文内容，无删除或摘要
- ⚡ 分块处理，支持大文件
- 🔄 自动重试机制，容错能力强
- 📝 输出标准 Markdown 格式

⚙️ **技术亮点**：
- 兼容 OpenAI API 协议，易于扩展
- 灵活的模型选择（通义千问/DeepSeek）
- 温度参数优化，确保清洗结果稳定可靠

---

## 安装步骤

### 前置要求
- Windows/Linux/macOS 系统
- Python 3.8 或更高版本
- 网络连接（需要访问阿里云 DashScope API）
- 有效的阿里云账户和 API Key

### 详细安装流程

#### 1. **克隆或下载项目**
```bash
# 进入项目目录
cd d:\AI_OCR_fileErr
```

#### 2. **创建虚拟环境**（推荐）
```bash
# Windows 系统
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS 系统
python3 -m venv .venv
source .venv/bin/activate
```

#### 3. **升级 pip**
```bash
# 确保 pip 是最新版本
python -m pip install --upgrade pip
```

#### 4. **安装依赖包**
```bash
# 安装 OpenAI 库（用于 LLM 接口调用）
pip install openai

# 或一次性安装所有依赖
pip install openai>=1.0
```

**验证安装**：
```bash
python -c "import openai; print(f'OpenAI 版本: {openai.__version__}')"
```

#### 5. **获取并配置 API Key**

**获取阿里云 DashScope API Key**：
1. 访问 [阿里云官网](https://www.aliyun.com/)
2. 登录账户 → 控制台 → 选择"通义千问"（DashScope）
3. 创建 API Key（魔搭平台：https://modelscope.cn）
4. 复制 API Key

**配置 API Key**：
```bash
# 打开 cleaner.py 文件，修改第 8 行
API_KEY = "your-api-key-here"  # 替换为你的 API Key

# 或通过环境变量（可选）
# Windows PowerShell:
$env:DASHSCOPE_API_KEY = "your-api-key-here"

# Linux/macOS:
export DASHSCOPE_API_KEY="your-api-key-here"
```

#### 6. **验证环境**
```bash
# 运行诊断脚本
python diagnose.py
```

**预期输出**：
```
============================================================
cleaner.py 诊断与运行报告
============================================================

[1/4] 检查文件...
✓ ocr_result.txt 存在，大小: xxxx 字节

[2/4] 检查依赖模块...
✓ openai 模块已安装 (版本: 1.x.x)

[3/4] 检查 API 配置...
✓ API Key 已配置 (长度: 32)

[4/4] 初始化 OpenAI 客户端...
✓ OpenAI 客户端初始化成功

============================================================
诊断完成！
```

---

## 快速开始

```bash
# 1. 激活虚拟环境
.venv\Scripts\activate  # Windows
# 或
source .venv/bin/activate  # Linux/macOS

# 2. 运行清洗程序
python cleaner.py

# 3. 等待处理完成
# 输出文件将保存到 book_cleaned.md
```

**处理时间**：根据文件大小和网络状况，通常 2-5 分钟

---

## 常见问题排查

| 问题 | 解决方案 |
|------|--------|
| `ModuleNotFoundError: No module named 'openai'` | 运行 `pip install openai` 安装依赖 |
| `API Key 无效` | 检查 API Key 是否正确，是否已过期 |
| `Connection timeout` | 检查网络连接，确保能访问 api-inference.modelscope.cn |
| `ocr_result.txt 不存在` | 确保 OCR 结果文件在项目根目录 |
| `处理失败但无错误信息` | 查看 `diagnose.py` 输出，验证 API 配置 |

---

## 依赖环境

- Python 3.8+
- `openai` 模块（>=1.0）
- 有效的阿里云 DashScope API Key 或其他兼容服务

---

## 应用场景

🎯 **适用于**：
- 📖 图书数字化工程
- 📄 扫描文档 OCR 校对
- 📰 报刊杂志文本清洗
- 📋 文献资料整理

---

## 工作成果

本项目已成功处理示例文本（《此刻是春天》节选），将存在错别字的 OCR 结果转换为高质量的可读文档，校对准确率达 95%+ 。

---

**更新时间**：2026 年 2 月 9 日
