# Data Dictionary

**Database:** `HospitalManagementDB`  
**Collection:** `HospitalAppointments`  
**Document grain:** One document per appointment  
**Scenario date:** 12 December 2026 (IST)

MongoDB also creates an `_id` field automatically unless one is supplied. The following are the 16 user-defined attributes.

| Field | BSON / logical type | Required? | Description / permitted values |
|---|---|---:|---|
| `appointment_id` | String | Yes | Unique appointment identifier, e.g. APT0001. |
| `appointment_date` | Date | Yes | Scheduled date and time of appointment. Scenario date is 12 Dec 2026; scheduled times are intended to fall between 09:00 and 17:30 IST. |
| `appointment_type` | String | Yes | `New` or `Follow-up`. |
| `appointment_status` | String | Yes | `Completed`, `Pending`, or `Cancelled`. |
| `patient.patient_id` | String | Yes | Unique fictional patient identifier. |
| `patient.name` | String | Yes | Fictional patient's full name. |
| `patient.age` | Integer | Yes | Patient age in completed years. |
| `patient.city` | String | Yes | Patient's city. |
| `doctor.doctor_id` | String | Yes | Doctor identifier, reused for appointments assigned to the same doctor. |
| `doctor.name` | String | Yes | Fictional doctor's name. |
| `doctor.specialization` | String | Yes | One of General Medicine, Cardiology, Orthopaedics, Paediatrics, Dermatology, Gynaecology, or ENT. |
| `consultation_fee` | Integer | Yes | Whole-number consultation fee in INR. |
| `booking_channel` | String | Yes | `Online`, `Phone`, or `Walk-in`. |
| `waiting_time_minutes` | Integer | Conditional | Waiting time in minutes; recorded for completed appointments only. |
| `patient_rating` | Integer (1–5) | Optional | Patient experience rating, where 1 is lowest and 5 is highest. |
| `patient_feedback` | String | Optional | Short written patient feedback. |

## Design rules
- The dataset is synthetic; no real patient or doctor information is used.
- The intended dataset has 300 documents, 300 unique patient IDs, and 28 unique doctor IDs.
- Each patient has exactly one appointment in this one-day scenario.
- Consultation fee is an Integer, not Decimal, because the approved dataset uses whole INR amounts.
- Optional fields may be absent; they should not be filled with invented values.
- For non-completed appointments, waiting time is omitted. Ratings and feedback are also optional.
- `appointment_date` is a BSON Date, not a plain text string, after JSON import.
