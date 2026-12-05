#___Abstraction ecmple___
# Abstraction means hiding unnecessary implementation details and exposing only the required functionality.

# 1.ATM Machine
# When you withdraw money from an ATM, you only interact with options like checking balance and withdrawing cash. You don't see the internal banking process.

from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass


class MyBankATM(ATM):

    def withdraw(self, amount):
        print("Withdrawn:", amount)
        print("Transaction completed")


atm = MyBankATM()
atm.withdraw(2000)

# 2. Online Shopping System
# A user only needs to call pay(). The internal payment process can differ for UPI and Card payments.

from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print("Paid through UPI:", amount)


class Card(Payment):

    def pay(self, amount):
        print("Paid through Card:", amount)


p1 = UPI()
p2 = Card()

p1.pay(500)
p2.pay(1000)

# 3. Data Analytics – Report Generation
# A Data Analyst can use a common report interface without worrying about how each report is generated internally.

from abc import ABC, abstractmethod

class Report(ABC):

    @abstractmethod
    def generate(self):
        pass


class SalesReport(Report):

    def generate(self):
        print("Generating Sales Report")


class CustomerReport(Report):

    def generate(self):
        print("Generating Customer Report")


r1 = SalesReport()
r2 = CustomerReport()

r1.generate()
r2.generate()

# 4. Machine Learning Model Example
# Different ML models can share common functionality such as training and prediction interfaces.

from abc import ABC, abstractmethod

class MLModel(ABC):

    @abstractmethod
    def train(self, data):
        pass

    @abstractmethod
    def predict(self, value):
        pass


class LinearRegression(MLModel):

    def train(self, data):
        print("Training Linear Regression Model")

    def predict(self, value):
        return value * 2


model = LinearRegression()

model.train([10, 20, 30])
print(model.predict(5))