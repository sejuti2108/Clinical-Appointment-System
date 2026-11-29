from flask import Flask, jsonify, request, render_template_string
from flasgger import Swagger

from app.repositories.patient_repository import PatientRepository
from app.repositories.appointment_repository import AppointmentRepository
from app.services.patient_service import PatientService
from app.services.appointment_service import AppointmentService

HOME_PAGE = """
<!doctype html>
<title>Clinic Appointment System</title>
<h1>Clinic Appointment System</h1>
<form id="book-form">
  <input id="patient_id" placeholder="Patient ID">
  <input id="doctor_id" placeholder="Doctor ID">
  <input id="slot" placeholder="2026-12-01 10:00">
  <button id="book-btn" type="button" onclick="book()">Book</button>
</form>
<p id="result"></p>
<script>
async function book() {
  const res = await fetch("/api/appointments", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      patient_id: Number(document.getElementById("patient_id").value),
      doctor_id: Number(document.getElementById("doctor_id").value),
      slot: document.getElementById("slot").value
    })
  });
  const data = await res.json();
  document.getElementById("result").innerText =
    res.ok ? "Booked! ID " + data.id : "Error: " + data.error;
}
</script>
"""


def create_app(db_path="clinic.db"):
    app = Flask(__name__)
    Swagger(app)

    patients = PatientService(PatientRepository(db_path))
    appointments = AppointmentService(AppointmentRepository(db_path))

    @app.get("/")
    def home():
        return render_template_string(HOME_PAGE)

    @app.post("/api/patients")
    def register_patient():
        """Register a new patient
        ---
        tags: [Patients]
        parameters:
          - in: body
            name: body
            required: true
            schema:
              type: object
              properties:
                name: {type: string}
                phone: {type: string}
        responses:
          201: {description: Patient created}
          400: {description: Invalid or duplicate patient}
        """
        data = request.get_json()
        try:
            p = patients.register(data.get("name"), data.get("phone"))
        except ValueError as e:
            return jsonify(error=str(e)), 400
        return jsonify(id=p.id, name=p.name, phone=p.phone), 201

    @app.post("/api/appointments")
    def book_appointment():
        """Book an appointment
        ---
        tags: [Appointments]
        parameters:
          - in: body
            name: body
            required: true
            schema:
              type: object
              properties:
                patient_id: {type: integer}
                doctor_id: {type: integer}
                slot: {type: string}
        responses:
          201: {description: Appointment booked}
          400: {description: Slot missing or already booked}
        """
        data = request.get_json()
        try:
            a = appointments.book(data.get("patient_id"), data.get("doctor_id"), data.get("slot"))
        except ValueError as e:
            return jsonify(error=str(e)), 400
        return jsonify(id=a.id, status=a.status), 201

    return app