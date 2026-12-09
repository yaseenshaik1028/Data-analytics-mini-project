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