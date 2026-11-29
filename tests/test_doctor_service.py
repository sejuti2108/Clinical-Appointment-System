import pytest
from app.services.doctor_service import DoctorService
from app.repositories.doctor_repository import DoctorRepository


@pytest.fixture
def service():
    repo = DoctorRepository(":memory:")
    return DoctorService(repo)


def test_add_doctor_returns_doctor_with_id(service):
    doctor = service.add_doctor("Dr. Hasan", "Cardiology", "Mon,Wed")
    assert doctor.id is not None
    assert doctor.name == "Dr. Hasan"
    assert doctor.specialty == "Cardiology"
def test_doctor_requires_name_and_specialty(service):
    with pytest.raises(ValueError):
        service.add_doctor("", "Cardiology", "Mon,Wed")
    with pytest.raises(ValueError):
        service.add_doctor("Dr. Hasan", "", "Mon,Wed")
def test_doctor_name_cannot_be_only_spaces(service):
    with pytest.raises(ValueError):
        service.add_doctor("   ", "Cardiology", "Mon,Wed")
def test_doctor_requires_availability(service):
    with pytest.raises(ValueError):
        service.add_doctor("Dr. Hasan", "Cardiology", "")