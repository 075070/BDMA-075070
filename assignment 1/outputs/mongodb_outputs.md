# Dataset Profile and MongoDB Query Outputs

## A. Verified JSON dataset profile
The following values were checked directly against `dataset/hospital_appointments.json`. They are file-validation results, not MongoDB Compass execution results.

### 1. Total records and identifiers
| Metric | Verified result |
|---|---:|
| Documents | 300 |
| Unique appointment IDs | 300 |
| Unique patient IDs | 300 |
| Unique doctor IDs | 28 |
| Distinct patient names | 32 |

### 2. Appointment status
| Status | Count |
|---|---:|
| Completed | 240 |
| Pending | 30 |
| Cancelled | 30 |
| **Total** | **300** |

### 3. Department-wise appointments
| Department | Count |
|---|---:|
| General Medicine | 65 |
| Cardiology | 40 |
| Orthopaedics | 45 |
| Paediatrics | 40 |
| Dermatology | 35 |
| Gynaecology | 40 |
| ENT | 35 |
| **Total** | **300** |

### 4. Booking channel
| Channel | Count |
|---|---:|
| Online | 155 |
| Phone | 84 |
| Walk-in | 61 |
| **Total** | **300** |

### 5. Appointment type
| Type | Count |
|---|---:|
| New | 199 |
| Follow-up | 101 |
| **Total** | **300** |

### 6. Waiting time and patient experience
- Completed appointments with waiting time: 240.
- Average waiting time for completed appointments: 33.8125 minutes.
- Patient ratings recorded: 190 (rating values range from 1 to 5).
- Written feedback entries: 146.
- Waiting time is absent for all Pending and Cancelled records.

### 7. Known profile limitations
- Only 32 distinct patient names appear across 300 records.
- 15 scheduled appointments are later than 17:30 IST; the observed range is 09:00–17:59 IST.
- Consultation fees are fixed by department in the original dataset, so within-department fee variation is limited.

## B. Results for the 10 selected MongoDB queries

### Execution note
The available environment does not have MongoDB Server or `mongosh`, so a live MongoDB Compass/Mongosh session could not be launched. To complete the requested checks without inventing a database execution, the **same filters, grouping, sorting, and calculations from the 10 selected commands** were run against the exact 300-document JSON file in this repository. These are dataset-derived query-equivalent results, not screenshots or captured output from MongoDB Compass. The dataset uses MongoDB Extended JSON dates (`$date`).

### 1. Total document count
**Command:** `countDocuments({})`

```text
300
```

### 2. Appointment status distribution
**Command:** Group by `appointment_status`, count documents, sort by status.

| Appointment status | Total appointments |
| --- | --- |
| Cancelled | 30 |
| Completed | 240 |
| Pending | 30 |

### 3. Department-wise appointment count
**Command:** Group by `doctor.specialization`, count documents, sort by count descending.

| Department | Total appointments |
| --- | --- |
| General Medicine | 65 |
| Orthopaedics | 45 |
| Cardiology | 40 |
| Gynaecology | 40 |
| Paediatrics | 40 |
| Dermatology | 35 |
| ENT | 35 |

### 4. Average waiting time by department (Completed appointments only)
**Command:** Match `Completed`; group by department; calculate average waiting time and completed appointment count; sort by average descending.

| Department | Average waiting time (minutes) | Completed appointments |
| --- | --- | --- |
| Paediatrics | 37.03 | 33 |
| Cardiology | 36.42 | 33 |
| Gynaecology | 35.19 | 31 |
| ENT | 34.93 | 30 |
| General Medicine | 32.83 | 54 |
| Dermatology | 32.17 | 30 |
| Orthopaedics | 28.07 | 29 |

### 5. Booking channel usage
**Command:** Group by `booking_channel`, count documents, sort by count descending.

| Booking channel | Total bookings |
| --- | --- |
| Online | 155 |
| Phone | 84 |
| Walk-in | 61 |

