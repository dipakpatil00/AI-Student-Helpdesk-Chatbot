# Task 8: Pandas - CSV Reading, Filtering, Row/Col Management & Missing Values
# Student: Dipak Nagraj Patil | Enrollment No: 2024016420
import pandas as pd
import numpy as np

# Step 1: Create a realistic academy student inquiries CSV with missing values
raw_data = pd.DataFrame({
    "Inquiry_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Student_Name": ["Aarav", "Priya", "Rohan", "Sneha", "Karan", "Neha", "Dev", "Anjali", "Vikram", "Pooja"],
    "Category": ["Fees", "Courses", "Admission", "Timings", "Certificates", "Fees", "Courses", "Admission", "Timings", "Fees"],
    "Response_Time_Min": [4, 2, 8, np.nan, 5, 6, 3, np.nan, 4, 7],
    "Satisfaction_Score": [4.5, 5.0, 3.8, 4.2, np.nan, 4.0, 4.8, 3.5, 4.6, 4.1],
    "Resolved": ["Yes", "Yes", "No", "Yes", "Yes", "Yes", "Yes", "No", "Yes", "Yes"]
})
raw_data.to_csv("student_inquiries.csv", index=False)

# Step 2: Read CSV and inspect
df = pd.read_csv("student_inquiries.csv")
print("=== 1. DATA OVERVIEW ===")
print("Shape (Rows, Columns):", df.shape)
print("First 5 Rows:")
print(df.head().to_string(index=False))

print("\n=== 2. MISSING VALUES CHECK & HANDLING ===")
print("Missing counts BEFORE cleaning:")
print(df.isnull().sum().to_string())

df["Response_Time_Min"] = df["Response_Time_Min"].fillna(df["Response_Time_Min"].median())
df["Satisfaction_Score"] = df["Satisfaction_Score"].fillna(round(df["Satisfaction_Score"].mean(), 2))

print("\nMissing counts AFTER imputation:")
print(df.isnull().sum().to_string())

print("\n=== 3. COLUMN & ROW MANAGEMENT ===")
df["Priority"] = np.where(df["Response_Time_Min"] >= 6, "High", "Normal")
new_row = pd.DataFrame([{
    "Inquiry_ID": 111, "Student_Name": "Meera", "Category": "Certificates",
    "Response_Time_Min": 3.0, "Satisfaction_Score": 4.9, "Resolved": "Yes", "Priority": "Normal"
}])
df = pd.concat([df, new_row], ignore_index=True)
print("Added 'Priority' column and Inquiry_ID 111. New shape:", df.shape)

# Rename column example and drop temp copy demo
df_clean = df.rename(columns={"Response_Time_Min": "Resp_Min"})

print("\n=== 4. FILTERING & GROUPING ===")
unresolved = df_clean[df_clean["Resolved"] == "No"]
print("Unresolved Inquiries:")
print(unresolved[["Inquiry_ID", "Student_Name", "Category", "Resp_Min"]].to_string(index=False))

fast_fees = df_clean[(df_clean["Category"] == "Fees") & (df_clean["Resp_Min"] <= 6)]
print("\nFees Inquiries Resolved in <= 6 min:")
print(fast_fees[["Inquiry_ID", "Student_Name", "Resp_Min", "Satisfaction_Score"]].to_string(index=False))

print("\nCategory-wise Summary (Count & Avg Satisfaction):")
summary = df_clean.groupby("Category").agg(
    Total_Inquiries=("Inquiry_ID", "count"),
    Avg_Response_Min=("Resp_Min", "mean"),
    Avg_Rating=("Satisfaction_Score", "mean")
).round(2)
print(summary.to_string())

df_clean.to_csv("student_inquiries_cleaned.csv", index=False)
print("\nSaved cleaned dataset to student_inquiries_cleaned.csv")
