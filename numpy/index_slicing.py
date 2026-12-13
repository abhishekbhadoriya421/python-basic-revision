import numpy as np




# print(marks[1,:])
# # print(marks[-1,:0])
# # print(marks[0,:3])
# print(marks[0,-1])
# print(marks[1:,:2])

# X = saari rows, pehle 2 columns
# X = marks[:,:2]
# print(X)
# # y = saari rows, sirf aakhri column
# Y = marks[:,2:]
# print(Y)

# print(X.shape, Y.shape)

# Woh students (poori rows) nikalo jinke column 1 mein 70 se zyada marks hain.
# marks_less_than_70 = marks[:,0] > 70
# print(marks_less_than_70)
# print(marks[marks_less_than_70])
# # Poore marks mein se 80 se upar wale saare numbers nikalo.
# marks_less_than_80 = marks[:,:] > 80
# print(marks_less_than_80)
# print(marks[marks_less_than_80])



marks = np.array([  # 3 students, 3 subjects
    [80, 75, 90],
    [60, 85, 70],
    [95, 65, 88],
])


either = (marks[:,0] > 70) | (marks[:,2] >89) # you said for aur thats why i use or operation
print(either)


both = (marks[:,0] > 70) & (marks[:,2] >89) # student have greater than 70 in 0th column and greather than 89 in 2 column
print(both)

































