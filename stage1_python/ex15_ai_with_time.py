from my_tools import get_local_time
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)
now = get_local_time()
print(get_local_time())
ask_question = input("请输入你的问题：")
try:
    response = client.chat.completions.create(
    model=os.getenv("MODEL_NAME"),
    messages=[
        {"role": "system", "content": f"你是一个简洁的AI助手。当前真实北京时间是：{now}。请结合这个时间回答问题。"},
        {"role":"user", "content":ask_question},
    ],
)
    print(response.choices[0].message.content)
except Exception as e:
    print(f"错误！原因：{e}")


