# Task 9: Data Visualization with Matplotlib
# Student: Dipak Nagraj Patil | Enrollment No: 2024016420
import matplotlib.pyplot as plt
import numpy as np

# Consistent Leaf Drive IT Solution color palette
EMERALD = "#146C43"
TEAL = "#1F7A8C"
SAGE = "#52B788"
SLATE = "#334155"
AMBER = "#D97706"
BLUE = "#2563EB"
LIGHT_BG = "#F8FAFC"

plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.edgecolor'] = '#CBD5E1'
plt.rcParams['axes.linewidth'] = 0.8

# 1. Bar Chart: Academy Student Inquiries by Category
categories = ["Courses", "Admission", "Fees", "Timings", "Certificates", "General"]
counts = [10, 8, 8, 7, 7, 5]
colors_bar = [EMERALD, "#198754", TEAL, SAGE, AMBER, SLATE]

fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
fig.patch.set_facecolor('white')
ax.set_facecolor(LIGHT_BG)
bars = ax.bar(categories, counts, color=colors_bar, width=0.58, edgecolor='white', linewidth=1.2)
for bar, val in zip(bars, counts):
    ax.text(bar.get_x() + bar.get_width()/2, val + 0.25, str(val),
            ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#1E293B')
ax.set_title("Academy FAQ Dataset: Questions per Category (Total = 45)", fontsize=12, fontweight='bold', color='#0F5132', pad=12)
ax.set_xlabel("Inquiry Category", fontsize=10, fontweight='bold', color=SLATE)
ax.set_ylabel("Number of FAQ Entries", fontsize=10, fontweight='bold', color=SLATE)
ax.set_ylim(0, 12.2)
ax.grid(axis='y', linestyle='--', alpha=0.45, color='#94A3B8')
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig("task9_bar_chart.png", dpi=200, bbox_inches='tight')
plt.close()

# 2. Pie Chart: Student Support Query Channel Distribution
channels = ["Email Support", "Helpdesk Chatbot", "WhatsApp Group", "Portal Form"]
shares = [38, 32, 18, 12]
pie_colors = [EMERALD, SAGE, TEAL, "#94A3B8"]
explode = (0.04, 0.06, 0, 0)

fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=200)
fig.patch.set_facecolor('white')
wedges, texts, autotexts = ax.pie(
    shares, labels=channels, autopct="%1.0f%%", startangle=140,
    colors=pie_colors, explode=explode, pctdistance=0.72,
    wedgeprops=dict(edgecolor='white', linewidth=1.8),
    textprops=dict(fontsize=9.5, color='#1E293B')
)
for at in autotexts:
    at.set_color('white')
    at.set_fontweight('bold')
    at.set_fontsize(9.5)
ax.set_title("Illustrative Student Query Share by Channel", fontsize=12, fontweight='bold', color='#0F5132', pad=10)
plt.tight_layout()
plt.savefig("task9_pie_chart.png", dpi=200, bbox_inches='tight')
plt.close()

# 3. Line Graph: Monthly Helpdesk Query Volume (2026)
months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
total_queries = [145, 190, 235, 210, 280, 320]
resolved_auto = [42, 68, 105, 122, 186, 245]

fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
fig.patch.set_facecolor('white')
ax.set_facecolor(LIGHT_BG)
ax.plot(months, total_queries, marker='o', linewidth=2.4, markersize=7, color=SLATE, label="Total Student Queries")
ax.plot(months, resolved_auto, marker='s', linewidth=2.4, markersize=6.5, color=EMERALD, label="Auto-Resolved via Chatbot")
ax.fill_between(months, resolved_auto, alpha=0.14, color=EMERALD)
for x, y in zip(months, total_queries):
    ax.text(x, y + 8, str(y), ha='center', fontsize=8.5, color=SLATE, fontweight='bold')
for x, y in zip(months, resolved_auto):
    ax.text(x, y - 18, str(y), ha='center', fontsize=8.5, color='#0F5132', fontweight='bold')
ax.set_title("Illustrative Monthly Helpdesk Volume vs. Chatbot Resolution (2026)", fontsize=11.5, fontweight='bold', color='#0F5132', pad=12)
ax.set_xlabel("Month (2026)", fontsize=10, fontweight='bold', color=SLATE)
ax.set_ylabel("Number of Queries", fontsize=10, fontweight='bold', color=SLATE)
ax.set_ylim(0, 370)
ax.grid(True, linestyle='--', alpha=0.45, color='#94A3B8')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='#CBD5E1', fontsize=9)
plt.tight_layout()
plt.savefig("task9_line_graph.png", dpi=200, bbox_inches='tight')
plt.close()

print("Generated successfully:")
print("1. task9_bar_chart.png (6 categories, total = 45 FAQs)")
print("2. task9_pie_chart.png (4 support channels, sum = 100%)")
print("3. task9_line_graph.png (6 months Jul-Dec 2026 illustrative trend)")
print(f"Latest Month Chatbot Resolution Rate: {resolved_auto[-1]/total_queries[-1]*100:.1f}%")
