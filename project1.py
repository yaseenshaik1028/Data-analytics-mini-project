import numpy as np
import pandas as pd

#Python: List of student names
students = ['Ravi', 'Priya', 'Kiran', 'Anjali', 'Suresh', 'Divya']

#Python: Dictionary holding marks for 3 subjects
marks_dict = {
    'Maths': [85, 92, 45, 78, 30, 88],
    'Science': [79, 95, 52, 84, 41, 90],
    'English': [88, 89, 60, 76, 38, 85]
}

#Create DataFrame from dictionary
df = pd.DataFrame(marks_dict)

#Insert 'Name' at the first position (index 0)
df.insert(0, 'Name', students)
print(df)


#Extract only the marks columns as a 2D NumPy array
marks_array = df[['Maths', 'Science', 'English']].to_numpy()

# Row-wise sum and mean (axis=1 means across columns for each student)
total_marks = np.sum(marks_array, axis=1)
avg_marks = np.round(np.mean(marks_array, axis=1),2)

# Excel-style IF condition using np.where() -> Pass if average >= 40
result_status = np.where(avg_marks >= 40,'pass', 'fail')

def assign_grade(avg):
    if avg >= 85:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "F"

# Pandas: Add all calculated arrays as new columns
df['Total'] = total_marks
df['Average'] = avg_marks
df['Result'] = result_status
df['Grade'] = df['Average'].apply(assign_grade)  # Applying Python function to Pandas column

# Pandas: Sort students by Total marks (Highest to Lowest)
final_report = df.sort_values(by='Total', ascending=False).reset_index(drop=True)

print("\n--- Final Student Report ---")
print(final_report)

    




