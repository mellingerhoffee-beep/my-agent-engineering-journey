user=input("输入Token数")
user1=input("输出Token数")
text_user=int(user)
text_user1=int(user1)
def token_cost(text_user,text_user1):
    cost=(text_user+text_user1)*0.002/1000
    return cost

total_cost = token_cost(text_user, text_user1)
print(f"总成本: {total_cost:.4f}")