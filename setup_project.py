import os

# Folder structure
folders = [
    "data/raw",
    "data/processed",
    "src/parser",
    "src/scraper",
    "src/analytics",
    "src/models",
    "src/utils",
    "src/email",
    "src/dashboard",
    "output"
]

# Files to create
files = [
    "src/parser/pdf_reader.py",
    "src/main.py",
    "requirements.txt",
    "README.md",
    ".gitignore"
]


def create_structure():
    print("📁 Creating folders...")

    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"✔ Created: {folder}")

    print("\n📄 Creating files...")

    for file in files:
        if not os.path.exists(file):
            open(file, 'w').close()
            print(f"✔ Created: {file}")
        else:
            print(f"⚠ Already exists: {file}")

    print("\n✅ Project setup complete!")


if __name__ == "__main__":
    create_structure()