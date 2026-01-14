import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载 .env
load_dotenv()

# 获取配置
api_key = os.getenv("GOOGLE_API_KEY")
#base_url = os.getenv("OPENAI_BASE_URL")

print(f"--- 测试配置 ---")
#print(f"URL: {base_url}")
print(f"Key: {api_key[:5]}...{api_key[-5:]}")
print("-" * 20)

client = OpenAI(
    api_key=api_key,
#    base_url=base_url
)

# 测试 1: 直接强行对话 (不查列表，直接试)
# 我们尝试最标准的 Gemini 1.5 Flash 名字
model_to_test = "gemini-1.5-flash"

try:
    print(f"\n正在尝试使用模型: {model_to_test} 发送请求...")
    response = client.chat.completions.create(
        model=model_to_test,
        messages=[
            {"role": "user", "content": "Hello, answer me in one word."}
        ]
    )
    print("✅ 成功！Google 回复了：")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"❌ 失败！错误详情:\n{e}")