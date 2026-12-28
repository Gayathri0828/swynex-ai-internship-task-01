# Swynex Technologies – AI Internship
## Task 01: Define Support Intents and Test Cases

## 1. Project Overview

This project implements a simulated customer-support knowledge assistant workflow as part of the Swynex Technologies AI Internship – Task 01.

The objective is to identify and group customer questions into predefined support intents and determine the appropriate response action for each intent.

The project uses fictional practice data and demonstrates basic intent handling, response selection, abstention, input validation, and test-case execution using Python.

## 2. Project Objectives

- Identify and group customer questions by support intent.
- Define expected responses for supported questions.
- Route billing-related questions to the appropriate support team.
- Abstain from answering unknown or unverified requests.
- Validate normal input, missing input, and constraint-violation scenarios.
- Generate an intent matrix and validation results.
- Document the workflow for reproducibility.

## 3. Technologies Used

- Python 3.13
- CSV (Comma-Separated Values)
- JSON (JavaScript Object Notation)
- Visual Studio Code
- Python Standard Library
- Microsoft Excel

## 4. Project Folder Structure

```text
Swynex_Task_01/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   └── validation-template.csv
│
├── output/
│   ├── intent-matrix.csv
│   ├── validation-results.csv
│   └── validation-template-completed.csv
│
├── src/
│   └── intent_validator.py
│
├── evidence/
│   ├── execution-summary.txt
│   ├── execution-screenshot.png
│   ├── intent-matrix-screenshot.png
│   └── validation-screenshot.png
│
├── README.md
├── Final_Report.pdf
└── Swynex_Task_01_Output.xlsx
```

## 5. Dataset Description

The project uses four input files supplied for the internship exercise:

1. `practice-data.csv` – Contains fictional customer-support questions and their expected handling actions.
2. `data-dictionary.csv` – Describes the dataset fields and their meanings.
3. `mock-input.json` – Provides mock input records for consistency checking.
4. `validation-template.csv` – Provides the validation test-case template.

The practice dataset contains 24 fictional records with five fields:

| Field | Description |
|---|---|
| case_id | Unique identifier for each practice record |
| intent | Predefined support intent |
| question | Customer-support question |
| reference_answer | Expected reference response |
| expected_action | Expected handling action |

## 6. Intent Identification and Matrix

Three support intents were identified from the supplied practice dataset.

| Intent | Number of Records | Expected Action | Handling |
|---|---:|---|---|
| Password reset | 8 | Answer | Return the supplied reference answer |
| Billing question | 8 | Route to support | Direct the user to billing support |
| Unknown request | 8 | Abstain | Do not provide an unverified answer |

Total records processed: **24**

The intent matrix is generated automatically and saved as `output/intent-matrix.csv`.

## 7. Processing Logic

The Python program performs the following operations:

1. Reads the practice dataset from the input directory.
2. Checks that the required CSV columns are available.
3. Loads the mock JSON input.
4. Checks the consistency of record counts between the CSV and JSON files.
5. Groups records based on their predefined intent labels.
6. Applies the corresponding handling rule.
7. Generates the intent matrix.
8. Executes validation test cases.
9. Saves validation results and the completed validation template.
10. Generates an execution summary.

### Intent Handling Rules

**Answer:** For password-reset questions, the supplied reference answer is returned.

**Route to Support:** For billing questions, the user is directed to the appropriate billing support team.

**Abstain:** For unknown requests, the system does not provide an unverified answer.

The program also rejects empty questions and unsupported actions.

## 8. Validation and Test Cases

Three validation scenarios were executed to check the basic functionality of the workflow.

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Return the correct reference answer | Correct reference answer returned | PASS |
| T02 | Missing or empty input | Reject the empty question | Question cannot be empty | PASS |
| T03 | Constraint violation | Reject an unsupported action | Unsupported action rejected | PASS |

### Validation Summary

- Total test cases: 3
- Passed: 3
- Failed: 0

All three validation test cases passed during the recorded execution.

Detailed results are available in `output/validation-results.csv`.

The completed original validation template is available in `output/validation-template-completed.csv`.

## 9. Generated Output Files

The Python program generates the following files in the output directory:

| File Name | Purpose |
|---|---|
| intent-matrix.csv | Contains the grouped support intents and handling rules |
| validation-results.csv | Contains expected results, observed results, and test status |
| validation-template-completed.csv | Contains the completed validation template |

### Excel Workbook

`Swynex_Task_01_Output.xlsx` contains five worksheets:

1. Intent Matrix
2. Practice Dataset
3. Validation Results
4. Data Dictionary
5. Completed Template

The workbook provides a structured view of the input dataset, identified intents, and validation results.

## 10. How to Run the Project

### Requirements

- Python 3.13 or a compatible Python 3 version.
- Visual Studio Code or another Python-supported editor.

### Execution Steps

1. Open the `Swynex_Task_01` project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Ensure that Python is installed and available in the system PATH.
4. Execute the following command:

```bash
python src/intent_validator.py
```

5. Wait for the validation execution to complete.
6. Check the generated files in the `output` directory.
7. Review the execution summary in the `evidence` directory.

No external Python packages are required because the implementation uses the Python Standard Library.

## 11. Reproducibility

The project is organized to support local execution and verification.

- Original input files are included in the `input` directory.
- Python implementation is included in the `src` directory.
- Generated CSV files are stored in the `output` directory.
- Execution evidence is stored in the `evidence` directory.
- The Excel workbook provides all five project worksheets.
- The README documents the execution steps, assumptions, and limitations.

The project can be executed again locally using the provided Python source code and input files.

## 12. Assumptions

- All supplied practice records are fictional.
- The predefined intent labels in the dataset are treated as the source of intent information.
- Reference answers are treated as the expected responses.
- Expected actions are predefined in the input dataset.
- The mock JSON file is used for record-count consistency checking.
- Billing support routing is simulated and does not connect to an actual support platform.

## 13. Limitations

- The current implementation uses predefined rules rather than a trained machine-learning model.
- Intent classification is based on supplied intent labels and does not independently predict intent from natural-language questions.
- The program does not connect to a real customer-support platform.
- Billing support routing is simulated.
- The reference answers are limited to the supplied practice dataset.

## 14. Evidence and Documentation

The `evidence` directory contains execution-related supporting materials:

- `execution-summary.txt` – Summary of dataset processing and validation results.
- `execution-screenshot.png` – Screenshot of program execution.
- `intent-matrix-screenshot.png` – Screenshot of the generated intent matrix.
- `validation-screenshot.png` – Screenshot of the completed validation results.

The `Final_Report.pdf` provides a consolidated description of the project, implementation, validation, and results.

## 15. Conclusion

The Swynex Technologies AI Internship Task 01 was completed using Python and the supplied fictional practice dataset.

The implementation successfully processed 24 records across three predefined support intents:

- Password reset
- Billing question
- Unknown request

The workflow generated the intent matrix, executed three validation scenarios, and saved the corresponding output files.

All three validation test cases passed during the recorded execution.

This project demonstrates the basic concepts of support intent handling, response selection, abstention, input validation, documentation, and reproducible execution.