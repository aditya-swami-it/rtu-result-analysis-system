def detect_branch(subjects: list) -> str:
    """
    Detect branch from subject codes
    """
    for sub in subjects:
        code = sub.get("code", "")

        if len(code) >= 4:
            branch_code = code[1:3]  # e.g., IT, EC, CS

            if branch_code.isalpha():
                return branch_code.upper()

    return "UNKNOWN"

def detect_semester(subjects: list) -> int:
    """
    Detect semester from subject codes
    """
    for sub in subjects:
        code = sub.get("code", "")

        if len(code) >= 1 and code[0].isdigit():
            return int(code[0])

    return 0