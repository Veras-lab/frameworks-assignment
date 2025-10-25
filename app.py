import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- PAGE CONFIG ---
st.set_page_config(page_title="Student Performance Dashboard", layout="wide")

# --- LOAD DATA ---
@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\Users\ADMN\Downloads\Student scores.csv")
    df = df.dropna(subset=['hours_studied', 'exam_score'])
    df['study_efficiency'] = df['exam_score'] / df['hours_studied']
    df['attendance_group'] = pd.cut(
        df['attendance_percent'],
        bins=[0, 60, 80, 100],
        labels=['Low', 'Medium', 'High']
    )
    return df

df = load_data()

# --- SIDEBAR ---
st.sidebar.header("🎛️ Filters")
min_hours = st.sidebar.slider("Minimum Hours Studied", 0, int(df['hours_studied'].max()), 0)
attendance_filter = st.sidebar.multiselect(
    "Select Attendance Level", options=df['attendance_group'].unique(), default=df['attendance_group'].unique()
)
filtered_df = df[(df['hours_studied'] >= min_hours) & (df['attendance_group'].isin(attendance_filter))]

# --- PAGE TITLE ---
st.title("📚 Student Performance Analysis Dashboard")
st.markdown("Explore how study habits and attendance affect student exam performance.")

# --- DATA PREVIEW ---
st.subheader("📄 Data Overview")
st.dataframe(filtered_df.head(10))

# --- SCATTER PLOT ---
st.subheader("📘 Relationship Between Study Hours and Exam Scores")
fig1, ax1 = plt.subplots()
sns.scatterplot(data=filtered_df, x='hours_studied', y='exam_score', hue='attendance_group', palette='viridis', ax=ax1)
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
st.pyplot(fig1)

# --- HISTOGRAM ---
st.subheader("📊 Distribution of Exam Scores")
fig2, ax2 = plt.subplots()
sns.histplot(filtered_df['exam_score'], kde=True, bins=15, color='skyblue', ax=ax2)
st.pyplot(fig2)

# --- BAR CHART ---
st.subheader("🎯 Average Exam Score by Attendance Level")
fig3, ax3 = plt.subplots()
avg_scores = filtered_df.groupby('attendance_group', observed=False)['exam_score'].mean().reset_index()
sns.barplot(data=avg_scores, x='attendance_group', y='exam_score', palette='coolwarm', ax=ax3)
st.pyplot(fig3)

# --- LINE PLOT ---
st.subheader("📈 Study Efficiency vs Previous Scores")
fig4, ax4 = plt.subplots()
sns.lineplot(data=filtered_df.sort_values('previous_scores'),
             x='previous_scores', y='study_efficiency', marker='o', color='orange', ax=ax4)
st.pyplot(fig4)

# --- INSIGHTS ---
st.markdown("### 💡 Insights")
st.write("""
- Students who study more hours generally achieve higher scores.
- Attendance level positively correlates with exam performance.
- Some students with lower previous scores improved significantly due to higher study efficiency.
""")

st.success("✅ Dashboard ready! Adjust filters in the sidebar to explore the data.")
