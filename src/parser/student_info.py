def extract_student_info(text: str) -> dict:
    """
    Extract student details from PDF text
    """

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    info = {
        "name": None,
        "roll_no": None,
        "enrollment_no": None,
        "result": None
    }

    for i in range(len(lines)):
        line = lines[i]

        # Roll Number
        if line.startswith("Roll No"):
            if i + 1 < len(lines):
                info["roll_no"] = lines[i + 1]

        # Enrollment Number
        elif line.startswith("Enrollment No"):
            if i + 1 < len(lines):
                info["enrollment_no"] = lines[i + 1]

        # Name
        elif line.startswith("Name"):
            if i + 1 < len(lines):
                info["name"] = lines[i + 1]

        # Result (PASS/FAIL)
        elif "REMARKS" in line:
            if i + 1 < len(lines):
                info["result"] = lines[i + 1]

    return info