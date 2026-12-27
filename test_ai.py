import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
api_key=os.getenv("API_KEY"),
base_url=os.getenv("BASE_URL"),
)

response=client.chat.completions.create(
    model=os.getenv("MODEL_NAME"),
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你好！这是我作为零基础学生跑通的第一段AI代码，请给我一句简短的鼓励。"},

        ]
)

print("模型回复：",response.choices[0].message.content)
