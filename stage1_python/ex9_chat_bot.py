import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)
messages = [
    {"role": "system", "content": "你是一个简洁友好的AI助手，每次回复不超过50字。"}
]
rounds = 0
while rounds < 5:
    user_input = input("你：").strip()
    if user_input == "quit" or user_input == "退出":
         print("再见！")
         break
    if user_input == "":
         continue
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
    model=os.getenv("MODEL_NAME"),
    messages=messages
)
    reply = response.choices[0].message.content
    print(f"AI：{reply}")
    messages.append({"role": "assistant", "content": reply})
    rounds += 1