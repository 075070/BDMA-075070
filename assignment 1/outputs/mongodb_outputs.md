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

## B. MongoDB Compass / Mongosh outputs

### Execution status
MongoDB Compass import and query execution have not yet been performed. The expected checks below are reference values from the JSON-file profile. Replace each placeholder with the actual result after running the commands in `commands/mongodb_commands.txt`.

### 1. Total document count
Expected reference value: 300.

**Actual Compass output:**  
_Not yet executed._

### 2. Appointment status distribution
Expected reference values: Completed 240; Pending 30; Cancelled 30.

**Actual Compass output:**  
_Not yet executed._

### 3. Department-wise appointment count
Expected reference values: General Medicine 65; Cardiology 40; Orthopaedics 45; Paediatrics 40; Dermatology 35; Gynaecology 40; ENT 35.

**Actual Compass output:**  
_Not yet executed._

### 4. Average waiting time by department
**Purpose:** Compare waiting time for Completed appointments across departments.

**Actual Compass output:**  
_Not yet executed._

### 5. Booking channel usage
Expected reference values: Online 155; Phone 84; Walk-in 61.

**Actual Compass output:**  
_Not yet executed._

### 6. Average consultation fee by department
**Purpose:** Compare fee levels across departments. Fees are fixed by department in the original data.

**Actual Compass output:**  
_Not yet executed._

### 7. Patient ratings by department
**Purpose:** Compare recorded patient ratings. Only documents with a recorded rating are included.

**Actual Compass output:**  
_Not yet executed._

### 8. Long waiting-time appointments
**Purpose:** Identify Completed appointments with waiting times above 45 minutes.

**Actual Compass output:**  
_Not yet executed._

### 9. Pending appointments
**Purpose:** Review appointments that remain unresolved in the end-of-day snapshot. Pending must not automatically be interpreted as a no-show.

**Actual Compass output:**  
_Not yet executed._

### 10. Duplicate appointment IDs
Expected reference value: no duplicates (300 unique IDs).

**Actual Compass output:**  
_Not yet executed._

## Submission note
The tables in Section A are verified from the JSON file. They are not substitutes for MongoDB query outputs. After importing the dataset and executing the commands, paste the actual Compass/Mongosh results or screenshots into Section B. Do not present expected reference values as if they were captured query results.
