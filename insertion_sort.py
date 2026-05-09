def insertion_sort(ls):
    for i in range(1, len(ls)):
        elem = ls[i]
        while i>0 and ls[i-1]>elem:
            ls[i] = ls[i-1]
            i -= 1
        ls[i] = elem

if __name__=='__main__':
    import time
    import numpy as np
    ls = np.random.randint(0, 1000, size=10)
    x = time.perf_counter()
    insertion_sort(ls)
    y = time.perf_counter()
    print(ls, y-x)
