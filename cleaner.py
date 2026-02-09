import os
import time
from openai import OpenAI

# ================= 配置区域 =================
# 1. 这里填你的阿里云 DashScope API Key
#这是魔搭的key
API_KEY = "XXX" 
#这是timi的key
#API_KEY = "XXX"
# 2. 魔搭/DashScope 的 OpenAI 兼容接口地址 (固定写法)
BASE_URL = "https://api-inference.modelscope.cn/v1/"


# 3. 模型选择
# 推荐: "qwen-plus" (能力强，价格适中，处理书本校对效果很好)
# 顶配: "qwen-max" (能力最强，但稍贵)
# 性价比: "qwen-turbo" (便宜，但对复杂排版可能不够聪明)
# 甚至现在 DashScope 也支持 DeepSeek: "deepseek-v3"
MODEL_NAME = "Qwen/Qwen3-32B" 
#MODEL_NAME = "deepseek-ai/DeepSeek-R1-0528"
# 输入和输出文件
INPUT_FILE = "ocr_result.txt"   # Umi-OCR 导出的文件
OUTPUT_FILE = "book_cleaned.md"

# 每次发送给 AI 的字符数
# 通义千问的上下文很长，可以适当调大，但为了稳定建议 3000-4000
CHUNK_SIZE = 3000 
# ===========================================

# 初始化客户端
client = OpenAI(
    api_key=API_KEY, 
    base_url=BASE_URL
)

def get_ai_correction(text_chunk):
    """
    调用 LLM  进行清洗
    """
    system_prompt = """
    你是一个专业的图书数字化校对专家。你的任务是将OCR识别后的文本转化为干净的Markdown格式。
    
    请严格遵守以下规则：
    1. 【合并段落】OCR结果中往往每一行都是断开的。请根据语义，将属于同一段落的文字合并，去除多余换行符。
    2. 【修正错误】修正明显的错别字（如形近字识别错误）和标点符号错误。
    3. 【保留原意】严禁改写、摘要或删除原文内容，必须保持“原汁原味”。如果遇到不确定的乱码，请保留原样。
    4. 【排版格式】
       - 使用 Markdown 格式。
       - 遇到章节标题，请使用 ## 或 ### 标识。
       - 遇到列表，使用 - 或 1. 标识。
    5. 【去除噪音】如果文本中包含页眉、页脚或页码数字，请直接删除。
    6. 文中出现“≦ index-XXX.png ≧”的内容请直接删除。

    """

    user_prompt = f"""
    以下是待处理的文本片段：
    
    {text_chunk}
    
    请输出修正后的 Markdown 内容（只输出内容，不要包含"好的"、"当然"等客套话）：
    """

    # 重试机制 (防止网络抖动)
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                stream=False,
                # 通义千问支持较高的 top_p，这里用 temperature 控制稳定性
                temperature=0.1,
                # 非流式调用必须禁用 enable_thinking
                extra_body={"enable_thinking": False}
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"API Error (Attempt {attempt+1}/{max_retries}): {e}")
            if attempt < max_retries - 1:
                time.sleep(2) # 等两秒重试
            else:
                return text_chunk # 彻底失败则返回原文，防止丢数据

def process_file():
    if not os.path.exists(INPUT_FILE):
        print(f"错误: 找不到输入文件 {INPUT_FILE}")
        return

    # 1. 读取原始 OCR 文本
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        raw_text = f.read()

    print(f"原始文本长度: {len(raw_text)} 字符")
    
    # 2. 简单切分 (建议进阶使用滑动窗口)
    chunks = []
    start = 0
    while start < len(raw_text):
        end = min(start + CHUNK_SIZE, len(raw_text))
        
        # 寻找最近的换行符进行软切分，避免切断句子
        if end < len(raw_text):
            lookback = raw_text.rfind('\n', end - 100, end)
            if lookback != -1:
                end = lookback + 1
        
        chunks.append(raw_text[start:end])
        start = end
        
    print(f"共切分为 {len(chunks)} 个片段，使用模型: {MODEL_NAME}")

    # 3. 清空旧输出文件
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)

    # 4. 循环处理
    for i, chunk in enumerate(chunks):
        print(f"正在处理第 {i+1}/{len(chunks)} 块...")
        
        cleaned_text = get_ai_correction(chunk)
        
        # 追加写入
        with open(OUTPUT_FILE, 'a', encoding='utf-8') as f:
            f.write(cleaned_text + "\n\n")
            
    print(f"全部完成！文件已保存至: {OUTPUT_FILE}")

if __name__ == "__main__":
    process_file()