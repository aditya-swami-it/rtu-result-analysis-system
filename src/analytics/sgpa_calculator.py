from src.utils.schema_loader import get_subject_credit


# 🎯 Grade → Grade Point mapping (RTU standard)
def grade_to_point(grade):
    if grade is None:
        return None

    grade = grade.strip().upper()

    # 🔥 Handle special cases first
    if "*" in grade:
        return 0  # backlog / reappear → treated as fail

    # 🔥 RTU grading system (fixed)
    grade_map = {
        "A++": 10,
        "A+": 9,
        "A": 8.5,
        "B+": 8,
        "B": 7.5,
        "C+": 7,
        "C": 6,
        "D+": 5.5,
        "D": 5,
        "E": 4,
        "F": 0,
    }

    return grade_map.get(grade, None)


def calculate_sgpa(subjects, branch, semester):
    total_points = 0
    total_credits = 0

    for sub in subjects:
        code = sub.get("code")
        grade = sub.get("grade")

        credit = get_subject_credit(branch, semester, code)

        if credit is None:
            continue

        if grade is None:
            continue

        grade = grade.strip().upper()

        # 🔥 Skip backlog subjects
        if "*" in grade:
            continue

        grade_point = grade_to_point(grade)

        # 🔥 Skip fail grades (E, E+, F)
        if grade_point is None or grade_point <= 1:
            continue

        total_points += grade_point * credit
        total_credits += credit

    if total_credits == 0:
        return 0

    sgpa = total_points / total_credits
    return round(sgpa, 2)