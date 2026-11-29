import pytest
from app.services.appointment_service import AppointmentService
from app.repositories.appointment_repository import AppointmentRepository


@pytest.fixture
def service():
    repo = AppointmentRepository(":memory:")
    return AppointmentService(repo)


def test_book_appointment_returns_appointment_with_id(service):
    appt = service.book(patient_id=1, doctor_id=1, slot="2026-12-01 10:00")
    assert appt.id is not None
    assert appt.status == "booked"


def test_double_booking_same_doctor_and_slot_is_rejected(service):
    service.book(1, 1, "2026-12-01 10:00")
    with pytest.raises(ValueError):
        service.book(2, 1, "2026-12-01 10:00")


def test_same_slot_with_different_doctor_is_allowed(service):
    service.book(1, 1, "2026-12-01 10:00")
    appt = service.book(2, 2, "2026-12-01 10:00")
    assert appt.id is not None


def test_cancel_frees_the_slot(service):
    appt = service.book(1, 1, "2026-12-01 10:00")
    service.cancel(appt.id)
    again = service.book(2, 1, "2026-12-01 10:00")
    assert again.status == "booked"


def test_book_requires_slot(service):
    with pytest.raises(ValueError):
        service.book(1, 1, "")