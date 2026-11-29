from unittest.mock import Mock
import pytest
from app.patterns.notifier_factory import (
    NotifierFactory, EmailNotifier, SMSNotifier,
)
from app.services.notification_service import NotificationService


def test_factory_creates_email_notifier():
    assert isinstance(NotifierFactory.create("email"), EmailNotifier)


def test_factory_creates_sms_notifier():
    assert isinstance(NotifierFactory.create("sms"), SMSNotifier)


def test_factory_rejects_unknown_channel():
    with pytest.raises(ValueError):
        NotifierFactory.create("pigeon")


def test_confirmation_is_sent_through_notifier():
    notifier = Mock()
    service = NotificationService(notifier)
    service.send_confirmation("01711111111", "2026-12-01 10:00")
    notifier.send.assert_called_once()
    to, message = notifier.send.call_args[0]
    assert to == "01711111111"
    assert "2026-12-01 10:00" in message


def test_cancellation_is_sent_through_notifier():
    notifier = Mock()
    service = NotificationService(notifier)
    service.send_cancellation("01711111111", "2026-12-01 10:00")
    notifier.send.assert_called_once()
    assert "cancel" in notifier.send.call_args[0][1].lower()