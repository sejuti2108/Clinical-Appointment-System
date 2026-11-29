from app.models.appointment import Appointment


class AppointmentService:
    def __init__(self, repository):
        self.repository = repository

    def book(self, patient_id, doctor_id, slot):
        if not slot or not slot.strip():
            raise ValueError("Slot is required")
        if self.repository.is_slot_taken(doctor_id, slot):
            raise ValueError("Slot already booked")
        return self.repository.add(
            Appointment(patient_id=patient_id, doctor_id=doctor_id, slot=slot)
        )

    def cancel(self, appt_id):
        appt = self.repository.get(appt_id)
        if appt is None:
            raise ValueError("Appointment not found")
        self.repository.update_status(appt_id, "cancelled")