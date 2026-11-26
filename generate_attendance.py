'''
A school principal in Nakuru wants to monitor student attendance without opening Excel every morning. 
She wants a web page she can open on her phone or laptop showing: 
overall attendance rate, attendance by class, and a chart of the last 30 days;
so she can spot if a class is declining.

Build a Streamlit app that loads a CSV of daily attendance records (date, class_name, students_present, students_total). 
Show three metrics at the top: overall rate, best-attending class, worst-attending class.
Add a slider to filter the date range. 
Show a line chart of attendance rate over the selected range, one line per class. 
Use a realistic sample CSV with at least 8 weeks of data across 5 classes.

Push to GitHub including your sample CSV. 
README explains how to run it and what CSV format it expects.
'''
import pandas as pd
import numpy as np
from datetime import timedelta

def generate_data():
    np.random.seed(42)
    
    classes = ["Grade 1", "Grade 2", "Grade 3", "Grade 4", "Grade 5", "Grade 6"]
    start_date = pd.Timestamp("2026-04-20") # A Monday
    
    rows = []
    # Generate 56 days of data (8 weeks)
    for day in range(56):
        current_date = start_date + timedelta(days=day)
        
        # Skip weekends (schools don't have regular attendance on weekends)
        if current_date.weekday() >= 5:
            continue
            
        for class_name in classes:
            # Simulate a base attendance rate of ~85-95%
            base_rate = np.random.uniform(0.92, 0.96)
            
            # Add a "declining" trend for Form 3 to simulate a problem class
            if class_name == "Grade 3":
                base_rate -= (day * 0.001) # Slowly gets worse
            
            # Add some random daily noise
            rate = np.clip(base_rate + np.random.normal(0, 0.03), 0.5, 1.0)
            
            total = np.random.randint(30, 45)
            present = int(total * rate)
            
            rows.append({
                "date": current_date.strftime("%Y-%m-%d"),
                "class_name": class_name,
                "students_present": present,
                "students_total": total
            })
    
    df = pd.DataFrame(rows)
    df.to_csv("attendance.csv", index=False)
    print(f"✅ Generated {len(df)} rows of attendance data.")
    print("Preview:")
    print(df.head(6))

if __name__ == "__main__":
    generate_data()