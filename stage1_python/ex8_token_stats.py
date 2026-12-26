logs = [
    {"model": "qwen-plus", "input_tokens": 1200, "output_tokens": 300},
    {"model": "qwen-plus", "input_tokens": 3500, "output_tokens": 800},
    {"model": "qwen-turbo", "input_tokens": 800, "output_tokens": 200},
]
total_in = 0
total_out = 0
plus_count = 0
for log in logs:
    total_in += log["input_tokens"]
    total_out+= log["output_tokens"]
    if log["model"] == "qwen-plus":
       plus_count += 1
print(f"总输入：{total_in},总输出：{total_out},qwen-plus调用次数：{plus_count}")