### 6. Average consultation fee by department
**Command:** Group by department; calculate average, minimum and maximum consultation fee; sort by average descending. Amounts are in INR.

| Department | Average fee (₹) | Minimum fee (₹) | Maximum fee (₹) |
| --- | --- | --- | --- |
| Cardiology | 1000.00 | 1000 | 1000 |
| Gynaecology | 800.00 | 800 | 800 |
| Orthopaedics | 800.00 | 800 | 800 |
| Dermatology | 700.00 | 700 | 700 |
| ENT | 650.00 | 650 | 650 |
| Paediatrics | 600.00 | 600 | 600 |
| General Medicine | 500.00 | 500 | 500 |

### 7. Patient ratings by department
**Command:** Include documents with a non-null `patient_rating`; group by department; calculate average rating and number of ratings; sort by average descending.

| Department | Average patient rating | Ratings recorded |
| --- | --- | --- |
| Paediatrics | 4.08 | 26 |
| Dermatology | 3.96 | 23 |
| Orthopaedics | 3.95 | 21 |
| Gynaecology | 3.88 | 26 |
| Cardiology | 3.85 | 27 |
| ENT | 3.82 | 22 |
| General Medicine | 3.80 | 45 |

### 8. Completed appointments with waiting time over 45 minutes
**Command:** Match `Completed` and `waiting_time_minutes > 45`; sort by waiting time descending.

**Number of matching documents: 73.** Compact result listing (appointment ID, department, waiting time in minutes):

| Appointment ID | Department | Waiting time (minutes) |
| --- | --- | --- |
| APT0052 | General Medicine | 65 |
| APT0181 | ENT | 65 |
| APT0144 | Dermatology | 64 |
| APT0220 | Cardiology | 64 |
| APT0228 | Cardiology | 64 |
| APT0208 | Cardiology | 63 |
| APT0295 | Gynaecology | 63 |
| APT0041 | Orthopaedics | 62 |
| APT0054 | ENT | 62 |
| APT0114 | Gynaecology | 62 |
| APT0002 | General Medicine | 61 |
| APT0022 | Gynaecology | 61 |
| APT0039 | Cardiology | 61 |
| APT0040 | Paediatrics | 61 |
| APT0191 | Paediatrics | 61 |
| APT0212 | Gynaecology | 61 |
| APT0264 | ENT | 61 |
| APT0285 | Paediatrics | 61 |
| APT0115 | Orthopaedics | 60 |
| APT0231 | ENT | 60 |
| APT0047 | Paediatrics | 59 |
| APT0095 | Paediatrics | 59 |
| APT0106 | General Medicine | 59 |
| APT0234 | Cardiology | 59 |
| APT0009 | General Medicine | 58 |
| APT0062 | ENT | 58 |
| APT0259 | Dermatology | 58 |
| APT0016 | Paediatrics | 57 |
| APT0051 | Dermatology | 57 |
| APT0261 | Cardiology | 57 |
| APT0283 | Gynaecology | 57 |
| APT0163 | Dermatology | 56 |
| APT0256 | Paediatrics | 56 |
| APT0195 | Paediatrics | 55 |
| APT0210 | Gynaecology | 55 |
| APT0274 | Cardiology | 55 |
| APT0073 | Gynaecology | 54 |
| APT0092 | General Medicine | 54 |
| APT0111 | General Medicine | 54 |
| APT0165 | Paediatrics | 54 |
| APT0235 | Cardiology | 54 |
| APT0029 | Gynaecology | 53 |
| APT0209 | Paediatrics | 53 |
| APT0005 | Orthopaedics | 52 |
| APT0018 | Paediatrics | 52 |
| APT0145 | General Medicine | 52 |
| APT0146 | Paediatrics | 52 |
| APT0172 | Orthopaedics | 52 |
| APT0262 | General Medicine | 52 |
| APT0186 | Cardiology | 51 |
| APT0193 | Dermatology | 51 |
| APT0282 | Dermatology | 51 |
| APT0014 | Orthopaedics | 50 |
| APT0080 | General Medicine | 50 |
| APT0297 | General Medicine | 50 |
| APT0036 | ENT | 49 |
| APT0048 | General Medicine | 49 |
| APT0050 | Cardiology | 49 |
| APT0055 | General Medicine | 49 |
| APT0132 | Cardiology | 49 |
| APT0224 | General Medicine | 49 |
| APT0240 | Dermatology | 49 |
| APT0119 | Gynaecology | 48 |
| APT0223 | Dermatology | 48 |
| APT0254 | Cardiology | 48 |
| APT0017 | General Medicine | 47 |
| APT0056 | Gynaecology | 47 |
| APT0164 | General Medicine | 47 |
| APT0214 | Gynaecology | 47 |
| APT0063 | General Medicine | 46 |
| APT0124 | Orthopaedics | 46 |
| APT0161 | General Medicine | 46 |
| APT0166 | ENT | 46 |

