class Transaction:
    def __init__(self,amount, category, transactionType, date):
        self.amount=amount
        self.category=category
        self.transactionType=transactionType
        self.date=date
     
class Wallet:
    def __init__(self,transactions=None):
        self.transactions= list(transactions) if transactions else [] 
        
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
    
    def total_income(self):
        return sum(item.amount for item in self.transactions if item.transactionType =="income")
    
    def total_expense(self):
            return sum(item.amount for item in self.transactions if item.transactionType =="expense")
        
    
    def get_balance(self):
        return self.total_income()-self.total_expense()
                

my_wallet = Wallet()
  
my_wallet.add_transaction(Transaction(3000, input("Enter category transaction?"),input("Enter transcation type? income or expense "), "2026-12-01"))
my_wallet.add_transaction(Transaction(85.50, "Groceries", "expense", "2026-12-03"))
my_wallet.add_transaction(Transaction(120, "Utilities", "expense", "2026-12-05"))


# Check totals
print(f"\nTotal Income:  ${my_wallet.total_income():.2f}")
print(f"Total Expense: ${my_wallet.total_expense():.2f}")
print(f"Net Balance:   ${my_wallet.get_balance():.2f}") 