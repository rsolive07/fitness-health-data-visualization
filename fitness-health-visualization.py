import pandas as pd
import matplotlib.pyplot as plt

# FITNESS AND HEALTH DATA VISUALIZATION USING PYTHON
# Educational project using synthetic sample data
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

# Save dataset
df.to_csv("fitness_health_dataset.csv", index=False)

# Basic summary
print("FITNESS AND HEALTH DATA VISUALIZATION")
print("Total records:", len(df))
print("Average daily steps:", round(df["Steps"].mean(), 2))
print("Average sleep hours:", round(df["Sleep_Hours"].mean(), 2))
print("Average workout minutes:", round(df["Workout_Minutes"].mean(), 2))
print("Average sample calories:", round(df["Calories_Burned"].mean(), 2))
print("Average resting heart rate:", round(df["Resting_Heart_Rate"].mean(), 2))

# 1. Daily step count
plt.figure(figsize=(9, 5))
plt.bar(df["Date"].dt.strftime("%d Jan"), df["Steps"])
plt.title("Daily Step Count")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Sleep duration
plt.figure(figsize=(9, 5))
plt.plot(df["Date"].dt.strftime("%d Jan"), df["Sleep_Hours"], marker="o")
plt.title("Daily Sleep Duration")
plt.xlabel("Date")
plt.ylabel("Sleep Hours")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Calories burned
plt.figure(figsize=(9, 5))
plt.bar(df["Date"].dt.strftime("%d Jan"), df["Calories_Burned"])
plt.title("Daily Calories Burned (Sample Estimates)")
plt.xlabel("Date")
plt.ylabel("Calories")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4. Workout duration
plt.figure(figsize=(9, 5))
plt.plot(df["Date"].dt.strftime("%d Jan"), df["Workout_Minutes"], marker="o")
plt.title("Daily Workout Duration")
plt.xlabel("Date")
plt.ylabel("Workout Minutes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. Correlation heatmap using Matplotlib
columns = [
    "Steps", "Sleep_Hours", "Calories_Burned",
    "Workout_Minutes", "Resting_Heart_Rate",
]
corr = df[columns].corr()
plt.figure(figsize=(8, 5))
plt.imshow(corr.values, vmin=-1, vmax=1, aspect="auto")
plt.colorbar(label="Correlation")
plt.xticks(range(len(columns)), columns, rotation=35, ha="right")
plt.yticks(range(len(columns)), columns)
plt.title("Fitness Data Correlation Matrix")
for i in range(len(columns)):
    for j in range(len(columns)):
        plt.text(j, i, round(corr.iloc[i, j], 2), ha="center", va="center")
plt.tight_layout()
plt.show()

# 6. Weekly average steps
weekly_steps = df.groupby("Week")["Steps"].mean()
plt.figure(figsize=(8, 5))
plt.bar(weekly_steps.index.astype(str), weekly_steps.values)
plt.title("Average Steps by Week")
plt.xlabel("Week")
plt.ylabel("Average Steps")
plt.tight_layout()
plt.show()

# 7. Workout duration vs calories
plt.figure(figsize=(8, 5))
plt.scatter(df["Workout_Minutes"], df["Calories_Burned"])
plt.title("Workout Duration vs Calories Burned")
plt.xlabel("Workout Minutes")
plt.ylabel("Calories (Sample Estimates)")
plt.tight_layout()
plt.show()

print("Fitness and Health Data Analysis Completed!")