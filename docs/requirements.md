# Clinic Appointment System: Requirements

## 1. Introduction
(2-3 lines: what the system does and who uses it)

## 2. Actors
Receptionist, Doctor, Admin

## 3. Functional Requirements
| ID  | Module       | Requirement |
|-----|--------------|-------------|
| FR1 | Patient      | Register, edit and search patients |
| FR2 | Doctor       | Add doctors with specialty and availability |
| FR3 | Appointment  | Book, reschedule, cancel appointments |
| FR4 | Appointment  | Prevent double-booking of a time slot |
| FR5 | Billing      | Generate a bill for an appointment |
| FR6 | Billing      | Accept cash, card or mobile banking payment |
| FR7 | Notification | Send confirmation/cancellation by email or SMS |

## 4. Non-Functional Requirements
- Performance: pages load within 2 seconds
- Persistence: data stored in SQLite
- Extensibility: new payment method or notifier added without changing existing code
- Testability: at least 80% coverage on the service layer
- Usability: booking in 3 clicks or fewer
- Maintainability: layered architecture

## 5. User Stories
(write 7-8 here)

## 6. Use Case: Book Appointment
Actor / Precondition / Main flow / Alternate flow / Postcondition

## 7. Process Model
Agile (Scrum-lite). Justification (4-5 lines) + rejected alternative: Waterfall.
Sprint table.