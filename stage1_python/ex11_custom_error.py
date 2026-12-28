class BudgetError(Exception):
    pass
def check_budget(cost):
    if cost < 0:
        raise ValueError("成本不能为负数！")
    elif cost > 10.0:
        raise BudgetError("预算超出限制！")
    else:
        return "预算检查通过。"
def main():
    while True:
        try:
           user_price = float(input("请输入成本:"))
           break
        except ValueError:
            print("格式不对，请重新输入纯数字！")
    try:
            final_value = check_budget(user_price)
            print(final_value)
    except BudgetError as e:
            print(f"预算错误：{e}")
    except ValueError as e:
            print(f"数值违规：{e}")
if __name__ =="__main__":
     main()