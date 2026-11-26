# School Attendance Dashboard (Streamlit)

A mobile-friendly Streamlit web application built for a  school principal. Instead of opening Excel every morning, the principal can open this dashboard on their phone or laptop to instantly monitor overall attendance, spot declining classes, and view attendance trends.

## Features
- **Key Metrics:** Instantly see the overall attendance rate, the best-attending class, and the worst-attending class.
- **Interactive Date Filter:** A sidebar slider to select any date range (e.g., "Term 1" or "Last 30 days").
- **Trend Chart:** A multi-line chart showing the daily attendance rate for each class. It helps the principal see if a specific class is declining.
- **Raw Data View:** An expander to view the underlying daily records.

## The Expected CSV Format
To use this app with real data, the CSV file must be named `attendance.csv` and contain the following four columns:
1. `date`: The date of the record (format: YYYY-MM-DD).
2. `class_name`: The name of the class (e.g., "Form 1", "Grade 5").
3. `students_present`: The number of students who attended that day.
4. `students_total`: The total number of students enrolled in that class.

**Example:**
```csv
date,class_name,students_present,students_total
2026-01-08,Grade 1,32,35
2026-01-08,Grade 2,28,30
```
## How to Run
1. Clone this repository.
2. Create a virtual environment and install the requirements:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate

    python -m pip install streamlit pandas matplotlib
    ```
3. Run the app:
    ```
    python -m streamlit run app.py
    ```
4. The app will open in the browser at `http:localhost:8501`
