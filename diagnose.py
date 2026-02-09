import os
import sys

print("=" * 60)
print("cleaner.py 诊断与运行报告")
print("=" * 60)

# 1. 检查文件存在性
print("\n[1/4] 检查文件...")
input_file = r"d:\AI_OCR_fileErr\ocr_result.txt"
if os.path.exists(input_file):
    file_size = os.path.getsize(input_file)
    print(f"✓ ocr_result.txt 存在，大小: {file_size} 字节")
else:
    print(f"✗ ocr_result.txt 不存在")

# 2. 检查依赖模块
print("\n[2/4] 检查依赖模块...")
try:
    import openai
    print(f"✓ openai 模块已安装 (版本: {openai.__version__})")
except ImportError as e:
    print(f"✗ openai 模块未安装: {e}")

# 3. 检查 API Key
print("\n[3/4] 检查 API 配置...")
api_key = "ms-d755dc26-81f6-466a-9cf7-9c10c6c2a18e"
if api_key and len(api_key) > 0:
    print(f"✓ API Key 已配置 (长度: {len(api_key)})")
else:
    print("✗ API Key 未配置")

# 4. 尝试初始化客户端 (仅初始化，不发送请求)
print("\n[4/4] 初始化 OpenAI 客户端...")
try:
    from openai import OpenAI
    client = OpenAI(
        api_key=api_key,
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    print("✓ OpenAI 客户端初始化成功")
    print("\n客户端配置:")
    print(f"  - API Base URL: {client.base_url}")
    print(f"  - 模型: qwen-plus")
except Exception as e:
    print(f"✗ 初始化失败: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("诊断完成！")
print("=" * 60)
print("\n说明:")
print("- 脚本会通过阿里云 DashScope API 调用大模型进行文本清洗")
print("- API Key 有效期与阿里云账户配置有关")
print("- 运行时脚本会自动处理 ocr_result.txt 并输出到 book_cleaned.md")
print("- 处理过程可能需要几分钟，取决于文件大小和网络状况")
print("\n建议:")
print("1. 如果 API Key 无效，请在 cleaner.py 中更新 API_KEY")
print("2. 确保网络连接正常，能访问阿里云接口")
print("3. 查看阿里云账户的 API 配额使用情况")
