from abc import ABC, abstractmethod
import time
from time import sleep

class Customer:
    def __init__(self, customer_id, name, contact):
        self.customer_id = customer_id
        self.name = name
        self.contact = contact

    def display(self):
        time.sleep(5)
        print(f"ID: {self.customer_id}, Name: {self.name}, Contact: {self.contact}")


class GoldItem:
    def __init__(self, weight_in_grams, purity):
        self.weight = weight_in_grams
        self.purity = purity  

    def calculate_value(self, rate_per_gram):
        return self.weight * rate_per_gram * (self.purity / 24)


class Loan(ABC):
    def __init__(self, customer, gold_item, rate_per_gram, loan_term_months):
        self.customer = customer
        self.gold_item = gold_item
        self.loan_term = loan_term_months
        self.loan_amount = gold_item.calculate_value(rate_per_gram) * 0.75

    @abstractmethod
    def calculate_interest(self):
        pass

    def get_total_repayment(self):
        return self.loan_amount + self.calculate_interest()


class RegularLoan(Loan):
    def calculate_interest(self):
        return self.loan_amount * 0.10 * (self.loan_term / 12)


class PremiumLoan(Loan):
    def calculate_interest(self):
        return self.loan_amount * 0.08 * (self.loan_term / 12)




def main():
    customer = None
    gold = None
    loan = None
    rate_per_gram = 6000  

    while True:
        print("\n====== Gold Loan App ======")
        print("1. Add Customer")
        print("2. Enter Gold Details")
        print("3. Choose Loan Type and Calculate")
        print("4. Show Loan Details")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            cid = input("Enter Customer ID: ")
            name = input("Enter Name: ")
            contact = input("Enter Contact Number: ")
            customer = Customer(cid, name, contact)
            time.sleep(5)
            print("Customer added successfully.")

        elif choice == '2':
            if not customer:
                print("Please add a customer first.")
                continue
            weight = float(input("Enter gold weight (in grams): "))
            purity = int(input("Enter gold purity (22 or 24 karat): "))
            gold = GoldItem(weight, purity)
            time.sleep(5)
            print("Gold details added.")

        elif choice == '3':
            if not customer or not gold:
                print("Please add customer and gold details first.")
                continue
            term = int(input("Enter loan term (months): "))
            print("Select Loan Type:")
            print("1. Regular Loan (10% interest)")
            print("2. Premium Loan (8% interest)")
            ltype = input("Enter option: ")

            if ltype == '1':
                loan = RegularLoan(customer, gold, rate_per_gram, term)
            elif ltype == '2':
                loan = PremiumLoan(customer, gold, rate_per_gram, term)
            else:
                print("Invalid loan type.")
                continue
            time.sleep(5)
            print("Loan application successful.")

        elif choice == '4':
            if loan:
                print("\n----- Loan Details -----")
                customer.display()
                print(f"Loan Amount: ₹{loan.loan_amount:.2f}")
                print(f"Interest: ₹{loan.calculate_interest():.2f}")
                print(f"Total to Repay: ₹{loan.get_total_repayment():.2f}")
                break
            else:
                print("No loan data available.")

        elif choice == '5':
            print("Thank you for using Gold Loan App!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

