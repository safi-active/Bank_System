class Bank_Account:

    bank_name = "Mini Bank System"
    next_id= 1
    def save_to_file(self):
        with open("accounts.txt", "a") as file:
            file.write(f"{self.account_id},{self.name},{self.age},{self.phone_number},{self.balance}\n")
            print("Account details saved to accounts.txt")

    def __init__(self, name, age, phone_number):
        self.name = name
        self.age = age
        self.phone_number = phone_number
        self.__balance = 0
        self.__account_id= Bank_Account.next_id
        Bank_Account.next_id += 1

    @staticmethod
    def create_account():
        name = input("Enter your name: ")
        age = input("Enter your age: ")
        phone_number = input("Enter your phone number: ")
        return Bank_Account(name, age, phone_number)
    @property
    def account_id(self):
        return self.__account_id

    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self, value):
        if value < 0:
            print("Balance cannot be negative.")
        else:
            self.__balance = value
   
    def deposit(self):
        while True:
            user_input = input("Enter amount to deposit: ")
            try:
                amount = float(user_input)
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
                break
            except ValueError:
                print("Invalid input. Enter a number.")

        self.__balance += amount
        print("Deposit successful! New balance:", self.balance)

    def withdraw(self):
        while True:
            user_input = input("Enter amount to withdraw: ")
            try:
                amount = float(user_input)
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
                break
            except ValueError:
                print("Invalid input. Enter a number.")

        if amount > self.__balance:
            print("Insufficient funds! Current balance:", self.balance)
        else:
            self.balance -= amount
            print("Withdrawal successful! New balance:", self.balance)


    def check_balance(self):
        print("Current balance:", self.balance)



# ---- Main Program ----

my_account = None

while True:
    print("\n--- Mini Bank System ---")
    print("0. Create Account")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "0":
        if my_account is None:
            my_account = Bank_Account.create_account()
            my_account.save_to_file()
            print(f"Account created successfully! Welcome, {my_account.name}!")
        else:
            print("Account already exists!")

    elif choice == "1":
        if my_account is None:
            print("Please create an account first.")
        else:
            my_account.deposit()
            my_account.save_to_file()

    elif choice == "2":
        if my_account is None:
            print("Please create an account first.")
        else:
            my_account.withdraw()
            my_account.save_to_file()

    elif choice == "3":
        if my_account is None:
            print("Please create an account first.")
        else:
            my_account.check_balance()

    elif choice == "4":
        print("Thank you for using Mini Bank System!")
        break

    else:
        print("Invalid choice! Please select a valid option.")