# 📊 Data Processing Project (Assignment 1)

## 🔍 Objective
This project processes student data from an Excel file using Python, Pandas, and NumPy. It performs data analysis, filtering, and saves the processed results.

## 📁 Input File
- `students_data.xlsx` — Contains student details such as marks and grades

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- openpyxl
- logging

## ⚙️ Features
- Reads data from Excel file
- Displays basic dataset information
- Adds a new column: **Total marks**
- Filters students who failed (marks < 50)
- Calculates average marks grouped by Grade
- Saves processed data into a new Excel file
- Logs execution steps in a log file

## 📂 Project Structure

assignment1/
│
├── assignment1.py
├── students_data.xlsx
├── students_processed.xlsx
├── assignment1.log

## ▶️ How to Run

```bash
pip3 install pandas numpy openpyxl
python3 assignment1.py

Sample Output
Failed students list
Average marks by grade
New Excel file with total marks
📄 Output Files
students_processed.xlsx — Processed data with Total column
assignment1.log — Execution logs
💡 Key Learnings
Data processing using Pandas
Reading and writing Excel files
Data filtering and grouping
Logging in Python


