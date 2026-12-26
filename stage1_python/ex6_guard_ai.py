import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
api_key=os.getenv("API_KEY"),
base_url=os.getenv("BASE_URL"),
)
question=input("请输入你想问的问题：")
if "时间" in question or "天气" in question:
    print("拦截成功：此类实时问题应交给工具插件处理，本次节省了 API 费用！。")
else:
    response=client.chat.completions.create(
       model=os.getenv("MODEL_NAME"),
       messages=[
        {"role":"user","content":question},
    ],
)
    print("模型回复：",response.choices[0].message.content)