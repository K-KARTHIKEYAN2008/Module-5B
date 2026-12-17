import pandas as pd

student_data1 = pd.DataFrame({
    'student_id': ['S1', 'S2', 'S3'],
    'name': ['Arun', 'Bala', 'Chitra'],
    'marks': [85, 90, 78]
})
student_data2 = pd.DataFrame({
    'student_id': ['S4', 'S5', 'S6'],
    'name': ['Divya', 'Ezhil', 'Farhan'],
    'marks': [88, 92, 80]
})
result = pd.concat([student_data1, student_data2], axis=0)
print(result)
