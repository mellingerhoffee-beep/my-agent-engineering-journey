from my_tools import get_local_time
note = input("请输入一条学习记录：")
with open("stage1_python/my_diary.md","a",encoding="utf-8",) as f:
    f.write(f"-[{get_local_time()}]{note}\n")

with open("stage1_python/my_diary.md","r",encoding="utf-8") as f:
    content = f.read()
    print("======= 当前日记全部内容 ======")
    print(content)