import pandas as pd
import numpy as np
import logging

# Logging setup
logging.basicConfig(
    filename="assignment1.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

print("🚀 Assignment 1 Started")
logging.info("Assignment 1 Started")

# Read Excel file
df = pd.read_excel("students_data.xlsx")

print("✅ File loaded")
logging.info("File loaded successfully")

# Show basic info
print(df.head())

# Add Total column
df["Total"] = df["Math"] + df["Science"] + df["English"]

print("✅ Total column added")
logging.info("Total column added")

# Find students who failed (<50)
failed = df[(df["Math"] < 50) | (df["Science"] < 50) | (df["English"] < 50)]

print("\n❌ Failed Students:")
print(failed)

logging.warning(f"{len(failed)} students failed")

# Group by Grade (average marks)
grouped = df.groupby("Grade")[["Math", "Science", "English"]].mean()

print("\n📊 Average Marks by Grade:")
print(grouped)

logging.info("Grouped data calculated")

# Save new file
df.to_excel("students_processed.xlsx", index=False)

print("\n✅ File saved: students_processed.xlsx")
logging.info("File saved")

print("🎉 Assignment Completed")