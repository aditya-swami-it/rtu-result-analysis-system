import os
import json
from src.analytics.sgpa_calculator import grade_to_point


def load_all_results(output_dir):
    results = []

    for file in os.listdir(output_dir):
        if file.endswith(".json"):
            path = os.path.join(output_dir, file)

            with open(path, "r") as f:
                data = json.load(f)
                results.append(data)

    return results


def calculate_average_sgpa(results):
    total = 0
    count = 0

    for r in results:
        sgpa = r.get("sgpa")

        if sgpa is None:
            continue

        total += sgpa
        count += 1

    if count == 0:
        return 0

    return round(total / count, 2)


def get_topper(results):
    return max(results, key=lambda x: x.get("sgpa", 0))


def get_rank_list(results):
    return sorted(results, key=lambda x: x.get("sgpa", 0), reverse=True)


def subject_wise_analysis(results):
    subject_data = {}

    for r in results:
        for sub in r["subjects"]:
            code = sub.get("code")
            grade = sub.get("grade")

            if code is None or grade is None:
                continue

            grade = grade.strip().upper()

            gp = grade_to_point(grade)

            # skip unknown grades
            if gp is None:
                continue

            if code not in subject_data:
                subject_data[code] = {
                    "count": 0,
                    "total_points": 0,
                    "name": sub.get("name", code),
                    "fail_count": 0
                }

            subject_data[code]["count"] += 1
            subject_data[code]["total_points"] += gp

            # 🔥 Better fail detection
            if grade in ["E", "E+", "F"] or "*" in grade:
                subject_data[code]["fail_count"] += 1

    analysis = []

    for code, data in subject_data.items():
        if data["count"] == 0:
            continue

        # 🔥 Failure ratio logic
        fail_ratio = data["fail_count"] / data["count"]

        # Skip subjects where most students failed
        if fail_ratio > 0.7:
            continue

        avg = data["total_points"] / data["count"]
        name = data.get("name", code)

        analysis.append((code, name, round(avg, 2)))

    # 🔥 Safety check
    if not analysis:
        print("⚠ No valid subject data found")

    # sort hardest → easiest
    analysis.sort(key=lambda x: x[2])

    return analysis