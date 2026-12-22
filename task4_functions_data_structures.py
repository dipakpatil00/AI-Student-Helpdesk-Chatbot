# Task 4: Functions and Data Structures
# Student: Dipak Nagraj Patil | Enrollment No: 2024016420

# --- 1. Functions (Reusable logic for Helpdesk Chatbot) ---
def greet_student(name, course="AI & Python Internship"):
    """Return a personalized greeting message."""
    return f"Welcome {name}! You are enrolled in the {course}."

def calculate_percentage(obtained, total=500):
    """Calculate percentage and return rounded score with grade."""
    pct = round((obtained / total) * 100, 2)
    if pct >= 85:
        grade = "A+"
    elif pct >= 70:
        grade = "A"
    elif pct >= 55:
        grade = "B"
    else:
        grade = "C"
    return pct, grade

print("=== 1. FUNCTIONS ===")
print(greet_student("Dipak Patil"))
print(greet_student("Rohan Sharma", "Web Development Track"))
score, grade = calculate_percentage(432, 500)
print(f"Student Score: {score}% | Grade: {grade}")

# --- 2. Lists (Ordered, Mutable) ---
print("\n=== 2. LISTS ===")
topics = ["Python", "NumPy", "Pandas", "Matplotlib"]
topics.append("Scikit-learn")
topics.insert(1, "Git & GitHub")
print("Internship Topics:", topics)
print("First 3 Topics:", topics[:3])
topics.remove("Git & GitHub")
print("After removing Git & GitHub:", topics)
print("Total Topics:", len(topics))

# --- 3. Tuples (Ordered, Immutable) ---
print("\n=== 3. TUPLES ===")
office_hours = ("Monday - Saturday", "09:30 AM", "06:30 PM")
days, start_time, end_time = office_hours  # Tuple unpacking
print(f"Helpdesk Active: {days} ({start_time} to {end_time})")
print("Tuple Element at index 1:", office_hours[1])

# --- 4. Dictionaries (Key-Value Pairs) ---
print("\n=== 4. DICTIONARIES ===")
student = {
    "name": "Dipak Nagraj Patil",
    "enrollment": "2024016420",
    "track": "AI Student Helpdesk Chatbot",
    "completed_tasks": 3
}
student["completed_tasks"] = 4
student["status"] = "Active"
print("Student Profile:")
for key, value in student.items():
    print(f"  {key}: {value}")
print("Safe lookup (.get):", student.get("phone", "Not Provided"))

# --- 5. Sets (Unordered, Unique Elements) ---
print("\n=== 5. SETS ===")
query_tags_day1 = {"fees", "courses", "admission", "fees", "timings"}
query_tags_day2 = {"courses", "certificates", "placements", "timings"}
print("Unique Day 1 Tags:", sorted(query_tags_day1))
print("Common Tags (Intersection):", sorted(query_tags_day1 & query_tags_day2))
print("All Tags (Union):", sorted(query_tags_day1 | query_tags_day2))
print("Only Day 1 (Difference):", sorted(query_tags_day1 - query_tags_day2))
