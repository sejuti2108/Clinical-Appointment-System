import pytest
from app.services.patient_service import PatientService
from app.repositories.patient_repository import PatientRepository


@pytest.fixture
def service():
    repo = PatientRepository(":memory:")
    return PatientService(repo)


def test_register_patient_returns_patient_with_id(service):
    patient = service.register("Rina Akter", "01711111111")
    assert patient.id is not None
    assert patient.name == "Rina Akter"
    assert patient.phone == "01711111111"


def test_register_requires_name_and_phone(service):
    with pytest.raises(ValueError):
        service.register("", "01711111111")
    with pytest.raises(ValueError):
        service.register("Rina", "")


def test_duplicate_phone_is_rejected(service):
    service.register("Rina Akter", "01711111111")
    with pytest.raises(ValueError):
        service.register("Someone Else", "01711111111")