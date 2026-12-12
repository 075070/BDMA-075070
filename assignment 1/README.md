# Assignment 1 — Hospital Appointment Management

**Course:** BDMA  
**Student ID:** 075070  
**Database:** `HospitalManagementDB`  
**Collection:** `HospitalAppointments`

## Project overview
This project models a synthetic, one-day hospital appointment-management dataset for one hospital branch. Each document represents one appointment. Patient and doctor details are embedded in the appointment document so the operational record can be analysed as one unit.

The dataset contains fictional records only; it does not contain real patient information.

## Final dataset
The **original 300-document dataset** is included at `dataset/hospital_appointments.json`. This is the final version selected for the assignment. It has been retained unchanged; the previously discussed proposed corrections to patient-name diversity and appointment closing times have not been applied.

Verified dataset profile:
- 300 appointment documents.
- 300 unique appointment IDs and 300 unique patient IDs.
- 28 unique doctors across seven departments.
- Scenario date: 12 December 2026 (IST).
- Status: 240 Completed, 30 Pending, 30 Cancelled.
- Booking channel: 155 Online, 84 Phone, 61 Walk-in.
- Appointment type: 199 New, 101 Follow-up.
- 190 patient ratings and 146 written feedback entries.
- Waiting time is present for all 240 Completed records; it is omitted for Pending and Cancelled records.

Known data limitations are documented in `cleaning_validation_log.md`. In particular, there are 32 distinct patient names across 300 patient records, and 15 scheduled appointments fall after 17:30 IST (latest 17:59). These characteristics are intentionally retained in the final original dataset and must not be described as corrected.

## Folder guide
- `dataset/hospital_appointments.json`: complete original 300-document dataset.
- `sample_documents.md`: representative sample documents and structure.
- `data_dictionary.md`: fields, types and permitted values.
- `relationship_explanation.md`: embedding and relationship rationale.
- `cleaning_validation_log.md`: checks performed and accepted limitations.
- `commands/mongodb_commands.txt`: MongoDB commands and query examples.
- `outputs/mongodb_outputs.md`: dataset profile, expected checks and space to record actual MongoDB results.

## MongoDB execution status
The dataset has been inspected and profiled, but no MongoDB Compass import or query execution has been performed in this workflow. The commands are supplied for execution. The outputs document distinguishes verified JSON-file profile results from MongoDB commands that still need to be run; no query result is presented as an actual MongoDB execution.

## Import instructions
1. Open MongoDB Compass and connect to your local MongoDB instance.
2. Create database `HospitalManagementDB` and collection `HospitalAppointments`, or let Compass create them during import.
3. Select the collection and choose **Add Data → Import JSON or CSV**.
4. Select `dataset/hospital_appointments.json` and choose JSON.
5. Verify the document count and run the queries in `commands/mongodb_commands.txt`.
