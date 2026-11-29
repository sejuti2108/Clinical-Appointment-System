class PaymentStrategy:
    def pay(self, amount):
        raise NotImplementedError


class CashPayment(PaymentStrategy):
    def pay(self, amount):
        return True


class CardPayment(PaymentStrategy):
    def __init__(self, gateway):
        self.gateway = gateway

    def pay(self, amount):
        return self.gateway.charge("card", amount)


class MobileBankingPayment(PaymentStrategy):
    def __init__(self, gateway):
        self.gateway = gateway

    def pay(self, amount):
        return self.gateway.charge("mobile", amount)