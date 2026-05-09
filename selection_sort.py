def selection_sort(ls):
    size = len(ls)
    for i in range(size):
        for j in range(i+1, size):
            if ls[i]>ls[j]:
                ls[i], ls[j] = ls[j], ls[i]

if __name__=='__main__':
    import time
    import numpy as np
    ls = np.random.randint(0, 1000, size=10)
    x = time.perf_counter()
    selection_sort(ls)
    y = time.perf_counter()
    print(ls, y-x)
