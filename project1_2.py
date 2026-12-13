import numpy as np
import pandas as pd

# load the students marks csv file
df = pd.read_csv('students_marks.csv')

marks_array = df[['Maths', 'Science', 'English']].to_numpy()

total_marks = np.sum(marks_array, axis=1)
avg_marks = np.round(np.mean(marks_array, axis=1),2)

results = np.where(avg_marks >= 40, 'Pass', 'Fail')


def assign_grade(avg):
    if avg >= 85:
        return 'A'
    elif avg >= 60:
        return 'B'
    elif avg >= 40:
        return 'C'
    else:
        return 'F'

df['Total'] = total_marks
df['Avg'] = avg_marks
df['Result'] = results
df['Grade'] = df['Avg'].apply(assign_grade)

final_report = df.sort_values(by = 'Total', ascending=False).reset_index(drop=True)
final_report.insert(0, 'Rank', range(1, len(final_report)+1))


print("___ THESE IS THE FINAL REPORT ___")
print(final_report)