### 9. Pending appointments
**Command:** Match `Pending`; sort by appointment date ascending.

**Number of matching documents: 30.** Compact result listing (appointment ID, appointment date as stored in Extended JSON, department):

| Appointment ID | Appointment date (UTC) | Department |
| --- | --- | --- |
| APT0288 | 2026-12-12T03:49:00Z | Orthopaedics |
| APT0066 | 2026-12-12T03:55:00Z | General Medicine |
| APT0067 | 2026-12-12T04:12:00Z | General Medicine |
| APT0037 | 2026-12-12T04:42:00Z | Cardiology |
| APT0069 | 2026-12-12T04:46:00Z | Paediatrics |
| APT0133 | 2026-12-12T04:54:00Z | ENT |
| APT0293 | 2026-12-12T05:14:00Z | General Medicine |
| APT0198 | 2026-12-12T05:19:00Z | Gynaecology |
| APT0135 | 2026-12-12T05:28:00Z | Orthopaedics |
| APT0072 | 2026-12-12T05:37:00Z | Gynaecology |
| APT0104 | 2026-12-12T05:41:00Z | Paediatrics |
| APT0296 | 2026-12-12T06:05:00Z | Cardiology |
| APT0075 | 2026-12-12T06:28:00Z | Dermatology |
| APT0077 | 2026-12-12T07:02:00Z | General Medicine |
| APT0110 | 2026-12-12T07:23:00Z | Gynaecology |
| APT0238 | 2026-12-12T07:39:00Z | General Medicine |
| APT0112 | 2026-12-12T07:57:00Z | Paediatrics |
| APT0020 | 2026-12-12T08:53:00Z | General Medicine |
| APT0243 | 2026-12-12T09:04:00Z | Gynaecology |
| APT0183 | 2026-12-12T10:04:00Z | Gynaecology |
| APT0247 | 2026-12-12T10:12:00Z | Paediatrics |
| APT0153 | 2026-12-12T10:34:00Z | Cardiology |
| APT0185 | 2026-12-12T10:38:00Z | Orthopaedics |
| APT0217 | 2026-12-12T10:42:00Z | Orthopaedics |
| APT0122 | 2026-12-12T10:47:00Z | Cardiology |
| APT0218 | 2026-12-12T10:59:00Z | Orthopaedics |
| APT0188 | 2026-12-12T11:29:00Z | Orthopaedics |
| APT0189 | 2026-12-12T11:46:00Z | ENT |
| APT0126 | 2026-12-12T11:55:00Z | General Medicine |
| APT0286 | 2026-12-12T12:15:00Z | Dermatology |

### 10. Duplicate appointment IDs
**Command:** Group by `appointment_id`; retain groups with more than one occurrence.

```text
[]
```

**Interpretation:** No duplicate appointment IDs were found.

## Submission note
These results were calculated from the exact dataset in the repository using logic equivalent to the 10 selected MongoDB queries. They should be described as **JSON-dataset query-equivalent results**, not as MongoDB Compass execution evidence. For evidence of actual MongoDB execution, the commands must still be run in Compass/Mongosh after importing the collection.
