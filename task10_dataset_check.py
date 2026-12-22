# Task 10: AI Dataset Preparation - Load & Validate 45 Academy FAQs
# Student: Dipak Nagraj Patil | Enrollment No: 2024016420
import pandas as pd

df = pd.read_csv("academy_faq_dataset.csv")
print("=== AI HELP DESK DATASET SUMMARY ===")
print("Total Rows:", len(df))
print("Columns:", list(df.columns))
print("Missing Values:", df.isnull().sum().to_dict())
print("Duplicate Questions:", df["question"].duplicated().sum())
print("\nCategory Distribution:")
print(df["category"].value_counts().to_string())
print("\nSample Question Lengths (words):")
q_lens = df["question"].str.split().str.len()
a_lens = df["answer"].str.split().str.len()
print(f"Avg Question Length: {q_lens.mean():.1f} words | Avg Answer Length: {a_lens.mean():.1f} words")
print("\nFirst 3 Records:")
print(df.head(3).to_string(index=False))
