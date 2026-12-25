

def format_prompt(role, task):
    role=role.strip()
    task=task.strip()
    return f"请你扮演{role}，你的任务是{task}。"
def main():
    role=input("请输入你想要扮演的角色：")
    task=input("请输入你想要完成的任务：")
    prompt=format_prompt(role, task)
    print(prompt)
main()