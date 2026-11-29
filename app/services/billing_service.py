from app.models.bill import Bill


class BillingService:
    def __init__(self, repository, strategies):
        self.repository = repository
        self.strategies = strategies

    def generate_bill(self, appointment_id, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return self.repository.add(Bill(appointment_id=appointment_id, amount=amount))

    def pay(self, bill_id, method):
        strategy = self.strategies.get(method)
        if strategy is None:
            raise ValueError("Unknown payment method")
        bill = self.repository.get(bill_id)
        if bill is None:
            raise ValueError("Bill not found")
        if bill.status == "paid":
            raise ValueError("Bill already paid")
        if not strategy.pay(bill.amount):
            raise ValueError("Payment failed")
        self.repository.mark_paid(bill_id, method)
        return self.repository.get(bill_id)