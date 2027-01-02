class TokenWallet:
    def __init__(self,owner,balance=10.0):
         self.owner = owner
         self.balance = balance
    @property
    def balance(self):
         return self._balance
    @balance.setter
    def balance(self,value):
         if value < 0:
              raise ValueError("余额不能为负数！")
         self._balance = value

    def spend(self,amount):
         if amount < 0:
              raise ValueError("消费金额不能为负！")
         elif amount > self.balance:
              raise ValueError("余额不足")
         self.balance = self.balance - amount
    def __str__(self):
         return f"钱包[{self.owner}]剩余：{self.balance:.2f}"

if __name__ == "__main__":
    wallet = TokenWallet("小明",10.0)
    print(wallet)
    wallet.spend(3.5)
    print(wallet)

     
         