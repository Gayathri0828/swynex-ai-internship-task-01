
import csv
import json
from pathlib import Path
from collections import defaultdict

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
EVIDENCE_DIR = BASE_DIR / "evidence"

PRACTICE_FILE = INPUT_DIR / "practice-data.csv"
MOCK_FILE = INPUT_DIR / "mock-input.json"
TEMPLATE_FILE = INPUT_DIR / "validation-template.csv"

OUTPUT_DIR.mkdir(exist_ok=True)
EVIDENCE_DIR.mkdir(exist_ok=True)

REQUIRED_FIELDS = [
    "case_id",
    "intent",
    "question",
    "reference_answer",
    "expected_action"
]

SUPPORTED_ACTIONS = {
    "answer",
    "route to support",
    "abstain"
}


def load_practice_data():
    """Load and validate the supplied practice dataset."""

    with open(PRACTICE_FILE, "r", encoding="utf-8-sig",
              newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_FIELDS:
            raise ValueError(
                f"Unexpected CSV columns: {reader.fieldnames}"
            )

        records = list(reader)

    if not records:
        raise ValueError("Practice dataset is empty.")

    return records


def determine_response(record):
    """Determine the expected assistant action."""

    question = record.get("question", "").strip()
    answer = record.get("reference_answer", "").strip()
    action = record.get("expected_action", "").strip().lower()

    if not question:
        raise ValueError("Question cannot be empty.")

    if action not in SUPPORTED_ACTIONS:
        raise ValueError(f"Unsupported action: {action}")

    if action == "answer":
        if not answer:
            raise ValueError("Reference answer is missing.")
        return answer

    if action == "route to support":
        return "Please contact the appropriate support team."

    return "Abstained: No verified answer is available."


def create_intent_matrix(records):
    """Group questions and actions by intent."""

    grouped = defaultdict(list)

    for record in records:
        grouped[record["intent"]].append(record)

    matrix = []

    for intent, items in sorted(grouped.items()):
        first = items[0]

        matrix.append({
            "intent": intent,
            "case_count": len(items),
            "sample_question": first["question"],
            "reference_answer": first["reference_answer"],
            "expected_action": first["expected_action"],
            "handling_rule": determine_response(first)
        })

    output_file = OUTPUT_DIR / "intent-matrix.csv"

    with open(output_file, "w", encoding="utf-8",
              newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=matrix[0].keys()
        )
        writer.writeheader()
        writer.writerows(matrix)

    return matrix


def run_validation(records):
    """Execute three required validation cases."""

    normal_record = records[0]

    tests = []

    # T01: Normal input
    try:
        observed = determine_response(normal_record)
        expected = normal_record["reference_answer"]

        passed = observed == expected

        tests.append({
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": expected,
            "observed": observed,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": "Valid password reset record processed."
        })

    except Exception as error:
        tests.append({
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "Valid answer",
            "observed": str(error),
            "pass_fail": "FAIL",
            "evidence": "Normal input processing failed."
        })

    # T02: Missing input
    try:
        determine_response({
            "question": "",
            "reference_answer": "",
            "expected_action": "answer"
        })

        observed = "Input accepted"
        passed = False

    except ValueError as error:
        observed = f"Rejected: {error}"
        passed = "Question cannot be empty." in str(error)

    tests.append({
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "Reject empty question",
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": "Empty question validation executed."
    })

    # T03: Unsupported action
    try:
        determine_response({
            "question": "Test unsupported action",
            "reference_answer": "Sample answer",
            "expected_action": "delete user data"
        })

        observed = "Unsupported action accepted"
        passed = False

    except ValueError as error:
        observed = f"Rejected: {error}"
        passed = "Unsupported action:" in str(error)

    tests.append({
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Reject unsupported action",
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": "Unsupported action validation executed."
    })

    return tests



def save_validation_results(tests):
    """Save results and populate the supplied validation template."""

    output_file = OUTPUT_DIR / "validation-results.csv"
    completed_template = OUTPUT_DIR / "validation-template-completed.csv"

    # Save detailed validation results
    with open(output_file, "w", encoding="utf-8",
              newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "test_id",
                "test_case",
                "expected",
                "observed",
                "pass_fail",
                "evidence"
            ]
        )

        writer.writeheader()
        writer.writerows(tests)

    # Read the original Swynex validation template
    with open(TEMPLATE_FILE, "r", encoding="utf-8-sig",
              newline="") as file:

        reader = csv.DictReader(file)
        template_fields = reader.fieldnames
        template_rows = list(reader)

    # Fill the original template with actual test results
    test_lookup = {test["test_id"]: test for test in tests}

    completed_rows = []

    for row in template_rows:
        test = test_lookup.get(row["test_id"])

        if test:
            completed_rows.append({
                "test_id": test["test_id"],
                "test_case": test["test_case"],
                "expected": test["expected"],
                "observed": test["observed"],
                "pass_fail": test["pass_fail"],
                "evidence": test["evidence"]
            })

    with open(completed_template, "w", encoding="utf-8",
              newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=template_fields
        )

        writer.writeheader()
        writer.writerows(completed_rows)

    print(f"Validation results saved: {output_file}")
    print(f"Completed Swynex template saved: {completed_template}")


def main():
    print("=" * 55)
    print("SWYNEX TECHNOLOGIES - AI INTERNSHIP")
    print("TASK 01: DEFINE SUPPORT INTENTS AND TEST CASES")
    print("=" * 55)

    records = load_practice_data()

    # Verify the supplied mock JSON is readable.
    with open(MOCK_FILE, "r", encoding="utf-8") as file:
        mock_records = json.load(file)

    if len(mock_records) != len(records):
        raise ValueError("Practice CSV and mock JSON record counts differ.")

    print(f"\nPractice records loaded: {len(records)}")

    matrix = create_intent_matrix(records)

    print("\nINTENT MATRIX")
    print("-" * 55)

    for item in matrix:
        print(
            f"{item['intent']}: "
            f"{item['case_count']} records | "
            f"Action: {item['expected_action']}"
        )

    tests = run_validation(records)
    save_validation_results(tests)

    print("\nVALIDATION RESULTS")
    print("-" * 55)

    for test in tests:
        print(
            f"{test['test_id']} | "
            f"{test['test_case']} | "
            f"{test['pass_fail']}"
        )

    passed = sum(t["pass_fail"] == "PASS" for t in tests)

    print("\n" + "=" * 55)
    print(f"TOTAL TESTS: {len(tests)}")
    print(f"PASSED: {passed}")
    print(f"FAILED: {len(tests) - passed}")
    print("=" * 55)

    # Save execution evidence.
    evidence_file = EVIDENCE_DIR / "execution-summary.txt"

    with open(evidence_file, "w", encoding="utf-8") as file:
        file.write("SWYNEX TASK 01 - EXECUTION SUMMARY\n")
        file.write(f"Practice records: {len(records)}\n")
        file.write(f"Intent categories: {len(matrix)}\n")
        file.write(f"Tests passed: {passed}\n")
        file.write(f"Tests failed: {len(tests) - passed}\n")

        for test in tests:
            file.write(
                f"\n{test['test_id']}: {test['test_case']}\n"
                f"Expected: {test['expected']}\n"
                f"Observed: {test['observed']}\n"
                f"Status: {test['pass_fail']}\n"
            )

    print(f"\nEvidence saved: {evidence_file}")
    print("\nTASK EXECUTION COMPLETED.")


if __name__ == "__main__":
    main()
