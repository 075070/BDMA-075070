# Assignment 1 — Hospital Appointment Management

**Course:** BDMA  
**Student ID:** 075070  
**Database:** `HospitalManagementDB`  
**Collection:** `HospitalAppointments`

## Project overview
This project models a one-day hospital appointment-management extract for one hospital branch. Each document represents one appointment. Patient and doctor details are embedded in the appointment document so that the operational record can be read as one unit.

The dataset is synthetic and contains no real patient information.

## Approved design
- 300 appointment documents planned.
- 300 unique fictional patients; one appointment per patient.
- 28 fictional doctors across seven departments.
- Scenario date: 12 December 2026 (IST).
- Status distribution: 240 Completed, 30 Pending, 30 Cancelled.
- One collection; patient and doctor details embedded.
- Ratings and written feedback are captured when available.

## Folder guide
- `sample_documents.md`: representative Extended JSON documents.
- `data_dictionary.md`: fields, types and permitted values.
- `relationship_explanation.md`: embedding and relationship rationale.
- `cleaning_validation_log.md`: quality checks, approved corrections and current status.
- `commands/mongodb_commands.txt`: MongoDB commands and query examples.
- `outputs/mongodb_outputs.md`: output-recording template and expected checks.

## Dataset status
The corrected 300-document JSON dataset is **not included yet**. The original file requires the approved quality corrections (unique fictional patient names and appointment times no later than 17:30 IST). It has not been possible to edit and re-validate that file in the current session. The uncorrected file is intentionally not presented as a final dataset.

## MongoDB execution status
No collection import, index creation, or query execution has been performed in MongoDB Compass. The commands are supplied for execution; the outputs document distinguishes expected checks from actual Compass results. No output is represented as an actual run unless it has been captured from MongoDB.

## Import instructions (after the corrected JSON is added)
1. Open MongoDB Compass and connect to your local MongoDB instance.
2. Create database `HospitalManagementDB` and collection `HospitalAppointments`, or let Compass create them during import.
3. Select the collection and choose **Add Data → Import JSON or CSV**.
4. Select the corrected `hospital_appointments.json` file and choose JSON.
5. Verify the document count and run the queries in `commands/mongodb_commands.txt`.
