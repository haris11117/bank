# <= >
import random
import os

USERS_FILE = 'users.txt'
COMPANIES_FILE = 'companies.txt'
CARDS_FILE = 'cards.txt'

class BankAccount:
    def __init__ (self,accounttype,withdrawlimit,clienttype):
        self.accounttype = accounttype
        self.withdrawlimit = withdrawlimit
        self.clienttype=clienttype
        self.balance= 0
        self.transactions = []

    def withdraw(self,amount):
        if amount > self.withdrawlimit:
            print(f"the amount {amount} is greater than the withdrawlimit {self.withdrawlimit}")
        
        elif amount > self.balance:
            print(f"error insufficent balance {self.balance}")

        elif amount <= self.balance :
            self.balance = self.balance - amount
            self.transactions.append(f"Withdrew {amount}")
            print(f"withdrawal successful the current balance is {self.balance}")

    def deposit(self,amount):
        if amount <= 0:
            print("you must deposit something greater than 0")

        elif amount > 0:
            self.balance = self.balance + amount
            self.transactions.append(f"Deposited {amount}")
            print(f"deposit success, the new balance is :{self.balance}")

    def display(self):
        print(f"the account is{self.accounttype}")
        print(f"the clienttype is{self.clienttype}")
        print(f"the currrent balance is{self.balance}")
    
    def show_transactions(self):
        print("\nTransaction History:")
        if not self.transactions:
            print("No transactions yet.")
        for t in self.transactions:
            print("-", t)


class BronzeAccount(BankAccount):
    def __init__ (self,clienttype):
         super().__init__("Bronze", 100000, clienttype)

class GoldAccount(BankAccount):
    def __init__ (self,clienttype):
         super().__init__("Gold", 500000, clienttype)

class BusinessAccount(BankAccount):
    def __init__ (self,clienttype):
         super().__init__("Business", 500000, clienttype)


class userclient:
    def __init__ (self,fullname,address,phone,cnic,loginID,password,limitestimate):
        self.fullname = fullname
        self.address = address
        self.phone = phone
        self.cnic = cnic
        self.loginID = loginID
        self.password = password
        self.limitestimate = limitestimate
        self.cards =[]
        self.fraudulent = False
        self.account = self.assignaaccount()

    def assignaaccount(self):
        if self.limitestimate <= 100000:
            return BronzeAccount('user')
        elif self.limitestimate <= 500000:
            return GoldAccount('user')
        else:
            return GoldAccount('user')
        
    def create_card(self):
        card_number = ''.join([str(random.randint(0, 9)) for _ in range(16)])
        pin = input("Set a 4-digit PIN for your card: ")
        self.cards.append((card_number, pin))
        print(f"Card created. Card Number: {card_number}")
        print(f"Card created. Card Number: {self.cards}")

    def transfer(self, recipient_loginID, amount, all_users):
        if self.account.balance < amount:
            print("Insufficient balance.")
            return

        for user in all_users:
            if user.loginID == recipient_loginID:
                self.account.balance -= amount
                user.account.balance += amount
                self.account.transactions.append(f"Transferred {amount} to {recipient_loginID}")
                user.account.transactions.append(f"Received {amount} from {self.loginID}")
                print("Transfer successful.")
                return
        print("Recipient not found.")

    
    def user_menu(self):

        if self.fraudulent == True:
            print("your account has been freezed")
            exit()
            
        
        
        while True:
            print(f"\nWelcome {self.fullname}!")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. View Balance")
            print("4. View Transactions")
            print("5. Transfer Money")
            print("6. Exit")
            choice = input("Choose an option: ")

            if choice == '1':
                amount = float(input("Enter amount to deposit: "))
                self.account.deposit(amount)
            elif choice == '2':
                
                    amount = float(input("Enter amount to withdraw: "))
                    self.account.withdraw(amount)
            elif choice == '3':
                self.account.display()
            elif choice == '4':
                self.account.show_transactions()
            elif choice == '5':
                recipient = input("Enter recipient Login ID: ")
                amount = float(input("Enter amount to transfer: "))
                self.transfer(recipient, amount, user_clients)
            elif choice == '6':
                break
            else:
                print("Invalid option.")

    
                
    def save_to_file(self):
        with open(USERS_FILE, 'a') as f:
            f.write(f"{self.loginID},{self.fullname},{self.address},{self.cnic},{self.loginID},{self.password},{self.account.balance}\n")


    


