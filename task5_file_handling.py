# Task 5: File Handling & Exception Handling
# Student: Dipak Nagraj Patil | Enrollment No: 2024016420
import csv

# --- 1. Writing and Reading a TXT File ---
print("=== 1. TXT FILE HANDLING ===")
txt_file = "student_notes.txt"
lines = [
    "AI Student Helpdesk Chatbot - Task Log\n",
    "Student: Dipak Nagraj Patil\n",
    "Enrollment No: 2024016420\n",
    "Phase 1: AI & Python Fundamentals Completed\n"
]
with open(txt_file, "w", encoding="utf-8") as f:
    f.writelines(lines)

# Append an extra line
with open(txt_file, "a", encoding="utf-8") as f:
    f.write("Status: TXT Read/Write/Append Verified\n")

# Read full file content
with open(txt_file, "r", encoding="utf-8") as f:
    content = f.read()
print(content.strip())

# --- 2. Writing and Reading a CSV File ---
print("\n=== 2. CSV FILE HANDLING ===")
csv_file = "helpdesk_sample_faqs.csv"
faq_rows = [
    ["id", "category", "question", "answer"],
    [1, "courses", "Which AI course is offered?", "We offer Python, ML, NLP, and Streamlit internship tracks."],
    [2, "fees", "Is the internship free?", "Please check your offer letter for batch-specific fee details."],
    [3, "timings", "What are helpdesk hours?", "Monday to Saturday, 9:30 AM to 6:30 PM IST."],
    [4, "certificates", "When do I get my certificate?", "After completing all 30 tasks and final submission."]
]
with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(faq_rows)

with open(csv_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"[{row['id']}] ({row['category'].upper()}) Q: {row['question']} -> A: {row['answer']}")

# --- 3. Exception Handling (try / except / else / finally) ---
print("\n=== 3. EXCEPTION HANDLING ===")
def safe_read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' was not found. Please check the file path.")
    except PermissionError:
        print(f"Error: Permission denied for '{filename}'.")
    else:
        print(f"Success: Read {len(data)} characters from '{filename}'.")
    finally:
        print(f"Closed check for '{filename}'.")

safe_read_file("missing_file.txt")
safe_read_file(txt_file)

# Division / Value error handling
try:
    total_queries = 120
    divisor = 0
    avg = total_queries / divisor
except ZeroDivisionError as e:
    print(f"Handled ZeroDivisionError: {e}")
