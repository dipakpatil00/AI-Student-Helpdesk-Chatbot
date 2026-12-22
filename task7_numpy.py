# Task 7: NumPy - Arrays, Indexing, Math Operations & Filtering
# Student: Dipak Nagraj Patil | Enrollment No: 2024016420
import numpy as np

print("=== 1. ARRAY CREATION & ATTRIBUTES ===")
scores_1d = np.array([78, 85, 92, 66, 88, 74, 95, 81])
marks_2d = np.array([
    [82, 79, 91],
    [74, 88, 85],
    [90, 93, 87],
    [65, 72, 68]
])
print("1D Array:", scores_1d)
print("Shape:", scores_1d.shape, "| Dims:", scores_1d.ndim, "| Dtype:", scores_1d.dtype)
print("2D Matrix (4 Students x 3 Subjects):\n", marks_2d)
print("2D Shape:", marks_2d.shape)
print("Zeros (2x3):\n", np.zeros((2, 3), dtype=int))
print("Arange (0 to 20 step 5):", np.arange(0, 25, 5))

print("\n=== 2. INDEXING & SLICING ===")
print("First score:", scores_1d[0], "| Last score:", scores_1d[-1])
print("Scores [1:5]:", scores_1d[1:5])
print("Row 2, Col 1 of marks_2d:", marks_2d[2, 1])
print("Column 2 (All Students):", marks_2d[:, 2])
print("Sub-matrix (first 2 rows, last 2 cols):\n", marks_2d[:2, 1:])

print("\n=== 3. MATHEMATICAL & STATISTICAL OPERATIONS ===")
print("Add 5 bonus marks:", scores_1d + 5)
print("Mean:", round(float(np.mean(scores_1d)), 2))
print("Median:", float(np.median(scores_1d)))
print("Min / Max:", int(np.min(scores_1d)), "/", int(np.max(scores_1d)))
print("Std Deviation:", round(float(np.std(scores_1d)), 2))
print("Subject-wise Average (axis=0):", np.round(np.mean(marks_2d, axis=0), 2))
print("Student-wise Total (axis=1):", np.sum(marks_2d, axis=1))

# Vectorized dot product (Similarity preview for NLP)
vec_a = np.array([1, 2, 3])
vec_b = np.array([4, 5, 6])
print("Dot Product (vec_a . vec_b):", int(np.dot(vec_a, vec_b)))

print("\n=== 4. BOOLEAN FILTERING & RESHAPING ===")
high_scores = scores_1d[scores_1d >= 85]
mid_scores = scores_1d[(scores_1d >= 70) & (scores_1d < 85)]
print("High Scores (>= 85):", high_scores)
print("Mid Scores (70 - 84):", mid_scores)
print("Pass/Fail Labels (>= 75):", np.where(scores_1d >= 75, "Pass", "Review"))
print("Reshaped (2x4):\n", scores_1d.reshape(2, 4))
