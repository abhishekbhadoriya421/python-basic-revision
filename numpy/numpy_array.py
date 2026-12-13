import numpy as np


arr_list = [10,20,30]
np_list = np.array(arr_list)

print([x*2 for x in arr_list])
print(np_list * 2)
print(arr_list*2)