
while True:
    try:
       total_tokens = int(input("请输入总Token数:"))
       break
    except ValueError:
        print("ImportWarning: 请输入一个有效的整数。")
while True:
    try:
       steps = int(input("请输入总步数："))
       break
    except ValueError:
        print("Error: 除以零错误。请确保输入的总Token数不为零。")
try:
    avg = total_tokens / steps
except ZeroDivisionError:
    print("错:总步数不能为0!")
else:
    print(f"平均每步消耗：{avg:.2f}Token")
finally:
    print("-----统计流程结束------")