# Sample Documents

The following are three actual documents from the final original `dataset/hospital_appointments.json` file. They show the embedded patient and doctor subdocuments and the optional fields used for completed appointments.

## 1. Completed appointment

```json
{
  "appointment_id": "APT0002",
  "patient": {
    "patient_id": "P0002",
    "name": "Neha Das",
    "age": 48,
    "city": "Sonipat"
  },
  "doctor": {
    "doctor_id": "D203",
    "name": "Dr. Kabir Sharma",
    "specialization": "General Medicine"
  },
  "appointment_date": {
    "$date": "2026-12-12T03:47:00Z"
  },
  "appointment_type": "New",
  "appointment_status": "Completed",
  "consultation_fee": 500,
  "booking_channel": "Phone",
  "waiting_time_minutes": 61,
  "patient_rating": 4,
  "patient_feedback": "A good and helpful consultation."
}
```

## 2. Pending appointment

```json
{
  "appointment_id": "APT0020",
  "patient": {
    "patient_id": "P0020",
    "name": "Kavya Agarwal",
    "age": 28,
    "city": "Gurugram"
  },
  "doctor": {
    "doctor_id": "D201",
    "name": "Dr. Aarav Mehta",
    "specialization": "General Medicine"
  },
  "appointment_date": {
    "$date": "2026-12-12T08:53:00Z"
  },
  "appointment_type": "New",
  "appointment_status": "Pending",
  "consultation_fee": 500,
  "booking_channel": "Phone"
}
```

## 3. Cancelled appointment

```json
{
  "appointment_id": "APT0001",
  "patient": {
    "patient_id": "P0001",
    "name": "Avni Sethi",
    "age": 24,
    "city": "Sonipat"
  },
  "doctor": {
    "doctor_id": "D203",
    "name": "Dr. Kabir Sharma",
    "specialization": "General Medicine"
  },
  "appointment_date": {
    "$date": "2026-12-12T03:30:00Z"
  },
  "appointment_type": "New",
  "appointment_status": "Cancelled",
  "consultation_fee": 500,
  "booking_channel": "Online"
}
```

## Notes
- These records are copied from the final dataset; the complete dataset contains 300 documents.
- `appointment_date` uses MongoDB Extended JSON date syntax. The UTC timestamps correspond to the intended local IST appointment times.
- `waiting_time_minutes` is present for Completed appointments only.
- `patient_rating` and `patient_feedback` are optional and appear only when feedback is recorded.
- Pending means the appointment remains unresolved in the end-of-day operational extract. It does **not** automatically mean the patient was a no-show.
