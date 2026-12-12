# Data Dictionary

**Database:** `HospitalManagementDB`  
**Collection:** `HospitalAppointments`  
**Document grain:** One document per appointment  
**Scenario date:** 12 December 2026 (IST)

MongoDB creates an `_id` field automatically unless one is supplied. The following are the 18 user-defined attributes (including nested patient and doctor fields).

| Field | BSON / logical type | Required? | Description / permitted values |
|---|---|---:|---|
| `appointment_id` | String | Yes | Appointment identifier, e.g. APT0001. Unique in this dataset. |
| `patient.patient_id` | String | Yes | Patient identifier, unique in this one-day dataset. |
| `patient.name` | String | Yes | Fictional patient name. Names repeat in the original dataset; the patient ID is the identifier. |
| `patient.age` | Integer | Yes | Patient age in completed years. |
| `patient.city` | String | Yes | Patient's city. |
| `doctor.doctor_id` | String | Yes | Doctor identifier, reused for appointments assigned to the same doctor. |
| `doctor.name` | String | Yes | Fictional doctor's name. |
| `doctor.specialization` | String | Yes | General Medicine, Cardiology, Orthopaedics, Paediatrics, Dermatology, Gynaecology, or ENT. |
| `appointment_date` | Date | Yes | Scheduled appointment date and time. All records are dated 12 Dec 2026; observed local times are 09:00–17:59 IST. |
| `appointment_type` | String | Yes | `New` or `Follow-up`. |
| `appointment_status` | String | Yes | `Completed`, `Pending`, or `Cancelled`. |
| `consultation_fee` | Integer | Yes | Whole-number consultation fee in INR. |
| `booking_channel` | String | Yes | `Online`, `Phone`, or `Walk-in`. |
| `waiting_time_minutes` | Integer | Conditional | Waiting time in minutes; present for Completed appointments only. |
| `patient_rating` | Integer (1–5) | Optional | Patient experience rating, where 1 is lowest and 5 is highest. |
| `patient_feedback` | String | Optional | Short written patient feedback. |

## Design and data notes
- The dataset is synthetic; no real patient or doctor information is used.
- It contains 300 documents, 300 unique appointment IDs, 300 unique patient IDs, and 28 unique doctor IDs.
- Each patient has one appointment in this one-day scenario.
- Patient names are not unique: the original dataset contains 32 distinct names across 300 records. Use `patient.patient_id` for identification.
- Consultation fees are Integer values representing whole INR amounts.
- The observed appointment time range is 09:00–17:59 IST; 15 appointments are later than 17:30. The original data is retained without time correction.
- Optional fields may be absent; do not fill missing ratings or feedback with invented values.
- For Pending and Cancelled appointments, waiting time is omitted.
- `appointment_date` is represented in the JSON file using MongoDB Extended JSON date syntax and should be imported as a BSON Date.
- Pending represents an unresolved appointment status in the end-of-day extract; it does not automatically mean no-show.
