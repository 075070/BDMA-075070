# Relationship Explanation

## Main entities
The model contains three conceptual entities:

1. **Appointment** — the central operational record.
2. **Patient** — the person associated with the appointment.
3. **Doctor** — the doctor assigned to the appointment.

## Relationship structure
- One patient can conceptually have many appointments over time.
- One doctor can be assigned to many appointments.
- Each appointment is associated with one patient and one doctor.
- In this specific one-day dataset, each of the 300 patients has exactly one appointment. The same doctor may appear in multiple appointment documents.

## Why patient and doctor details are embedded
Patient and doctor details are embedded as subdocuments inside each appointment:

- `patient`: patient_id, name, age, city
- `doctor`: doctor_id, name, specialization

This is appropriate because the assignment focuses on appointment-level operational analysis. A single document contains the information needed to inspect an appointment without joining separate collections. It also keeps the design to one collection, as approved for this project.

## Conceptual relationship sketch
```text
Patient (1) ─────── (Many) Appointment (Many) ─────── (1) Doctor

Stored document:
Appointment
 ├── appointment fields
 ├── patient { patient fields }
 └── doctor  { doctor fields }
```

The one-to-many relationships are represented through repeated embedded patient/doctor details across appointment documents, with IDs used to identify the same patient or doctor. Because this scenario intentionally has one appointment per patient, it does not demonstrate repeat visits by the same patient.

## Trade-off
Embedding duplicates some patient and doctor details across appointment documents. For a small, read-oriented, single-collection operational extract, this makes appointment retrieval simple. In a larger live hospital system with frequent changes to patient or doctor master data, separate collections and references may be more suitable to avoid update anomalies.
