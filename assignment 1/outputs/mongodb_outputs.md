# MongoDB Query Outputs

## Execution status
No MongoDB Compass import or query execution has been performed yet. This file therefore does not claim to contain actual captured MongoDB outputs.

Use the sections below to paste the corresponding results after running the commands in `commands/mongodb_commands.txt`.

## 1. Total document count
**Command:** `countDocuments({})`

Expected validation target: 300 documents.

**Actual Compass output:**
_Not yet executed._

## 2. Appointment status distribution
Expected validation target:
| Status | Expected count |
|---|---:|
| Completed | 240 |
| Pending | 30 |
| Cancelled | 30 |
| **Total** | **300** |

**Actual Compass output:**
_Not yet executed._

## 3. Department-wise appointment count
Expected validation target:
| Department | Expected count |
|---|---:|
| General Medicine | 65 |
| Cardiology | 40 |
| Orthopaedics | 45 |
| Paediatrics | 40 |
| Dermatology | 35 |
| Gynaecology | 40 |
| ENT | 35 |
| **Total** | **300** |

**Actual Compass output:**
_Not yet executed._

## 4. Average waiting time by department
**Purpose:** Compare waiting time for completed appointments across departments.

**Actual Compass output:**
_Not yet executed._

## 5. Booking channel usage
**Purpose:** Identify the distribution of Online, Phone, and Walk-in bookings.

**Actual Compass output:**
_Not yet executed._

## 6. Average consultation fee by department
**Purpose:** Compare fee levels across departments. The initial data design uses whole-number fees and fees are assigned at department level, so within-department variation may be limited.

**Actual Compass output:**
_Not yet executed._

## 7. Patient ratings by department
**Purpose:** Compare recorded patient ratings. Only documents with a recorded rating are included.

**Actual Compass output:**
_Not yet executed._

## 8. Long waiting-time appointments
**Purpose:** Identify completed appointments with waiting times above 45 minutes.

**Actual Compass output:**
_Not yet executed._

## 9. Pending appointments
**Purpose:** Review appointments that remain unresolved in the end-of-day snapshot. Pending must not automatically be interpreted as a no-show.

**Actual Compass output:**
_Not yet executed._

## 10. Duplicate appointment IDs
Expected validation target: an empty result (no duplicate IDs).

**Actual Compass output:**
_Not yet executed._

## Submission note
Replace each “Not yet executed” entry with a screenshot or pasted result from MongoDB Compass/Mongosh after running the relevant command. Do not submit expected targets as if they were actual query results.
