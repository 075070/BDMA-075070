# Cleaning and Validation Log

## Dataset context
The intended dataset is a synthetic one-day hospital appointment extract for 12 December 2026 (IST), containing 300 appointment documents. The intended distribution is 240 Completed, 30 Pending, and 30 Cancelled.

## Initial quality review
The first generated version was reviewed against the project quality checklist. The following observations were recorded:

| Check | Initial observation | Action / decision |
|---|---|---|
| Synthetic source and scope | Dataset is generated and fictional. | State clearly that no real patient data is used. |
| Field types | Consultation fees were stored as whole-number values, while the first dictionary draft described Decimal. | Correct the data dictionary to Integer (whole INR). No conversion of fee values is required. |
| Appointment and patient IDs | 300 unique appointment IDs and 300 unique patient IDs were observed. | Preserve identifiers and uniqueness. |
| Doctor mapping | 28 doctors were observed; doctor details were consistently mapped to doctor IDs. | Preserve the approved doctor mapping. |
| Status counts | 240 Completed, 30 Pending, 30 Cancelled. | Preserve the approved distribution. |
| Department counts | General Medicine 65; Cardiology 40; Orthopaedics 45; Paediatrics 40; Dermatology 35; Gynaecology 40; ENT 35. | Preserve all department counts (total 300). |
| Appointment times | 15 appointments were later than the proposed 17:30 closing time. | Approved correction: constrain scheduled times to 09:00–17:30 IST. |
| Patient-name diversity | Only 32 distinct names appeared across 300 patient records. | Approved correction: use 300 distinct fictional full names. |
| Conditional fields | Waiting time was present for completed appointments and omitted for pending/cancelled; ratings and feedback were optional. | Preserve this rule. |
| Pending status meaning | Pending could be misread as a no-show. | Define Pending as unresolved in the end-of-day extract; it does not automatically mean no-show. |
| Revenue analysis | Fee amounts were fixed by department in the first version. | Document this limitation; do not claim rich within-department fee variation. |

## Approved corrections
1. Define `consultation_fee` as Integer, representing whole INR.
2. Ensure all scheduled appointment times are between 09:00 and 17:30 IST, inclusive.
3. Ensure 300 distinct fictional patient full names for 300 unique patient records.
4. Define Pending as an unresolved appointment status in an end-of-day operational snapshot, not a confirmed no-show.

## Current execution status
**The approved corrections to the original JSON dataset have not yet been applied.** The data-analysis execution needed to edit and re-validate the original file was temporarily unavailable. Therefore:
- The original JSON is not being represented as corrected.
- No replacement dataset or extra dataset file has been created.
- The corrected 300-document dataset still needs to be added to this repository.
- This log records the observed initial issues and approved remediation, not a completed post-cleaning validation.

## Post-correction validation checklist
When the corrected JSON is available, verify and record actual results for:
- Total documents = 300.
- Unique appointment IDs = 300.
- Unique patient IDs = 300.
- Distinct patient full names = 300.
- Unique doctor IDs = 28.
- Status counts = 240 / 30 / 30.
- Department counts match the approved distribution.
- Every appointment date falls on 12 December 2026 and every local appointment time is within 09:00–17:30 IST.
- Consultation fee values are integers.
- Completed records have waiting-time values; Pending and Cancelled records omit waiting time.
- Ratings, when present, are integers from 1 to 5.
- No invalid or unexpected category values are present.

**Do not mark the post-correction checks as passed until they have been run against the corrected JSON file.**
