#____Inheritance example______

# 1.Employee Managemnet Sytem 
# A company has diffrent types of employess. All employees share common information,butmanagers have additional responsibilities.
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("name:", self.name)
        print("salary:", self.salary)

class Manager(Employee):

    def manage_team(self):
        print(self.name, "manages the team")

manager = Manager("jayesh", 50000)

manager.display()
manager.manage_team()

# 2. Banking System
# A bank has different types of accounts,such as Savings accoundt and current account.

class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def check_balance(self):
        print("Balance:", self.balance)


class SavingsAccount(BankAccount):

    def calculate_interest(self):
        interest = self.balance * 0.05
        print("Interest:", interest)


account = SavingsAccount(10000)

account.check_balance()
account.calculate_interest()

# 3. Data Analytics Project
# Suppose a company analyzes sales and customer data. Both datasets need common reporting functionality.
 
class DataReport:

    def show_report(self):
        print("Generating Data Report")


class SalesReport(DataReport):

    def total_sales(self, sales):
        print("Total Sales:", sum(sales))


class CustomerReport(DataReport):

    def total_customers(self, customers):
        print("Total Customers:", len(customers))


sales = SalesReport()
sales.show_report()
sales.total_sales([1000, 2000, 3000])

customers = CustomerReport()
customers.show_report()
customers.total_customers(["Amit", "Riya", "Jay"])

# 4. Machine Learning Model Example
# Different ML models can share common functionality such as training and prediction interfaces.
 
class MLModel:

    def train(self):
        print("Training model...")


class LinearRegressionModel(MLModel):

    def predict(self, value):
        return value * 2


model = LinearRegressionModel()

model.train()
print(model.predict(10)) 
