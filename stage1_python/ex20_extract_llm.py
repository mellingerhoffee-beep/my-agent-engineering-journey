import re
llm_output = """
<thought>
用户想查订单 ORD-99812 和 ORD-99815 的价格。
先查数据库得到价格分别是 128 元和 256 元。
</thought>
<answer>
您的两个订单总价为 384 元，预计 2026-12-31 送达。
</answer>
"""
answer = re.search(r"<answer>(.*?)</answer>",llm_output,flags=re.DOTALL)
if answer:
    print(answer.group(1).strip())

order_list = re.findall(r"ORD-\d+",llm_output)
date_list = re.findall(r"\d{4}-\d{2}-\d{2}",llm_output)
print("订单号：", order_list)
print("送达日期：", date_list)
