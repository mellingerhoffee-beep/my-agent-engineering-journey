def get_local_time():
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def calc_cost(in_tokens,out_tokens):
    total_cost = (in_tokens /1000000)*2.0 + (out_tokens /1000000)*8.0
    return total_cost
if __name__ == "__main__":
    print("正在直接测试 my_tools.py:",get_local_time())