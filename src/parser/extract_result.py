from typing import List, Dict
import os
from src.parser.pdf_reader import extract_text_from_pdf
from src.analytics.sgpa_calculator import calculate_sgpa
from src.parser.student_info import extract_student_info


def is_number(value: str) -> bool:
    return value.isdigit()


def is_course_code(text: str) -> bool:
    """
    Detect valid course codes like:
    5IT4-01, FEC07, etc.
    """
    return any(char.isdigit() for char in text) and (
        "-" in text or text.isalnum()
    )


def parse_result_text(text: str) -> List[Dict]:
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    subjects = []
    i = 0

    while i < len(lines) - 2:
        name = lines[i]
        code = lines[i + 1]

        if is_course_code(code):

            # ✅ Case 1: 5-line format
            if (
                i + 4 < len(lines)
                and is_number(lines[i + 2])
                and is_number(lines[i + 3])
            ):
                subject = {
                    "name": name,
                    "code": code,
                    "midterm": int(lines[i + 2]),
                    "endterm": int(lines[i + 3]),
                    "total": None,
                    "grade": lines[i + 4],
                }

                subjects.append(subject)
                i += 5
                continue

            # ✅ Case 2: 4-line format
            elif (
                i + 3 < len(lines)
                and is_number(lines[i + 2])
            ):
                subject = {
                    "name": name,
                    "code": code,
                    "midterm": None,
                    "endterm": None,
                    "total": int(lines[i + 2]),
                    "grade": lines[i + 3],
                }

                subjects.append(subject)
                i += 4
                continue

        i += 1

    return subjects


def main():
    import os
    import json

    # ✅ Resolve project root path
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
    pdf_path = os.path.join(BASE_DIR, "data", "sample.pdf")

    print("📄 Reading PDF...\n")

    # ✅ Step 1: Extract text
    text = extract_text_from_pdf(pdf_path)

    # ✅ Step 2: Extract subjects
    subjects = parse_result_text(text)
    print(f"✅ Total subjects found: {len(subjects)}\n")

    # ✅ Step 3: Extract student info
    student_info = extract_student_info(text)

    # ✅ Step 4: Calculate SGPA
    sgpa = calculate_sgpa(subjects, branch="IT", semester=5)

    # ✅ Step 5: Build final result object
    result = {
        "student": student_info,
        "subjects": subjects,
        "sgpa": sgpa
    }

    # ✅ Step 6: Pretty print JSON output
    print("\n📦 FINAL RESULT OBJECT:\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()