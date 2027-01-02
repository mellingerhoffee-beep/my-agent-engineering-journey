import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
class AIAgent:
    def __init__(self,name,system_prompt):
        self.name = name
        self.client = OpenAI(
        api_key =os.getenv("API_KEY"),
        base_url = os.getenv("BASE_URL"),
    )
        self.model_name = os.getenv("MODEL_NAME")
        self.rounds = 0
        self.messages = [
            {"role":"system","content":system_prompt}
        ]
    def chat(self,user_text):
        self.messages.append({"role":"user","content":user_text})
        response = self.client.chat.completions.create(
            model = self.model_name,
            messages = self.messages,
        )
        reply = response.choices[0].message.content
        self.messages.append({"role": "assistant","content":reply})
        self.rounds += 1
        return reply
    def __str__(self):
        return f"AIAgent<{self.name}>(已对话 {self.rounds}轮)"
class SafeAIAgent(AIAgent):
    def __init__(self,name,system_prompt,max_rounds=2):
        super().__init__(name, system_prompt)
        self.max_rounds = max_rounds
    def chat(self,user_text):
        if self.rounds >= self.max_rounds:
           raise RuntimeError(f"{self.name}已达最大对话轮次{self.max_rounds}!")
        return super().chat(user_text)
if __name__ == "__main__":
    teacher = SafeAIAgent("严格老师","你是严格的Python老师，回答不超过30字",max_rounds=2)
    poet = SafeAIAgent("古风诗人", "你只能用七言绝句回答问题", max_rounds=2)
    print("【老师】", teacher.chat("什么是面向对象？"))
    print("【诗人】", poet.chat("什么是面向对象？"))
    print(teacher)
    print(poet)

    # 继续和老师聊第 2 句、第 3 句，验证第 3 句触发熔断
    print("【老师第2句】", teacher.chat("能再举个生活例子吗？"))
    try:
        print("【老师第3句】", teacher.chat("再说一遍"))
    except RuntimeError as e:
        print("🚨 成功拦截：", e)

    
