# Swynex Technologies – AI Internship | Task 01

## Define Support Intents and Test Cases

### Project Overview

This project implements a simulated customer-support knowledge assistant workflow using Python.

The main objective is to classify customer questions into predefined support intents and determine the appropriate response action based on predefined reference answers and handling rules.

This project uses fictional practice data provided for the Swynex Technologies AI Internship.

### Objectives

- Identify and group customer questions by intent.
- Define appropriate response actions for each intent.
- Build a Python-based intent validation workflow.
- Validate normal, missing, and invalid input scenarios.
- Generate structured output files for analysis and verification.

### Technologies Used

- Python
- CSV
- JSON
- Visual Studio Code
- Microsoft Excel
- GitHub

### Project Structure

```text
Swynex_Task_01/
│
├── evidence/
│   ├── execution-screenshot.png
│   ├── execution-summary.txt
│   ├── intent-matrix-screenshot.png
│   └── validation-screenshot.png
│
├── input/
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   ├── practice-data.csv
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
├── Final_Report.pdf
├── README.md
└── Swynex_Task_01_Output.xlsx
```

### Dataset Description

The practice dataset contains 24 fictional customer-support records with five fields:

| Field | Description |
|---|---|
| case_id | Unique case identifier |
| intent | Identified support intent |
| question | Customer question |
| reference_answer | Predefined reference response |
| expected_action | Expected handling action |

### Intent Matrix

The project identifies three predefined support intents:

| Intent | Cases | Expected Action |
|---|---:|---|
| Password Reset | 8 | Answer |
| Billing Question | 8 | Route to Support |
| Unknown Request | 8 | Abstain |

### Processing Workflow

1. Load the practice dataset from CSV.
2. Validate the required columns.
3. Load and verify the mock JSON input.
4. Group records based on their predefined intents.
5. Generate an intent matrix.
6. Execute validation test cases.
7. Save validation results and execution evidence.

### Validation Results

Three validation scenarios were implemented:

| Test ID | Scenario | Result |
|---|---|---|
| T01 | Normal Input | PASS |
| T02 | Missing or Empty Input | PASS |
| T03 | Constraint Violation | PASS |

**Test Summary:**

- Total Test Cases: 3
- Passed: 3
- Failed: 0

### Generated Outputs

The project generates the following files:

- `intent-matrix.csv` – Summary of predefined support intents.
- `validation-results.csv` – Expected and observed validation results.
- `validation-template-completed.csv` – Completed validation template.
- `execution-summary.txt` – Execution summary and test status.

### How to Run the Project

**Prerequisite:** Python 3 installed.

1. Clone the repository:

```bash
git clone http://github.com/Gayathri0828/swynex-ai-internship-task-01/tree/main
```

2. Navigate to the project directory:

```bash
cd Swynex_Task_01
```

3. Execute the Python script:

```bash
python src/intent_validator.py
```

4. Check the generated files inside the `output/` directory.

### Assumptions and Limitations

- The project uses fictional practice data.
- Intent categories and reference answers are predefined.
- This is a simulated workflow, not a production customer-support system.
- No external APIs or real customer databases are used.
- Validation focuses on the specified test scenarios.

### Learning Outcomes

Through this task, I gained practical experience in:

- Intent classification fundamentals.
- Python data processing.
- CSV and JSON handling.
- Input validation and test-case execution.
- Generating structured reports.
- Project documentation and version control.

### Conclusion

This task demonstrates a basic customer-support intent classification and validation workflow using Python. It helped strengthen my understanding of structured data processing, validation logic, testing, and technical documentation.

**Internship:** Swynex Technologies – AI Internship  
**Task:** 01 – Define Support Intents and Test Cases
