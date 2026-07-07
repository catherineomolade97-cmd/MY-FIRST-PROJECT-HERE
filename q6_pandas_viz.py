"""
DTS 216 - Python for Data Science
Question 6: String Manipulation & Visualization
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # so plots save to file without needing a display
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# Sample dataset (created since no dataset was provided)
# ---------------------------------------------------------
data = {
    "Name": ["JOHN DOE", "MARY JANE", "PETER OKON", "ADA EZE", "SAM BELLO"],
    "Email": [
        "john.doe@gmail.com",
        "mary.jane@yahoo.com",
        "peter.okon@fuoye.edu.ng",
        "ada.eze@outlook.com",
        "sam.bello@gmail.com",
    ],
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Marks": [65, 72, 58, 90, 81],
    "Math_Score": [70, 85, 60, 95, 78],
    "Science_Score": [68, 80, 65, 92, 74],
}
df = pd.DataFrame(data)
print("Sample dataset:\n", df)

# ---------------------------------------------------------
# Pandas string functions
# ---------------------------------------------------------
print("\n" + "=" * 50)
print("STRING FUNCTIONS")
print("=" * 50)

# Convert all names to lowercase
df["Name_lower"] = df["Name"].str.lower()
print("\nNames converted to lowercase:")
print(df[["Name", "Name_lower"]])

# Extract domain names from email addresses
df["Email_domain"] = df["Email"].str.split("@").str[1]
print("\nExtracted email domains:")
print(df[["Email", "Email_domain"]])

# ---------------------------------------------------------
# Visualization
# ---------------------------------------------------------

# Line plot: marks over time (months)
plt.figure(figsize=(7, 5))
plt.plot(df["Month"], df["Marks"], marker="o", color="steelblue")
plt.title("Student Marks Over Time")
plt.xlabel("Month")
plt.ylabel("Marks")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("plot_line_marks_over_time.png", dpi=150)
plt.close()

# Histogram: distribution of marks
plt.figure(figsize=(7, 5))
plt.hist(df["Marks"], bins=5, color="mediumseagreen", edgecolor="black")
plt.title("Histogram of Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("plot_histogram_marks.png", dpi=150)
plt.close()

# Scatter plot: math vs science scores
plt.figure(figsize=(7, 5))
plt.scatter(df["Math_Score"], df["Science_Score"], color="darkorange")
plt.title("Math vs Science Scores")
plt.xlabel("Math Score")
plt.ylabel("Science Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("plot_scatter_math_vs_science.png", dpi=150)
plt.close()

print("\nAll three plots have been saved as PNG files:")
print(" - plot_line_marks_over_time.png")
print(" - plot_histogram_marks.png")
print(" - plot_scatter_math_vs_science.png")
