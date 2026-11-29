from unittest.mock import Mock
import pytest
from app.patterns.payment_strategy import CashPayment, CardPayment, MobileBankingPayment
from app.services.billing_service import BillingService
from app.repositories.billing_repository import BillingRepository


@pytest.fixture
def gateway():
    g = Mock()
    g.charge.return_value = True
    return g


@pytest.fixture
def service(gateway):
    strategies = {
        "cash": CashPayment(),
        "card": CardPayment(gateway),
        "mobile": MobileBankingPayment(gateway),
    }
    return BillingService(BillingRepository(":memory:"), strategies)


def test_generate_bill_is_unpaid(service):
    bill = service.generate_bill(appointment_id=1, amount=500)
    assert bill.id is not None
    assert bill.status == "unpaid"


def test_bill_amount_must_be_positive(service):
    with pytest.raises(ValueError):
        service.generate_bill(1, 0)


def test_pay_by_cash_marks_bill_paid(service):
    bill = service.generate_bill(1, 500)
    paid = service.pay(bill.id, "cash")
    assert paid.status == "paid"
    assert paid.method == "cash"


def test_pay_by_card_calls_gateway_once(service, gateway):
    bill = service.generate_bill(1, 500)
    service.pay(bill.id, "card")
    gateway.charge.assert_called_once_with("card", 500)


def test_declined_card_keeps_bill_unpaid(service, gateway):
    gateway.charge.return_value = False
    bill = service.generate_bill(1, 500)
    with pytest.raises(ValueError):
        service.pay(bill.id, "card")
    assert service.repository.get(bill.id).status == "unpaid"


def test_unknown_payment_method_is_rejected(service):
    bill = service.generate_bill(1, 500)
    with pytest.raises(ValueError):
        service.pay(bill.id, "bitcoin")


def test_cannot_pay_twice(service):
    bill = service.generate_bill(1, 500)
    service.pay(bill.id, "cash")
    with pytest.raises(ValueError):
        service.pay(bill.id, "cash")