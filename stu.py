import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Dataset
# -------------------------------
data = {
    'Attendance': [80, 85, 90, 70, 60, 95, 88],
    'Assignments': [75, 80, 85, 60, 55, 90, 87],
    'Internal': [70, 78, 88, 65, 50, 92, 85],
    'Final': [72, 80, 90, 68, 55, 95, 88]
}

df = pd.DataFrame(data)

# -------------------------------
# 1. Descriptive Statistics
# -------------------------------
print("Descriptive Statistics:\n")
print(df.describe())

# -------------------------------
# 2. Correlation Matrix
# -------------------------------
print("\nCorrelation Matrix:\n")
print(df.corr())

# -------------------------------
# 3. Scatter Plot (Attendance vs Final)
# -------------------------------
plt.figure()
plt.scatter(df['Attendance'], df['Final'])
plt.xlabel("Attendance")
plt.ylabel("Final Marks")
plt.title("Attendance vs Final Marks")
plt.show()

# -------------------------------
# 4. Histogram (Final Marks)
# -------------------------------
plt.figure()
plt.hist(df['Final'])
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Distribution of Final Marks")
plt.show()

# -------------------------------
# 5. Box Plot (All Features)
# -------------------------------
plt.figure()
sns.boxplot(data=df)
plt.title("Box Plot of Student Performance")
plt.show()