# Cleaning and Validation Log

## Dataset context
The final dataset is the original synthetic one-day hospital appointment extract for 12 December 2026 (IST). It contains 300 appointment documents. The user selected this original version as the final dataset, so the proposed corrections discussed earlier were not applied.

## Validation results on the final original JSON

| Check | Verified result | Status / interpretation |
|---|---:|---|
| Total documents | 300 | Passed |
| Unique appointment IDs | 300 | Passed |
| Unique patient IDs | 300 | Passed |
| Unique doctor IDs | 28 | Passed |
| Patient-name diversity | 32 distinct names; most frequent name occurs 10 times | Limitation retained; names were not regenerated |
| Appointment date | All records are on 12 December 2026 | Passed |
| Appointment time range | 09:00–17:59 IST | 15 records are later than 17:30; retained as-is |
| Status counts | 240 Completed, 30 Pending, 30 Cancelled | Passed; total 300 |
| Department counts | General Medicine 65; Cardiology 40; Orthopaedics 45; Paediatrics 40; Dermatology 35; Gynaecology 40; ENT 35 | Passed; total 300 |
| Booking channel | Online 155; Phone 84; Walk-in 61 | Profiled |
| Appointment type | New 199; Follow-up 101 | Profiled |
| Consultation fee type | Integer in all 300 records | Passed |
| Waiting time | Present in all 240 Completed records; absent in all 60 Pending/Cancelled records | Passed |
| Average waiting time | 33.8125 minutes across Completed appointments | Profiled |
| Patient ratings | 190 records contain a rating; values are within 1–5 | Passed |
| Patient feedback | 146 records contain written feedback | Profiled |
| Doctor mapping | 28 doctor IDs observed; mapping is consistent | Passed |

## Decisions and accepted limitations
1. **Original dataset retained:** The original `hospital_appointments.json` is the final dataset. No name or appointment-time corrections were applied.
2. **Repeated patient names:** The dataset has 300 unique patient IDs but only 32 distinct names. This is retained as a known synthetic-data limitation; unique IDs, not names, identify patients.
3. **Late scheduled appointments:** 15 appointments are later than the proposed 17:30 closing time. The actual time range is 09:00–17:59 IST. Do not claim the dataset has a 17:30 cutoff.
4. **Consultation fee:** Fees are stored as whole-number Integer values in INR. The fee is fixed by department in this dataset, so within-department fee variation is not represented.
5. **Conditional fields:** Waiting time is recorded for Completed appointments only. Ratings and feedback are optional.
6. **Pending status:** Pending means unresolved in this end-of-day operational extract. It must not automatically be interpreted as a no-show.

## Scope of validation
The checks above were performed against the JSON file itself. They are dataset-profile and structural checks, not MongoDB Compass query outputs. MongoDB import, index creation, and aggregation queries have not been run as part of this documentation update.

## Further checks after MongoDB import
After importing the JSON into `HospitalManagementDB.HospitalAppointments`, run the commands in `commands/mongodb_commands.txt` and record the actual Compass/Mongosh results in `outputs/mongodb_outputs.md`. In particular, verify the document count, status distribution, department distribution, and duplicate appointment IDs.

**Important:** Do not describe the repeated names or appointments later than 17:30 as corrected. They are accepted characteristics of the selected original dataset.
