# Automated Result Intelligence System

A scalable Python-based academic result processing and analytics platform designed to automate SGPA calculation, result parsing, and performance analytics from university result PDFs.

---

# 🚀 Features

- Automated PDF result parsing
- Multi-branch and multi-semester support
- Dynamic SGPA calculation using centralized schema system
- Batch processing of student result PDFs
- Student ranking and topper detection
- Subject-wise performance analytics
- Backlog and failure handling
- Structured JSON result generation
- Designed for bulk processing of 1000+ student records

---

# 🛠 Tech Stack

- Python
- FastAPI
- PyMuPDF
- Selenium
- JSON
- Data Analytics

---

# 📂 Project Structure

```bash
src/
├── analytics/
├── api/
├── dashboard/
├── email/
├── parser/
├── utils/

data/
├── raw/
├── schema/

output/



📊 Current Functionalities

✅ PDF Parsing Engine

Extracts text from university result PDFs
Detects branch and semester automatically
Parses student information and subject details

✅ SGPA Calculation Engine
Dynamic SGPA calculation
Credit mapping using centralized master schema
Multi-branch support

✅ Analytics Engine
Average SGPA calculation
Topper detection
Rank list generation
Subject-wise difficulty analysis

✅ Error Handling
Invalid grade handling
Missing credit detection
Backlog/failure support

📈 Example Output
📊 Average SGPA: 7.79

🥇 Topper:
RISHITA JAIN - 9.26

🏆 Rank List:
1. RISHITA JAIN - 9.26
2. HARSHWARDHAN SINGH - 8.2
3. RAMKISHAN SINGH - 8.09


🔮 Planned Features
Admin dashboard for bulk processing
Student portal for self-result analysis
Excel integration for 1000+ students
Automated email system
Branch-wise analytics dashboard
Web-based PDF upload system
Interactive data visualizations

⚙️ Installation
Clone Repository
git clone https://github.com/aditya-swami-it/rtu-result-analysis-system.git
Move Into Project Folder
cd rtu-result-analysis-system

Install Dependencies
pip install -r requirements.txt
▶️ Run Project
python -m src.main
📁 Output

The system generates structured JSON result files for each student inside:

output/
🧠 System Workflow
PDF Result
    ↓
Text Extraction
    ↓
Subject Parsing
    ↓
Credit Mapping
    ↓
SGPA Calculation
    ↓
Analytics Generation
    ↓
Structured JSON Output


👨‍💻 Author
Aditya Swami

📌 Note

This project is designed as a scalable academic result intelligence platform capable of processing and analyzing large student datasets across multiple engineering branches and semesters.