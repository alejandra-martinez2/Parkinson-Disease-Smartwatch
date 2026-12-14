# Parkinson-Disease-Smartwatch

## Team Members
- Alejandra Martinez Acosta
- Angela Wei
- Mariela Rodriguez
- Pratigya Wagle

## Problem Statement
Parkinson’s disease is a neurological disorder that affects movement. Our group wants to understand movement patterns associated with Parkinson’s disease using the Parkinson’s Disease Smartwatch (PADS) dataset. The dataset contains smartwatch movement recordings, questionnaire responses, and patient information from 469 participants. By combining these three datasets, our group aims to explore how movement patterns differ across different individuals and relates to their background/ patient characteristics. We hope to achieve this by answering the following questions: 
- Out of the 11 activities, which one showed the greatest difference in movement between patients with Parkinson’s disease, and other groups (other movement disorder, and control)?
- Do patients who report more symptoms on the questionnaire show greater differences in their movement patterns? 
- How does symptom duration relate to movement? Does a longer time since diagnosis show up in the signal?
- Does age or sex change how strongly Parkinson’s shows up in movement?

## Data Sources with URL
all the datasets come from: PADS Parkinson’s Disease Smartwatch Dataset: https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/ 
- Patient Data: https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/patients/#files-panel 
- Movement Data: https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/movement/#files-panel 
- Questionnaire: 
https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/questionnaire/#files-panel 

## Data Description
Data Description: The Parkinson’s Disease Smartwatch dataset holds information for 469 participants who might have Parkinson’s disease, other movement disorders, and some with healthy controls. The dataset holds further information for each patient, questionnaires, and movement types.

The Patients folder contains JSON files with demographic and health related information for each participant. Some of these characteristics include gender, age, weight, handedness, health conditions, age of diagnosis, and family medical history.
The Questionnaire folder contains JSON files that include responses from the “Non-motor Symptoms questionnaire.” This questionnaire consists of 30 questions that are associated with sleep, memory, mood, digestion, and a few other health characteristics. All of these responses are presented as true or false (boolean type).

The Movement folder contains JSON files and text files associated with recordings collected using Apple Watch Series 4 devices. The data includes movement recordings from participants performing 11 different activities. These recordings contain accelerometer and gyroscope measurements that were collected from both wrists at a sample rate of 100 Hz.

## Schema 

**Patients**
```text
-age: long(nullable = true)
-age_at_diagnosis: long (nullable = true)
-appearance_in_first_grade_kinship: boolean (nullable = true)
-appearance_in_kinship: boolean (nullable = true)
-condition: string (nullable = true)
-disease_comment: string (nullable = true)
-effect_of_alcohol_on_tremor: string (nullable = true)
 -gender: string (nullable = true)
 -handedness: string (nullable = true)
 -height: long (nullable = true)
 -id: string (nullable = true)
 -resource_type: string (nullable = true)
 -study_id: string (nullable = true)
 -weight: long (nullable = true)
```
**Questionnaire**
```text
 root
 |-- id: string (nullable = true)
 |-- item: array (nullable = true)
 |    |-- element: map (containsNull = true)
 |    |    |-- key: string
 |    |    |-- value: string (valueContainsNull = true)
 |-- questionnaire_name: string (nullable = true)
 |-- resource_type: string (nullable = true)
 |-- study_id: string (nullable = true)
 |-- subject_id: string (nullable = true)
```
**Movement**
```text 
root
 |-- bits: long (nullable = true)
 |-- data_type: string (nullable = true)
 |-- device_id: string (nullable = true)
 |-- endianness: string (nullable = true)
 |-- id: string (nullable = true)
 |-- resource_type: string (nullable = true)
 |-- sampling_rate: long (nullable = true)
 |-- session: array (nullable = true)
 |    |-- element: struct (containsNull = true)
 |    |    |-- record_name: string (nullable = true)
 |    |    |-- records: array (nullable = true)
 |    |    |    |-- element: struct (containsNull = true)
 |    |    |    |    |-- channels: array (nullable = true)
 |    |    |    |    |    |-- element: string (containsNull = true)
 |    |    |    |    |-- device_location: string (nullable = true)
 |    |    |    |    |-- file_name: string (nullable = true)
 |    |    |    |    |-- units: array (nullable = true)
 |    |    |    |    |    |-- element: string (containsNull = true)
 |    |    |-- rows: long (nullable = true)
 |-- study_id: string (nullable = true)
 |-- subject_id: string (nullable = true)
```
## How to Run
1. GCS credentials are read from the Databricks secret scope `gcp_scope` (keys: `project_id`, `client_email`, `private_key_id`, `private_key`). No keys are stored in this repo.
2. Attach each notebook to the cluster detailed above.
3. Run notebooks 1 to 8 in order.

## Repo structure 

- `README.md`: This provides a summary of the project, research
  questions, data sources, data descriptions, and schemas.

- `requirements.txt`: This lists the required Python libraries: PySpark and NumPy.

- `.gitignore`: This specifies files that should be ignored and not tracked
  by Git.

### Notebooks

1. `1_q1_movement_difference.ipynb`: This reads and preprocesses the patient and movement data. It also uses RDD transformations to compare movement patterns across activities and patient conditions.
2. `2_q2_more_symptom.ipynb`: This reads and preprocesses patient, questionnaire, and movement data. It also uses RDD transformations to explore the relationship between reported symptoms, movement asymmetry, and tremors.
3. `3_q3_years_since_diagnosis`: This reads and preprocesses the patient and movement data. It also uses RDD transformations to compare movement patterns across activities and patient conditions.
4. `4_q4_eda_age_gender`: This reads and preprocesses the patient and movement data. It also uses RDD transformations to compare movement patterns across activities and patient conditions.
5. `5_q1_viz.ipynb`: Compares standardized movement across the 11 activities to find where Parkinson's patients differ most from other movement disorders and controls, and benchmarks groupByKey vs. reduceByKey vs. aggregateByKey.
6. `6_q2_viz.ipynb`: Bins Parkinson's patients by symptom count and plots their asymmetry and tremor ratio against healthy controls (box plot plus a single-patient overlay), with an aggregation benchmark.
7. `7_q3_viz.ipynb`: Visualizes how movement changes with years since diagnosis for Parkinson's patients.
8. `8_q4_viz.ipynb`: Visualizes movement variability by age, gender, condition, and activity.

## Cluster and Environment
- Cluster: `Parkinson-Disease-Smartwatch Cluster 3` (dedicated, non-serverless)
- Access mode: Dedicated (single user), which RDDs / `SparkContext` require
- Databricks Runtime: 18 LTS (Spark 4.1.0, Scala 2.13)
- Single node: driver `n2-standard-4` (4 cores, 16 GB), 0 workers, no autoscaling
- Spark config: defaults
- Libraries: installed on the cluster from `requirements.txt`

## codes 
- We will also check that Databricks has the same code synced and running on the cluster.

- `q3_viz.ipynb`: This looks at whether people who have been diagnosed with Parkinson's disease for longer show different movement patterns.
