import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)
model_name = os.getenv("MODEL_NAME")

# 第 1 步：只让模型提炼 3 个核心要点
step1 = client.chat.completions.create(
    model=model_name,
    messages=[
        {"role": "user", "content": "请用3条极简要点，概括 Workflow 和 Autonomous Agent 的核心区别。"}
    ],
)
outline = step1.choices[0].message.content
print("====== 第1步产出（要点大纲） ======\n", outline)

# 第 2 步：把第1步的产出(outline)塞给第2步，改写成口语化面试回答
step2 = client.chat.completions.create(
    model=model_name,
    messages=[
        {"role": "user", "content": f"请根据以下要点，写成一段150字以内、适合面试官面前口头讲述的通俗回答：\n{outline}"}
    ],
)
final_answer = step2.choices[0].message.content
print("\n====== 第2步产出（最终面试口述版） ======\n", final_answer)