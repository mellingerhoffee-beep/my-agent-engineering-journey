

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),   
)

for attempt in range(1,4):
    print(f"第{attempt}次尝试调用接口...")
    try:
        response = client.chat.completions.create(
            model=os.getenv("MODEL_NAME"),
            messages=[
                {"role": "system", "content": "你是一个简洁的助手"},
                {"role": "user", "content": "你好,请问1+1等于几?"},
            ],
        )
        print("模型回复:",response.choices[0].message.content)
        break
    except Exception as e:
        print(f"第{attempt}次失败，原因: {e}")
