def bubble_sort(ls):
    iter_no = len(ls)-1
    swapped = False
    for i in range(iter_no):
        for j in range(iter_no-i):
            if ls[j]>ls[j+1]:
                swapped = True
                ls[j], ls[j+1] = ls[j+1], ls[j]
        if not swapped: return

if __name__=='__main__':
    import time
    import numpy as np
    ls = np.random.randint(0, 1000, size=10)
    x = time.perf_counter()
    bubble_sort(ls)
    y = time.perf_counter()
    print(ls, y-x)
