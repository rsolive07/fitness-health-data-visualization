import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Fitness & Health Data Visualization", layout="wide")
st.title("Fitness and Health Data Visualization")
st.caption("Educational demo using synthetic sample data (not medical advice).")

data = {
    "Date": pd.date_range("2026-01-01", periods=20, freq="D"),
    "Steps": [
        4200, 6100, 7500, 5300, 8900, 10200, 6800, 7200, 9500, 11000,
        8400, 5600, 7800, 9900, 12000, 8700, 6500, 10500, 9200, 11500,
    ],
    "Sleep_Hours": [
        6.2, 7.1, 7.5, 6.8, 8.0, 7.8, 6.5, 7.2, 7.7, 8.1,
        7.4, 6.3, 7.0, 7.6, 8.2, 7.3, 6.7, 7.9, 7.5, 8.0,
    ],
    "Calories_Burned": [
        180, 240, 310, 210, 360, 420, 260, 290, 390, 450,
        340, 220, 300, 410, 490, 350, 250, 430, 380, 460,
    ],
    "Workout_Minutes": [
        20, 30, 40, 25, 45, 50, 30, 35, 45, 55,
        40, 20, 35, 50, 60, 40, 25, 55, 45, 60,
    ],
    "Resting_Heart_Rate": [
        78, 76, 74, 77, 72, 71, 79, 75, 73, 70,
        72, 80, 76, 72, 69, 73, 78, 70, 72, 68,
    ],
}

df = pd.DataFrame(data)
df["Day"] = df["Date"].dt.day_name()
df["Week"] = ((df["Date"].dt.day - 1) // 7) + 1

c1, c2, c3, c4 = st.columns(4)
c1.metric("Avg Steps", round(df["Steps"].mean(), 1))
c2.metric("Avg Sleep (hrs)", round(df["Sleep_Hours"].mean(), 2))
c3.metric("Avg Workout (min)", round(df["Workout_Minutes"].mean(), 1))
c4.metric("Avg Resting HR", round(df["Resting_Heart_Rate"].mean(), 1))

st.dataframe(df, use_container_width=True)

# 1. Daily step count
fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(df["Date"].dt.strftime("%d Jan"), df["Steps"])
ax.set_title("Daily Step Count")
ax.set_ylabel("Steps")
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# 2. Sleep duration
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(df["Date"].dt.strftime("%d Jan"), df["Sleep_Hours"], marker="o")
ax.set_title("Daily Sleep Duration")
ax.set_ylabel("Sleep Hours")
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# 3. Calories burned
fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(df["Date"].dt.strftime("%d Jan"), df["Calories_Burned"])
ax.set_title("Daily Calories Burned (Sample Estimates)")
ax.set_ylabel("Calories")
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# 4. Workout duration
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(df["Date"].dt.strftime("%d Jan"), df["Workout_Minutes"], marker="o")
ax.set_title("Daily Workout Duration")
ax.set_ylabel("Workout Minutes")
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# 5. Correlation heatmap
cols = ["Steps", "Sleep_Hours", "Calories_Burned", "Workout_Minutes", "Resting_Heart_Rate"]
corr = df[cols].corr()
fig, ax = plt.subplots(figsize=(8, 5))
im = ax.imshow(corr.values, vmin=-1, vmax=1, aspect="auto")
plt.colorbar(im, ax=ax, label="Correlation")
ax.set_xticks(range(len(cols)))
ax.set_xticklabels(cols, rotation=35, ha="right")
ax.set_yticks(range(len(cols)))
ax.set_yticklabels(cols)
ax.set_title("Fitness Data Correlation Matrix")
for i in range(len(cols)):
    for j in range(len(cols)):
        ax.text(j, i, round(corr.iloc[i, j], 2), ha="center", va="center")
plt.tight_layout()
st.pyplot(fig)

# 6. Weekly average steps
weekly_steps = df.groupby("Week")["Steps"].mean()
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(weekly_steps.index.astype(str), weekly_steps.values)
ax.set_title("Average Steps by Week")
ax.set_xlabel("Week")
ax.set_ylabel("Average Steps")
plt.tight_layout()
st.pyplot(fig)

# 7. Workout vs calories
fig, ax = plt.subplots(figsize=(8, 4))
ax.scatter(df["Workout_Minutes"], df["Calories_Burned"])
ax.set_title("Workout Duration vs Calories Burned")
ax.set_xlabel("Workout Minutes")
ax.set_ylabel("Calories (Sample Estimates)")
plt.tight_layout()
st.pyplot(fig)
