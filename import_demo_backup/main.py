import traceback
import json
# Starter code for BankAccount manager

class JsonSerializableMixin:
    def to_json(self):
        return json.dumps(self.__dict__)
    

class JsonDeserializableMixin:
    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str)) 
        

class ManagedAccount(JsonSerializableMixin, JsonDeserializableMixin):
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def __str__(self):
        return f"ManagedAccount(owner={self.owner}, balance={self.balance})"

    def __lt__(self, other):
        if not isinstance(other, ManagedAccount):
            return NotImplemented
        return self.balance < other.balance

class AccountManager:
    """AccountManager stores bank accounts"""
    def __init__(self):
        self.accounts: ManagedAccount = []

    def find_account(self, owner):
        """Return the first account with this owner or None."""
        for acc in self.accounts:
            if acc.owner == owner:
                return acc
        return None

    def create_account(self, owner):
        if self.find_account(owner):
            raise ValueError("Account already exists")
            
        acc = ManagedAccount(owner)
        self.accounts.append(acc)
        return acc

    def list_accounts(self):
        for acc in sorted(self.accounts):
            print(acc)
            
    def save_to_file(self):
        with open("accounts.jsonl", "w") as f:
            for acc in self.accounts:
                f.write(f"{acc.to_json()}\n")
                
    def load_from_file(self):
        with open("accounts.jsonl", "r") as f:
            for line in f.readlines():
                acc = ManagedAccount.from_json(line)
                self.accounts.append(acc)
    

def get_owner():
    return input("Please specify account owner: ")
    
account_mgr = AccountManager()

# acc_a = account_mgr.create_account("a")
# acc_b = account_mgr.create_account("b")

# acc_a.deposit(1000)

# print(acc_a.__dict__)
# print(ManagedAccount.__mro__)

while True:
    print("\nBankAccount manager")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. List accounts")
    print("5. Save to file")
    print("6. Load from file")
    print("7. Quit")
    choice = input("Choose an option (1-7): ")
    try:
        if choice == "7":
            print("Goodbye!")
            break
        elif choice == "1":
            owner = get_owner()
            account_mgr.create_account(owner)
        elif choice == "2":
            owner = get_owner()
            acc = account_mgr.find_account(owner)
            if not acc:
                raise ValueError(f"No account with owner {owner} exists") 
            
            amount_txt = input("Please specify amount to deposit")
            try:
                amount = int(amount_txt)
            except ValueError as e:
                raise ValueError("Deposit amount must be an integer") from e
            
            acc.deposit(amount)
            
        elif choice == "3":
            owner = get_owner()
            acc = account_mgr.find_account(owner)
            if not acc:
                raise ValueError(f"No account with owner {owner} exists") 
            
            amount_txt = input("Please specify amount to withdraw")
            try:
                amount = int(amount_txt)
            except ValueError as e:
                raise ValueError("Withdraw amount must be an integer") from e
            
            acc.withdraw(amount)
            
        elif choice == "4":
            account_mgr.list_accounts()
        elif choice == "5":
            account_mgr.save_to_file()
        elif choice == "6":
            account_mgr.load_from_file()
        else:
            print("Invalid choice.")
    
    except:
        print(traceback.format_exc())


