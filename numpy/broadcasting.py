# # file: vector_math.py
# import numpy as np

# prices = np.array([200, 500, 1200])
# qty = np.array([3, 1, 2])

# bill = prices * qty        # item by item
# total = bill * 1.18        # add 18% tax to all
# print(bill)
# print(total)

# # Rs 100 off where bill is above 1000
# print(np.where(bill > 1000, total - 100, total))

# print(np.where(total > 700, total - 100, total))



# # file: grace.py
# import numpy as np

# marks = np.array([[40, 30, 80],   # student 1
#                   [25, 45, 60]])  # student 2
# grace = np.array([5, 10])         # one per student

# final = marks + grace.reshape(2,1)
# result = np.where(final>35,'P','F')

# print(final)
# print(result)


# file: shop_bill.py
import numpy as np

# prices = np.array([100, 250, 40])  # per item
# qty = np.array([[2, 1, 5],         # customer 1
#                 [1, 4, 0]])        # customer 2

# bill = qty * prices
# final = np.where(bill>=250,bill-bill * 0.10,bill)  
# big = final[final>200]

# print(bill)
# print(final)
# print(big)


bill = np.array([105, 255, 300])
mask = bill >= 250
bill[mask] = bill[mask] * 0.9
print(bill)