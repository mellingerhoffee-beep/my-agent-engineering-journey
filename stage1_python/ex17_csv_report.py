import csv
from my_tools import calc_cost
rows = [
    {"model": "qwen-plus", "input_tokens": 1200, "output_tokens": 300},
    {"model": "qwen-plus", "input_tokens": 3500, "output_tokens": 800},
    {"model": "qwen-turbo", "input_tokens": 800, "output_tokens": 200},
]

with open("stage1_python/token_logs.csv","w",encoding="utf-8",newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["model","input_tokens","output_tokens"])
    writer.writeheader()
    writer.writerows(rows)
total_cost = 0
with open("stage1_python/token_logs.csv","r",encoding="utf-8") as f:
     for row in csv.DictReader(f):
          in_t = int(row["input_tokens"])
          out_t = int(row["output_tokens"])
          total_cost += calc_cost(in_t,out_t)
print(f"总费用：{total_cost:.4f}")