# import numpy as np


# arr_list = [10,20,30]
# np_list = np.array(arr_list)

# print([x*2 for x in arr_list])
# print(np_list * 2)
# print(arr_list*2)


# file: teen_race.py
import timeit
import numpy as np

# for size, runs in [(10, 100_000), (100, 100_000), (1000, 10_000)]:
#     nums = list(range(size))
#     arr = np.array(nums)  # timing se bahar
#     tests = {
#         "loop": lambda: [n * 2 for n in nums],
#         "arr * 2": lambda: arr * 2,
#         "nums * 2": lambda: nums * 2,  # repeat
#     }
#     print("size:", size)
#     for name, fn in tests.items():
#         t = timeit.timeit(fn, number=runs)
#         us = t / runs * 1_000_000  # microseconds
#         print(f"  {name:9} {us:.2f} us")


prices = np.array([100, 250, 400, 999],dtype=float)

# TODO 1: with_gst = 18% GST add karo
with_gst = prices * 1.18
# TODO 2: with_gst print karo
print(with_gst)
# TODO 3: total print karo (2 decimals)
print(f"{with_gst.sum():.2f}")
# TODO 4: dono arrays ka dtype print karo
print(with_gst.dtype, prices.dtype)
prices[0] = 99.9
print(prices[0])  # pehle guess karo!