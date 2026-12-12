# Sample Documents

These are illustrative sample records in MongoDB Extended JSON style. They show the intended document structure and conditional fields. They are examples, **not** a substitute for the complete 300-document dataset.

## 1. Completed appointment
```json
{
  "appointment_id": "APT0001",
  "appointment_date": { "$date": "2026-12-12T04:30:00.000Z" },
  "appointment_type": "New",
  "appointment_status": "Completed",
  "patient": {
    "patient_id": "PAT0001",
    "name": "Aarav Mehta",
    "age": 34,
    "city": "Delhi"
  },
  "doctor": {
    "doctor_id": "DOC-GM-01",
    "name": "Dr. Rohan Sharma",
    "specialization": "General Medicine"
  },
  "consultation_fee": 700,
  "booking_channel": "Online",
  "waiting_time_minutes": 25,
  "patient_rating": 5,
  "patient_feedback": "The consultation was clear and helpful."
}
```

## 2. Pending appointment
```json
{
  "appointment_id": "APT0002",
  "appointment_date": { "$date": "2026-12-12T05:00:00.000Z" },
  "appointment_type": "Follow-up",
  "appointment_status": "Pending",
  "patient": {
    "patient_id": "PAT0002",
    "name": "Ishita Kapoor",
    "age": 27,
    "city": "Gurugram"
  },
  "doctor": {
    "doctor_id": "DOC-CD-01",
    "name": "Dr. Neha Verma",
    "specialization": "Cardiology"
  },
  "consultation_fee": 900,
  "booking_channel": "Phone"
}
```

## 3. Cancelled appointment
```json
{
  "appointment_id": "APT0003",
  "appointment_date": { "$date": "2026-12-12T06:15:00.000Z" },
  "appointment_type": "New",
  "appointment_status": "Cancelled",
  "patient": {
    "patient_id": "PAT0003",
    "name": "Kabir Malhotra",
    "age": 41,
    "city": "Delhi"
  },
  "doctor": {
    "doctor_id": "DOC-OR-01",
    "name": "Dr. Arjun Bhatia",
    "specialization": "Orthopaedics"
  },
  "consultation_fee": 800,
  "booking_channel": "Walk-in"
}
```

## Notes
- MongoDB stores `appointment_date` as a BSON Date. The UTC timestamps above correspond to the intended IST appointment times.
- `waiting_time_minutes` applies to completed appointments only.
- `patient_rating` and `patient_feedback` are optional and appear only when feedback is recorded.
- Pending means the appointment remains unresolved in the end-of-day operational extract. It does **not** automatically mean the patient was a no-show.
