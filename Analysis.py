import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# PART 1;Load the dataset
# ✅ Opening the file full path
df = pd.read_csv(r"C:\Users\ADMN\Downloads\Student scores.csv")

# Display basic info
print("✅ File loaded successfully!\n")
print(df.info())
print("\nFirst 5 rows:\n", df.head())

# Check shape of the dataset
print("Shape of the dataset:", df.shape)

# Check data types and non-null values
print("\nDataset Info:")
print(df.info())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display summary statistics for numerical columns
print("\nSummary Statistics:")
print(df.describe())



# --- PART 2: DATA CLEANING & PREPARATION ---
import pandas as pd



# 1️⃣ Check for missing data
print("🔍 Missing Values Check:")
print(df.isnull().sum())

# 2️⃣ Handle missing data
# Drop any rows with missing critical data (like exam scores or study hours)
df = df.dropna(subset=['hours_studied', 'exam_score'])

# 3️⃣ Ensure numeric columns are the right data type
numeric_cols = ['hours_studied', 'sleep_hours', 'attendance_percent', 'previous_scores', 'exam_score']
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

# 4️⃣ Create a new column: study efficiency (exam_score per hour studied)
df['study_efficiency'] = df['exam_score'] / df['hours_studied']

# 5️⃣ Round values for neatness
df['study_efficiency'] = df['study_efficiency'].round(2)

# 6️⃣ Display summary after cleaning
print("\n✅ Data Cleaning Complete!")
print("\nData Types:")
print(df.dtypes)

print("\nDescriptive Statistics:")
print(df.describe())

print("\nPreview of Cleaned Data:")
print(df.head())



# --- PART 3: DATA ANALYSIS & VISUALIZATION ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: for Jupyter Notebook, uncomment this line
# %matplotlib inline

# Load your dataset
df = pd.read_csv(r"C:\Users\ADMN\Downloads\Student scores.csv")

# Clean data
df = df.dropna(subset=['hours_studied', 'exam_score'])
df['study_efficiency'] = df['exam_score'] / df['hours_studied']

# Create attendance groups for comparison
df['attendance_group'] = pd.cut(df['attendance_percent'],
                                bins=[0, 60, 80, 100],
                                labels=['Low', 'Medium', 'High'])

# ✅ Set global style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (8, 5)

# 1️⃣ Scatter Plot: Hours Studied vs Exam Score
plt.figure()
sns.scatterplot(data=df, x='hours_studied', y='exam_score', color='teal')
plt.title('📘 Relationship Between Study Hours and Exam Scores')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.tight_layout()
plt.savefig("scatter_hours_vs_scores.png")
plt.show()

# 2️⃣ Histogram: Distribution of Exam Scores
plt.figure()
sns.histplot(df['exam_score'], kde=True, color='skyblue', bins=15)
plt.title('📊 Distribution of Exam Scores')
plt.xlabel('Exam Score')
plt.ylabel('Number of Students')
plt.tight_layout()
plt.savefig("hist_exam_scores.png")
plt.show()

# 3️⃣ Bar Chart: Average Exam Score by Attendance Level
plt.figure()
avg_scores = df.groupby('attendance_group', observed=False)['exam_score'].mean().reset_index()
sns.barplot(data=avg_scores, x='attendance_group', y='exam_score', palette='viridis')
plt.title('🎯 Average Exam Score by Attendance Level')
plt.xlabel('Attendance Level')
plt.ylabel('Average Exam Score')
plt.tight_layout()
plt.savefig("bar_attendance_vs_scores.png")
plt.show()

# 4️⃣ Line Plot: Study Efficiency vs Previous Scores
plt.figure()
sns.lineplot(data=df.sort_values('previous_scores'),
             x='previous_scores', y='study_efficiency',
             marker='o', color='orange')
plt.title('📈 Study Efficiency vs Previous Scores')
plt.xlabel('Previous Scores')
plt.ylabel('Study Efficiency')
plt.tight_layout()
plt.savefig("line_efficiency_vs_previous.png")
plt.show()

print("✅ All visualizations created and saved successfully!")