class CompanyClient:
    def __init__(self, name, address, tax_number, loginID, password, estimated_limit):
        self.name = name
        self.address = address
        self.tax_number = tax_number
        self.loginID = loginID
        self.password = password
        self.estimated_limit = estimated_limit
        self.employees = []  
        self.account = self.assignaaccount()
        self.loan_requested = False
        self.loan_amount = 0
        self.loan_approved = False

    def assignaaccount(self):
        if self.estimated_limit <= 100000:
            return BronzeAccount('company')
        elif self.estimated_limit <= 500000:
            return GoldAccount('company')
        else:
            return BusinessAccount('company')

    def add_employee(self, user_loginID):
        self.employees.append(user_loginID)

    def request_loan(self):
        if self.loan_requested and not self.loan_approved:
            print("You have already requested a loan. Awaiting approval.")
            return
        try:
            amount = float(input("Enter loan amount to request: "))
            if amount <= 0:
                print("Amount must be positive.")
                return
            self.loan_requested = True
            self.loan_amount = amount
            print(f"Loan of {amount} requested successfully. Awaiting admin approval.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    def company_menu(self):
        while True:
            print(f"\nWelcome Company: {self.name}")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. View Balance")
            print("4. request loan")
            print("5. exit")
            choice = input("Choose an option: ")

            if choice == '1':
                amount = float(input("Enter deposit amount: "))
                self.account.deposit(amount)
            elif choice == '2':
                amount = float(input("Enter withdrawal amount: "))
                self.account.withdraw(amount)
            elif choice == '3':
                self.account.display()
            elif choice == '4':
                self.request_loan()
            elif choice == '5':
                break
            else:
                print("Invalid choice.")

    def save_to_file(self):
        with open(COMPANIES_FILE, 'a') as f:
            f.write(f"{self.loginID},{self.name},{self.address},{self.tax_number},{self.loginID},{self.password},{self.account.balance}\n")


class BankingEmployee:
    def __init__(self, loginID, password):
        self.loginID = loginID
        self.password = password

    def admin_menu(self, user_clients, company_clients):
        while True:
            print("\nBanking Employee Menu:")
            print("1. View All User Clients")
            print("2. View All Company Clients")
            print("3. Freeze User Account")
            print("4. loans")
            print("5. exit")
            choice = input("Choose option: ")

            if choice == '1':
                for u in user_clients:
                    print(f"{u.loginID} - {u.fullname} - Balance: {u.account.balance}")
            elif choice == '2':
                for c in company_clients:
                    print(f"{c.loginID} - {c.name} - Balance: {c.account.balance}")
            elif choice == '3':
                uid = input("Enter User ID to freeze: ")
                for u in user_clients:
                    if u.loginID == uid:
                        u.fraudulent = True
                        print("Account marked as fraudulent.")
            elif choice == '4':
                found = False
                for company in company_clients:
                    if company.loan_requested and not company.loan_approved:
                        found = True
                        print(f"\nCompany: {company.name}")
                        print(f"Requested Loan Amount: {company.loan_amount}")
                        approve = input("Approve loan? (y/n): ").lower()
                        if approve == 'y':
                            company.account.balance += company.loan_amount
                            company.loan_approved = True
                            print("Loan approved and amount credited.")
                        else:
                            company.loan_requested = False
                            company.loan_amount = 0
                            print("Loan request declined.")
                if not found:
                    print("No pending loan requests.")
            elif choice == '5':
                break
            else:
                print("Invalid choice.")

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def is_valid_cnic(cnic):
    return cnic.isdigit() and len(cnic) == 13

def is_valid_taxnum(taxnum):
    return taxnum.isdigit() and len(taxnum) == 7

def is_valid_password(password):
    return len(password) >= 6

user_clients = []
company_clients = []
admin = BankingEmployee("admin", "admin123")

def main_menu():
    while True:
        print("\n===== ABC BANK SYSTEM =====")
        print("1. Register User Client")
        print("2. Register Company Client")
        print("3. Login as User Client")
        print("4. Login as Company Client")
        print("5. Login as Bank Employee")
        print("6. Exit")

        choice = input("Select option: ")

        if choice == '1':
            fullname = input("Full Name: ")
            address = input("Address: ")
            while True:
                phone = input("Phone (10 digits): ")
                if is_valid_phone(phone):
                    break
                print("Invalid phone number. Must be exactly 10 digits.")
            while True:
                cnic = input("CNIC (13 digits, no dashes): ")
                if is_valid_cnic(cnic):
                    break
                print("Invalid CNIC. Must be exactly 13 digits.")
            loginID = input("Login ID: ")
            while True:
                password = input("Password (min 6 characters): ")
                if is_valid_password(password):
                    break
                print("Password must be at least 6 characters.")
            while True:
                try:
                    est_limit = int(input("Estimated Daily Withdrawal Limit: "))
                    if est_limit > 0:
                        break
                    else:
                        print("Limit must be positive.")
                except ValueError:
                    print("Please enter a valid number.")
                    
            user = userclient(fullname, address, phone, cnic, loginID, password, est_limit)
            
            user.save_to_file()
            user.create_card()
            user_clients.append(user)
            print("User registered successfully!")
            

        elif choice == '2':
            cname = input("Company Name: ")
            caddr = input("Company Address: ")
            taxnum = input("Tax Number: ")
            loginID = input("Login ID: ")
            password = input("Password: ")
            est_limit = int(input("Estimated Daily Withdrawal Limit: "))
            company = CompanyClient(cname, caddr, taxnum, loginID, password, est_limit)
            company_clients.append(company)
            print("Company registered successfully!")

        elif choice == '3':
            uid = input("Login ID: ")
            pwd = input("Password: ")
            for user in user_clients:
                if user.loginID == uid and user.password == pwd:
                    user.user_menu()
                    break
            else:
                print("Invalid credentials.")

        elif choice == '4':
            cid = input("Company ID: ")
            pwd = input("Password: ")
            for comp in company_clients:
                if comp.loginID == cid and comp.password == pwd:
                    comp.company_menu()
                    break
            else:
                print("Invalid credentials.")

        elif choice == '5':
            aid = input("Admin ID: ")
            pwd = input("Admin Password: ")
            if aid == admin.loginID and pwd == admin.password:
                admin.admin_menu(user_clients, company_clients)
            else:
                print("Invalid admin credentials.")

        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid input.")



if __name__ == "__main__":
    main_menu()




        
