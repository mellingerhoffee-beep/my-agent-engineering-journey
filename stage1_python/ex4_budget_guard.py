input_user=input("已花费金额")
input_step=input("已运行步数")
price=float(input_user)
step=int(input_step)
if price >= 5.0 or step >= 10:
    print("触发熔断！立即停止Agent!")
elif price >= 2.0 and step >= 5:
    print("预警：消耗偏高，请注意。")
else:
    print("状态正常，继续运行。")    
