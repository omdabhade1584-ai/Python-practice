import numpy as np
import matplotlib.pyplot as plt
# student names
students = np.array(["Charu","Bharat","Yash","Ajay"])
# Marks
marks = np.array([
    [76, 78, 89, 76],
    [65, 66, 89, 67],
    [56, 67, 90, 97],
    [76, 78, 56, 50],
])
subjects=["Python","DSA","ADBMS","NITM"]
print(marks)
print(subjects)

# cal sub avg
sub_avg=marks.mean(axis=0)
# cal stu avg
std_avg=marks.mean(axis=1)

print("Subject wise average:",sub_avg)
print("Student wise average:",std_avg)