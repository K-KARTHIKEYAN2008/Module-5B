# 🧪 Pandas Program: Join Two DataFrames Along Rows

## 🎯 AIM

To write a Python program using Pandas to **join two DataFrames along rows** (row-wise concatenation) and assign all data to a new DataFrame.

---

## 🧠 ALGORITHM

1. **Import Libraries**: Import the `pandas` library.
2. **Create First DataFrame**: Use a dictionary to create `student_data1`.
3. **Create Second DataFrame**: Use another dictionary to create `student_data2`.
4. **Concatenate DataFrames**: Use `pd.concat()` with `axis=0` to concatenate both DataFrames row-wise.
5. **Display Result**: Print the new combined DataFrame.

---

## 💻 Program
```python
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
```

## Output
![Output](Pandas%20Program-Join%20Two%20DataFrames%20Along%20Rows.png)

## Result
Thus the program is successfully executed.
