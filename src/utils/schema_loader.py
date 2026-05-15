import json
import os

# Load schema once (cached)
_schema_cache = None


def load_master_schema():
    global _schema_cache

    if _schema_cache is None:
        BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
        schema_path = os.path.join(BASE_DIR, "data", "schema", "master_schema.json")

        with open(schema_path, "r") as f:
            _schema_cache = json.load(f)

    return _schema_cache


def get_subject_credit(branch, semester, subject_code):
    schema = load_master_schema()

    branch = branch.upper()

    # 🔥 Normalize branch names
    if branch == "AI":
        branch = "AIDS"
    elif branch == "CSE":
        branch = "CS"
    elif branch == "CIVIL":
        branch = "CE"
    elif branch == "MECH":
        branch = "ME"
    semester = str(semester)

    # ✅ 1. Try branch-specific schema
    if branch in schema:
        if semester in schema[branch]:
            if subject_code in schema[branch][semester]:
                return schema[branch][semester][subject_code]

    # ✅ 2. Fallback to COMMON (for sem 1,2)
    if "COMMON" in schema:
        if semester in schema["COMMON"]:
            if subject_code in schema["COMMON"][semester]:
                return schema["COMMON"][semester][subject_code]

        # 🔥 Handle FEC
    if subject_code.startswith("FEC"):
        return 0.5


    # 🔥 Handle LAB subjects (any code containing -21 to -29)
    if any(f"-2{i}" in subject_code for i in range(1, 10)):
        return 1


    # 🔥 Handle Industrial Training
    if subject_code.endswith("-30"):
        return 2.5


    # 🔥 Handle Project
    if subject_code.endswith("-50"):
        return 7


    return None