import json
import os


def generate_schema_template(subjects: list, branch: str, semester: int):
    """
    Generate a schema template when schema is missing
    """

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
    schema_dir = os.path.join(base_dir, "data", "schema")

    os.makedirs(schema_dir, exist_ok=True)

    file_name = f"{branch.lower()}_sem{semester}_template.json"
    file_path = os.path.join(schema_dir, file_name)

    credits_template = {}

    for sub in subjects:
        code = sub.get("code")
        if code:
            credits_template[code] = None  # placeholder

    schema = {
        "branch": branch,
        "semester": semester,
        "credits": credits_template
    }

    with open(file_path, "w") as f:
        json.dump(schema, f, indent=2)

    print(f"\n🧩 Schema template generated: {file_path}\n")