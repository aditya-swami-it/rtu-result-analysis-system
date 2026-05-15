import os
import json

from src.analytics.result_analytics import (
    load_all_results,
    calculate_average_sgpa,
    get_topper,
    get_rank_list,
    subject_wise_analysis
)

from src.parser.pdf_reader import extract_text_from_pdf
from src.parser.extract_result import parse_result_text
from src.parser.student_info import extract_student_info
from src.analytics.sgpa_calculator import calculate_sgpa
from src.utils.detector import detect_branch, detect_semester


def process_pdf(pdf_path):
    text = extract_text_from_pdf(pdf_path)

    subjects = parse_result_text(text)
    student_info = extract_student_info(text)
    branch = detect_branch(subjects)
    semester = detect_semester(subjects)

    print(f"🔍 Detected: Branch={branch}, Semester={semester}")

    try:
        sgpa = calculate_sgpa(subjects, branch=branch, semester=semester)
        status = "success"

    except Exception as e:
        print(f"❌ Error: {e}")
        sgpa = None
        status = "failed"

    result = {
        "student": student_info,
        "subjects": subjects,
        "sgpa": sgpa,
        "status": status
    }

    return result


def main():
    # ✅ Clean base path setup
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(BASE_DIR, "data/raw")
    output_dir = os.path.join(BASE_DIR, "output")

    os.makedirs(output_dir, exist_ok=True)

    print("🚀 Processing all PDFs...\n")

    # ✅ Process PDFs
    for file in os.listdir(data_dir):
        if file.endswith(".pdf"):
            pdf_path = os.path.join(data_dir, file)

            print(f"📄 Processing: {file}")

            result = process_pdf(pdf_path)

            output_file = os.path.join(output_dir, file.replace(".pdf", ".json"))

            with open(output_file, "w") as f:
                json.dump(result, f, indent=2)

            print(f"✅ Saved: {output_file}\n")

    # ✅ Analytics
    print("\n📊 ANALYTICS:\n")

    results = load_all_results(output_dir)

    avg = calculate_average_sgpa(results)
    topper = get_topper(results)
    rank_list = get_rank_list(results)

    print(f"📊 Average SGPA: {avg}\n")

    print("🥇 Topper:")
    print(topper["student"]["name"], "-", topper["sgpa"], "\n")

    print("🏆 Rank List:")
    for i, r in enumerate(rank_list, 1):
        print(f"{i}. {r['student']['name']} - {r['sgpa']}")

    print("\n📚 SUBJECT ANALYSIS (Hardest → Easiest):\n")

    subject_stats = subject_wise_analysis(results)

    # ✅ With subject names
    for code, name, avg in subject_stats:
        print(f"{code} ({name}) → Avg Grade Point: {avg}")


if __name__ == "__main__":
    main()