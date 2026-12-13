# file: reshape_demo.py
import numpy as np

# a = np.arange(6)         # 0 se 5 tak
# m = a.reshape(2, 3)      # 2 rows, 3 columns
# print(m)
# print(m.reshape(-1))     # wapas 1D
# print(a.reshape(3, -1))  # -1: khud calculate karo

# a = np.arange(12)
# print("Before Re-shaping")
# print(a)
# b = a.reshape(3,4)
# print("After Re-shaping")
# print(b)
# # print("Back To Reverse")
# # c = b.reshape(-1)
# # print(c)
# print(b.shape) 
# print("\n")





# file: numpy_practice.py
import numpy as np

# 4 students, 3 subjects, as one flat line
data = np.array([80, 75, 90, 60, 85, 70,95, 65, 88, 50, 40, 45])

# 1. marks: reshape to 3 columns (use -1)
marks = data.reshape(-1,3)
print(marks)
print("")
# [[80 75 90]
#  [60 85 70]
#  [95 65 88]
#  [50 40 45]]

# 2. X: first 2 columns, y: last column (1D)
X = marks[:,:2]
Y = marks[:,-1]
print(X)
print("")
print(Y)
print("")
# 3. rows where column 0 > 70 AND column 2 > 80
data = (marks[:,0]>70) & (marks[:,2]>80)
print(data)
print("")
# 4. all numbers above 80
data2 = marks>80
print(data2)



marks = data.reshape(-1, 3)
X = marks[:, :2]
y = marks[:, -1]
print(marks.shape)
print(X.shape, y.shape)

mask = (marks[:, 0] > 70) & (marks[:, 2] > 80)
print(marks[mask])        # matching rows
print(marks[marks > 80])  # matching numbers